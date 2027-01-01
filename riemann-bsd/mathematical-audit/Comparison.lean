import Track
import Sample
import Determinant
import Hankel
import MathComparison
import BinaryExample
import OrderLimit
import LinearFluidInvariant

/- Hankel uses both complete source files. Other results specify the scope of each translation. -/
namespace Forensic
noncomputable section
open OAI.NumberTheory.Langlands.WeightMonodromy.HighDigits.Hankel
open OKHAM.Hankel
variable {K : Type} [CommRing K] {d : ℕ}

/- The two filters give equal values on every sequence. -/
theorem one_filter (a : Fin (d+1) → K) (x : ℕ → K) :
    run a x = fun n => row x n a := by
  funext n
  unfold run row
  exact Finset.sum_congr rfl fun _ _ => mul_comm _ _

theorem two_filters (b a : Fin (d+1) → K) (x : ℕ → K) (n : ℕ) :
    run b (run a x) n = ∑ i, row x (n+i.val) a * b i := by
  rw [one_filter a x, one_filter b]
  rfl

/- Translate both sides from the external identity to the local one. -/
theorem from_openai (a b : Fin (d+1) → K) (x : ℕ → K) (n : ℕ) :
    (∑ i, row x (n+i.val) a * b i) = ∑ j, row x (n+j.val) b * a j := by
  rw [← two_filters, ← two_filters]
  exact run_comm b a x n

/- The reverse direction. This result is independent of the downstream estimators. -/
theorem from_okham (a b : Fin (d+1) → K) (x : ℕ → K) (n : ℕ) :
    run b (run a x) n = run a (run b x) n := by
  rw [two_filters, two_filters]
  exact OKHAM.Hankel.exchange_orders x n a b

/- Padding a fixed filter with zeros preserves the entire output. -/
theorem extend_run {e : ℕ} (a : Fin (d+1) → K) (le : d ≤ e) :
    ∃ b : Fin (e+1) → K, run b = run a := by
  induction e, le using Nat.le_induction with
  | base => exact ⟨a, rfl⟩
  | succ e _ ih =>
    obtain ⟨b,hb⟩ := ih
    refine ⟨Fin.snoc b (0 : K), ?_⟩
    rw [← hb]
    funext x n
    unfold run
    rw [Fin.sum_univ_castSucc]
    simp

/- Extend equal lengths to different lengths. The padding step is supplied by this audit. -/
theorem arbitrary_orders {e : ℕ} (a : Fin (d+1) → K) (b : Fin (e+1) → K)
    (x : ℕ → K) (n : ℕ) :
    (∑ i, row x (n+i.val) a * b i) = ∑ j, row x (n+j.val) b * a j := by
  obtain ⟨A,hA⟩ := extend_run a (le_max_left d e)
  obtain ⟨B,hB⟩ := extend_run b (le_max_right d e)
  have hc := run_comm B A x n
  rw [hB,hA,one_filter a x,one_filter b x,one_filter b,one_filter a] at hc
  exact hc

/- The commutation identity holds even when fitting fails. -/
theorem not_a_fit : ¬ Fit (fun n => (n : ℤ)) 0 (fun _ : Fin (1+1) => (1:ℤ)) := by
  intro h
  have bad := h.2 0
  norm_num [row, delta, Fin.sum_univ_two] at bad

/- Right side of Three89.regulatorE after substitution of three heights, checked by prepare.py. -/
def regulatorOAI (a c w : ℝ) := a*c - (a+c-w)^2 / 4

theorem same_rhs (a c w : ℝ) : regulatorOAI a c w = MathComparison.reg a c w := rfl

theorem transport_polarization (a b c x y : ℝ) :
    let H := MathComparison.height a b c
    let D := MathComparison.mixed a b c x y
    D = H 1 0 + H 0 1 - H 1 (-1) ∧
    regulatorOAI (H 1 0) (H 0 1) (H 1 (-1)) = a*c-b^2 := by
  dsimp only
  rw [(MathComparison.polarization a b c x y).1]
  unfold regulatorOAI MathComparison.height
  constructor <;> ring

/- Use the original determinant proof. The arithmetic meaning of these inputs remains external. -/
theorem from_openai_bound (a c w : ℝ)
    (a₁ : 0.324 < a) (a₂ : a < 0.36) (c₁ : 0.468 < c) (c₂ : c < 0.52)
    (w₁ : 0.677 < w) (w₂ : w < 0.74) :
    0.147 < MathComparison.reg a c w := by
  have H := Extracted.determinant (z := (a+c-w)/2) a₁ c₁ w₁
    ⟨by linarith, by linarith⟩ (by ring)
  unfold MathComparison.reg
  convert H using 1
  ring

/- The narrower interval implies the external threshold. The threshold alone is insufficient. -/
theorem enclosure_stronger (a c w : ℝ)
    (a₁ : 0.324 < a) (a₂ : a < 0.36) (c₁ : 0.468 < c) (c₂ : c < 0.52)
    (w₁ : 0.677 < w) (w₂ : w < 0.74) :
    0.147 < regulatorOAI a c w := by
  rw [same_rhs]
  linarith [(MathComparison.enclosure a₁ a₂ c₁ c₂ w₁ w₂).1]

theorem weaker_bound_only : ∃ r : ℝ, 0.147 < r ∧ ¬ 0.14832575 < r :=
  ⟨0.148, by norm_num⟩

/- Two ideal halves. The cell alone may lose the destination. -/
def dest (p : Bool × Bool) := xor p.1 p.2
theorem need_tidal_bit :
    (¬ ∃ L : Bool → Bool, ∀ p : Bool × Bool, L p.1 = dest p) ∧
    (∃ L : Bool × Bool → Bool, ∀ p, L p = dest p) := by
  exact ⟨Principios.noReadout_of_collision (x:=(false,false)) (y:=(false,true))
    (record:=Prod.fst) (Q:=dest) rfl (by decide), dest, fun _ => rfl⟩

