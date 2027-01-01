// Compare lexical shapes of Lean theorems under consistent identifier substitution.
// TSV input: group, file, label, expected digest (optional). No imports are executed.
package main

import (
	"bufio"
	"bytes"
	"crypto/sha1"
	"crypto/sha256"
	"encoding/hex"
	"fmt"
	"os"
	"regexp"
	"strconv"
	"strings"
	"sync"
	"unicode"
	"unicode/utf8"
)

func clean(s []byte) []byte {
	dep := 0
	var str, esc, ln bool
	for i := 0; i < len(s); i++ {
		c := s[i]
		var next byte
		if i+1 < len(s) {
			next = s[i+1]
		}
		if c == '\n' {
			ln = false
			esc = false
			continue
		}
		if ln {
			s[i] = ' '
			continue
		}
		if str {
			if esc {
				esc = false
			} else if c == '\\' {
				esc = true
			} else if c == '"' {
				str = false
			}
			continue
		}
		if c == '/' && next == '-' {
			s[i] = ' '
			s[i+1] = ' '
			i++
			dep++
			continue
		}
		if dep > 0 {
			s[i] = ' '
			if c == '-' && next == '/' {
				s[i+1] = ' '
				dep--
				i++
			}
			continue
		}
		if c == '-' && next == '-' {
			ln = true
			s[i] = ' '
			continue
		}
		if c == '"' {
			str = true
		}
	}
	return s
}

var keep = make(map[string]bool)
var decl = regexp.MustCompile("^(?:@\\[[^]]*\\]\\s*|(?:private|protected|noncomputable|public|local|scoped)\\s+)*(lemma|theorem|def|instance|example|abbrev|structure|inductive|namespace|section|end|open|set_option|variable|attribute|opaque|class|axiom|nonrec|export|notation|alias|macro|syntax|universe|include|omit|#\\w+)\\b")

func isIdent(r rune) bool {
	return r == '_' || r == '\'' || unicode.IsLetter(r) || unicode.IsMark(r) || unicode.IsNumber(r)
}
func canonical(s []byte) (string, int) {
	slots := map[string]int{}
	b := make([]byte, 0, len(s))
	k := 0
	for i := 0; i < len(s); {
		if s[i] <= 32 {
			i++
			continue
		}
		start := i
		r, z := utf8.DecodeRune(s[i:])
		i += z
		if isIdent(r) {
			for i < len(s) {
				q, w := utf8.DecodeRune(s[i:])
				if !isIdent(q) {
					break
				}
				i += w
			}
			v := string(s[start:i])
			if !keep[v] && !unicode.IsNumber(r) {
				n := slots[v]
				if n == 0 {
					n = len(slots) + 1
					slots[v] = n
				}
				b = append(b, '@')
				b = strconv.AppendInt(b, int64(n), 10)
			} else {
				b = append(b, v...)
			}
		} else {
			b = append(b, s[start:i]...)
		}
		b = append(b, 0)
		k++
	}
	h := sha256.Sum256(b)
	return hex.EncodeToString(h[:]), k
}
func main() {
	for _, s := range strings.Fields("by exact exact_mod_cast norm_cast push_cast simp simp_all simpa simp_rw only using rw rwa nth_rw dsimp rfl calc show from at have let suffices obtain induction cases with case fun intro intros revert specialize clear generalize apply change convert refine constructor ext ring ring_nf linarith nlinarith omega grind gcongr aesop positivity norm_num field_simp fin_cases rcases split split_ifs by_cases by_contra contradiction absurd exfalso unfold simp_arith congr congrArg assumption left right use first next decide native_decide match if then else true false True False type Type Prop ℝ ℂ ℤ ℕ ℚ Fin Finset Nat Int Rat Complex Real Set List Option Matrix Function Filter Tendsto _ forall exists Classical classical where in to_additive noncomputable sorry admit") {
		keep[s] = true
	}
	lines := bufio.NewScanner(os.Stdin)
	out := bufio.NewWriterSize(os.Stdout, 1<<20)
	var wg sync.WaitGroup
	var mu sync.Mutex
	type Job struct {
		id                  int
		group, path, digest string
	}
	jobs := make(chan Job, 30)
	for w := 0; w < 4; w++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for j := range jobs {
				s, err := os.ReadFile(j.path)
				if err != nil {
					panic(err)
				}
				if len(j.digest) == 64 {
					h := sha256.Sum256(s)
					if hex.EncodeToString(h[:]) != j.digest {
						panic(j.path)
					}
				}
				if len(j.digest) == 40 {
					h := sha1.New()
					fmt.Fprintf(h, "blob %d\x00", len(s))
					h.Write(s)
					if hex.EncodeToString(h.Sum(nil)) != j.digest {
						panic(j.path)
					}
				}
				clean(s)
				a := bytes.Split(s, []byte{'\n'})
				start := -1
				var b strings.Builder
				for i := 0; i <= len(a); i++ {
					var m [][]byte
					if i < len(a) {
						l := a[i]
						if len(l) == 0 || l[0] <= 32 {
							continue
						}
						m = decl.FindSubmatch(l)
						if len(m) == 0 {
							continue
						}
					}
					if start >= 0 {
						whole := bytes.Join(a[start:i], []byte{'\n'})
						idx := bytes.Index(a[start], []byte("theorem "))
						size := 8
						if idx < 0 {
							idx = bytes.Index(whole, []byte("lemma "))
							size = 6
						}
						if idx >= 0 {
							raw := bytes.TrimSpace(whole[idx+size:])
							pos := bytes.IndexAny(raw, " \t\n({[:")
							if pos > 0 {
								body := raw[pos:]
								split := bytes.Index(body, []byte(":="))
								if split >= 0 {
									h, n := canonical(body)
									p, k := canonical(body[split+2:])
									if n >= 16 {
										fmt.Fprintf(&b, "%s\t%d\t%d\t%d\t%s\t%d\t%d\t%s\t%s\n", j.group, j.id, start+1, i, raw[:pos], n, k, h, p)
									}
								}
							}
						}
					}
					start = -1
					if i < len(a) && (string(m[1]) == "lemma" || string(m[1]) == "theorem") {
						start = i
					}
				}
				mu.Lock()
				out.WriteString(b.String())
				mu.Unlock()
			}
		}()
	}
	i := 0
	for lines.Scan() {
		f := strings.Split(lines.Text(), "\t")
		digest := ""
		if len(f) > 3 {
			digest = f[3]
		}
		if f[0] != "D" {
			jobs <- Job{i, f[0], f[1], digest}
		}
		i++
	}
	if lines.Err() != nil {
		panic(lines.Err())
	}
	close(jobs)
	wg.Wait()
	out.Flush()
}
