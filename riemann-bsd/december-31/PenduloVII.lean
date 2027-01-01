import Spin

/-! Factorization through attainable records and the exact readout on eta closures. -/
namespace Principios

variable {H : Type*} {R : Type*} {V : Type*}

theorem duration_eq_of_same_record {record : H → R} {τ : H → V} {L : R → V}
    (read : ∀ h, τ h = L (record h)) {x y : H} (hr : record x = record y) :
    τ x = τ y :=
  (read x).trans ((congrArg L hr).trans (read y).symm)

theorem rangeReadout_iff (record : H → R) (Q : H → V) :
    (∃! L : Set.range record → V, ∀ h, Q h = L (Set.rangeFactorization record h)) ↔
      (∀ x y, record x = record y → Q x = Q y) := by
  constructor
  · rintro ⟨L, read, _⟩ x y hr
    exact duration_eq_of_same_record read (Subtype.ext hr)
  · intro same
    let L : Set.range record → V := fun r => Q (Classical.choose r.property)
    have read : ∀ h, Q h = L (Set.rangeFactorization record h) := by
      intro h
      exact same h _ (Classical.choose_spec (Set.rangeFactorization record h).property).symm
    refine ⟨L, read, ?_⟩
    intro L' read'
    funext r
    obtain ⟨h, rfl⟩ := Set.rangeFactorization_surjective r
    exact (read' h).symm.trans (read h)

end Principios

open Okham.Octahedron
open scoped ComplexConjugate
noncomputable section
namespace OKHAM.VII

def C : Set ℂ := {s | 0 < s.re ∧ s.re < 1 ∧ Closes s}
def mirror (s : ℂ) : ℂ := 1 - conj s
def energy (s : ℂ) : ℝ := scaleEnergy s 2
def moment (s : ℂ) : ℝ := Spin.single s 1

theorem mirror_twice (s : ℂ) : mirror (mirror s) = s := by simp [mirror]

theorem closed_under_mirror {s : ℂ} (h : s ∈ C) : mirror s ∈ C := by
  have hz : s ∈ stripZeros := ⟨h.1, h.2.1, (closes_iff h.1 h.2.1).mp h.2.2⟩
  have hw := mirror_stripZero hz
  exact ⟨hw.1, hw.2.1, reflected_closure hz⟩

def F (s : C) : C := ⟨mirror s.val, closed_under_mirror s.property⟩
def G (s : C) : ℝ := energy s.val
def Q (s : C) : ℝ := moment s.val

theorem energy_fixed (s : ℂ) : energy (mirror s) = energy s := by
  have h : 1 - conj (mirror s) = s := mirror_twice s
  unfold energy scaleEnergy
  rw [h, add_comm (radius (mirror s) 2 ^ 2)]
  rfl

theorem advance (s : C) : G (F s) = G s := energy_fixed _

theorem log_moment (s : ℂ) :
    Real.log (-moment s) = Real.log (Real.log 2) - 2 * s.re * Real.log 2 := by
  have hp := Flex.radPos s (by decide : 0 < 2)
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  unfold moment Spin.single
  rw [Spin.circle, Flex.normArm]
  norm_num only [Nat.reduceAdd, Nat.cast_ofNat, neg_mul, neg_neg]
  rw [Real.log_mul hl.ne' (pow_ne_zero 2 hp.ne'), Real.log_pow,
    radius_log s (by decide : 0 < 2)]
  push_cast
  ring

def defect (s : ℂ) := Real.log (-moment s) - Real.log (-moment (mirror s))

theorem defect_eq (s : ℂ) : defect s = -4 * (s.re - 1 / 2) * Real.log 2 := by
  rw [defect, log_moment, log_moment]
  simp only [mirror, Complex.sub_re, Complex.one_re, Complex.conj_re]
  ring

theorem equal_moments (s : ℂ) : moment s = moment (mirror s) ↔ s.re = 1 / 2 := by
  constructor
  · intro h
    have hz : defect s = 0 := by rw [defect, h, sub_self]
    rw [defect_eq] at hz
    have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have he := (mul_eq_zero.mp hz).resolve_right hl.ne'
    exact sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_left (by norm_num))
  · intro h
    have he : mirror s = s := by
      apply Complex.ext <;> simp [mirror, h]
      norm_num
    rw [he]

theorem moment_on_line {s : ℂ} (h : s.re = 1 / 2) :
    moment s = -(Real.log 2) / 2 := by
  have he := energy_formula s (by decide : 0 < 2)
  rw [(z_eq_zero_iff s.re).mpr h, zero_mul, Real.cosh_zero, mul_one] at he
  have hl := Spin.link s 2
  have hp : Spin.pair s 2 = moment s + moment (mirror s) := Spin.pairArms s 1
  rw [he, hp, ← (equal_moments s).mpr h] at hl
  norm_num at hl
  linarith

def Reads {X Y : Type*} (g : X → Y) (q : X → ℝ) : Prop :=
  ∃! L : Set.range g → ℝ, ∀ x, q x = L (Set.rangeFactorization g x)

theorem reads_on_line {D : Set ℂ} {Y : Type*} (g : D → Y)
    (h : ∀ s : D, s.val.re = 1 / 2) : Reads g (fun s => moment s.val) := by
  apply (Principios.rangeReadout_iff _ _).mpr
  intro x y _
  exact (moment_on_line (h x)).trans (moment_on_line (h y)).symm

theorem invariant_reads_iff {Y : Type*} (g : C → Y) (inv : ∀ s, g (F s) = g s) :
    Reads g Q ↔ RiemannHypothesis := by
  constructor
  · intro read
    apply strip_iff_RH.mp
    intro s hs
    let x : C := ⟨s, hs.1, hs.2.1, (closes_iff hs.1 hs.2.1).mpr hs.2.2⟩
    have he := (Principios.rangeReadout_iff g Q).mp read x (F x) (inv x).symm
    exact (z_eq_zero_iff s.re).mpr ((equal_moments s).mp he)
  · intro rh
    apply reads_on_line (D := C) g
    intro s
    obtain ⟨ha,hb,hc⟩ := s.property
    exact (z_eq_zero_iff _).mp (strip_iff_RH.mpr rh s.val ⟨ha,hb,(closes_iff ha hb).mp hc⟩)

end OKHAM.VII