/- Equal records with distinct future readings exclude any exact reader of that record. -/
theorem branching {X R : Type} (jet : X → R) (tide : X → ℝ → ℝ)
    (u v : X) (same : jet u = jet v) (later : ∃ t, 0 < t ∧ tide u t ≠ tide v t) :
    ¬ ∃ L : R → ℝ → ℝ, ∀ x, L (jet x) = tide x := by
  obtain ⟨t, _, h⟩ := later
  exact Principios.noReadout_of_collision same (fun eq => h (congrFun eq t))

/- A monotone sequence with no attained maximum needs distinct states at every step. -/
theorem detector_injective {S : Type} (p : ℕ → ℝ) (mono : Monotone p)
    (more : ∀ i, ∃ k, p i < p k) (s : ℕ → S) (step : S → S) (read : S → ℝ)
    (update : ∀ n, step (s n) = s (n+1)) (obs : ∀ n, read (s n) = p n) :
    Function.Injective s := by
  have noRepeat : ∀ i j, i < j → s i ≠ s j := by
    intro i j ij e
    have eq : ∀ k, s (i+k) = s (j+k) := by
      intro k
      induction k with
      | zero => exact e
      | succ k ih => simpa only [update, Nat.add_succ] using congrArg step ih
    have fixedP : ∀ k, p (i+k) = p i := by
      intro k
      induction k with
      | zero => rfl
      | succ k ih =>
        have sameP : p (i+k) = p (j+k) := by
          simpa only [obs] using congrArg read (eq k)
        exact le_antisymm ((mono (show i+k.succ ≤ j+k by omega)).trans
          (sameP.symm.trans ih).le) (mono (by omega))
    obtain ⟨k,hk⟩ := more i
    exact hk.not_ge ((mono (show k ≤ i+k by omega)).trans (fixedP k).le)
  intro i j e
  exact le_antisymm (le_of_not_gt fun h => noRepeat j i h e.symm)
    (le_of_not_gt fun h => noRepeat i j h e)

theorem no_finite_detector {S : Type} [Finite S] (p : ℕ → ℝ) (mono : Monotone p)
    (more : ∀ i, ∃ k, p i < p k) (s : ℕ → S) (step : S → S) (read : S → ℝ)
    (update : ∀ n, step (s n) = s (n+1)) (obs : ∀ n, read (s n) = p n) : False :=
  by
    let _ : Finite ℕ := Finite.of_injective s (detector_injective p mono more s step read update obs)
    exact not_finite ℕ

/- Direct calculation from the singular profile and the supplied perfect-fluid Ricci contraction. -/
theorem old_profile (w r π₀ : ℝ) (hw : 0 < w) (hr : 0 < r) (hp : 0 < π₀) :
    let A := 1 + 6*w + w^2
    let ρ := w/(2*π₀*r^2*A)
    let k := 16*w^2*(7+2*w+3*w^2)/(r^4*A^2)
    let j := 64*π₀^2*(ρ^2 + 3*(w*ρ)^2)
    k/j = LinearFluidInvariant.Ratio w 1 1 := by
  dsimp only [LinearFluidInvariant.Ratio]
  field_simp
  ring

theorem six_forward : LinearFluidInvariant.Ratio (1/3) 1 1 = 6 := by
  norm_num [LinearFluidInvariant.Ratio]

/- Same phase on the reals before applying the composition law. -/
theorem phases_equal (a : ℝ) : Sample.phase a = Sample.ex a := by
  unfold Sample.phase Sample.ex
  rw [mul_comm]

theorem phases_transport (a b : ℝ) :
    Sample.phase (a+b) = Sample.phase a * Sample.phase b := by
  simp only [phases_equal, Sample.ex_add]

/- The planar derivative is a specialization of the general line derivative. -/
theorem lines_specialize (u v : Sample.Plane) :
    HasDerivAt (fun t : ℝ => u + t • v) v 0 := Sample.d_line u v

/- The audit translates turns into radians in each of two coordinates. -/
theorem circle_transport (x y : ℝ) :
    (↑(Sample.fases (2*Real.pi*x,2*Real.pi*y)).1 : ℂ) =
      Sample.e (x : AddCircle (1:ℝ)) ∧
    (↑(Sample.fases (2*Real.pi*x,2*Real.pi*y)).2 : ℂ) =
      Sample.e (y : AddCircle (1:ℝ)) := by
  simp [Sample.fases, Sample.e, AddCircle.toCircle_apply_mk]

#print axioms Sample.phase_add
#print axioms Sample.e_add
#print axioms Sample.line
#print axioms Sample.suma
#print axioms phases_equal
#print axioms phases_transport
#print axioms lines_specialize
#print axioms circle_transport
#print axioms extend_run
#print axioms arbitrary_orders
#print axioms from_openai_bound
#print axioms old_profile
#print axioms six_forward
#print axioms one_filter
#print axioms two_filters
#print axioms from_openai
#print axioms from_okham
#print axioms not_a_fit
#print axioms same_rhs
#print axioms transport_polarization
#print axioms enclosure_stronger
#print axioms weaker_bound_only
#print axioms need_tidal_bit
#print axioms branching
#print axioms detector_injective
#print axioms no_finite_detector
#print axioms BinaryExample.six_needed
#print axioms BinaryExample.six_suffice
#print axioms OrderLimit.einstein
#print axioms LinearFluidInvariant.identifyRadiation
end
end Forensic
