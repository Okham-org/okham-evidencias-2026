import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic.FieldSimp

/-!
# Hankel reconstruction under a shift and a change of order

For an arbitrary sequence, the fitted coefficients are monic and annihilate
the first d shifted rows of its first differences. The unused row gives the
exact change of the estimate when the sample window advances once or
when the fitted order increases by one at the same origin. The underlying
cross-multiplied identities use the adjugate and hold over a commutative ring.
The formulas with division describe the regular branch of the reconstruction
in Gaussian Reconstruction, §4.1, equations (15)–(16). They apply at order
zero as well. A fallback to the raw observation requires separate treatment.

The identities compare neighboring estimates. Bounding the error relative to
the unknown constant requires additional information about the sequence.
-/

namespace OKHAM.Hankel

open Matrix

section Ring

variable {K : Type*} [CommRing K] {d : ℕ}

/-- Forward difference. -/
def delta (x : ℕ → K) (n : ℕ) : K := x (n + 1) - x n

/-- Value of the filter polynomial at one. -/
def mass (a : Fin (d + 1) → K) : K := ∑ j, a j

/-- Weighted observations, before normalization. -/
def row (x : ℕ → K) (n : ℕ) (a : Fin (d + 1) → K) : K :=
  ∑ j, x (n + j.val) * a j

/-- Leading Hankel block of the differences. -/
def matrix (x : ℕ → K) (n k : ℕ) : Matrix (Fin k) (Fin k) K :=
  Matrix.of fun i j => delta x (n + i.val + j.val)

/-- Equation (15) with the leading coefficient included in the vector. -/
def Fit (x : ℕ → K) (n : ℕ) (a : Fin (d + 1) → K) : Prop :=
  a (Fin.last d) = 1 ∧ ∀ i : Fin d, row (delta x) (n + i.val) a = 0

variable {x : ℕ → K} {n : ℕ} {a b : Fin (d + 1) → K}

/-- The residual of a shifted fit is the difference of adjacent weighted rows. -/
theorem row_delta (x : ℕ → K) (n : ℕ) (a : Fin (d + 1) → K) :
    row (delta x) n a = row x (n + 1) a - row x n a := by
  unfold row
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [delta, sub_mul, Nat.add_right_comm n j.val 1]

/-- Every sample shift from zero to d gives the same filtered numerator. -/
theorem Fit.constant (ha : Fit x n a) (i : Fin (d + 1)) :
    row x (n + i.val) a = row x n a := by
  induction i using Fin.induction with
  | zero => rfl
  | succ i ih =>
    have h := ha.2 i
    rw [row_delta, sub_eq_zero] at h
    exact h.trans ih

/-- Symmetry of the doubly filtered Hankel form. -/
theorem exchange_orders {e : ℕ} (x : ℕ → K) (n : ℕ)
    (a : Fin (d + 1) → K) (b : Fin (e + 1) → K) :
    (∑ i, row x (n + i.val) a * b i) = ∑ j, row x (n + j.val) b * a j := by
  simp only [row, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
  rw [Nat.add_right_comm n i.val j.val, mul_right_comm]

/-- Specialization of the symmetry to equal orders. -/
theorem exchange (x : ℕ → K) (n : ℕ) (a b : Fin (d + 1) → K) :
    (∑ i, row x (n + i.val) a * b i) = ∑ j, row x (n + j.val) b * a j :=
  exchange_orders x n a b

/-- Consecutive unnormalized estimates satisfy this identity without division. -/
theorem shift_residual (ha : Fit x n a) (hb : Fit x (n + 1) b) :
    row x (n + 1) b * mass a - row x n a * mass b = row (delta x) (n + d) a := by
  have h : (∑ i, row (delta x) (n + i.val) a * b i) =
      row x (n + 1) b * mass a - row x n a * mass b := by
    simp only [row_delta, Nat.add_right_comm n _ 1, sub_mul, Finset.sum_sub_distrib]
    rw [exchange x (n + 1) a b]
    simp only [ha.constant, hb.constant, mass, Finset.mul_sum]
  rw [← h, Fin.sum_univ_castSucc]
  simp [ha.2, hb.1]

/-- Replace the last row of the extended block by arbitrary weights.
Applying its adjugate evaluates the weighted sum without any inverse. -/
theorem weighted_det (ha : Fit x n a) (w : Fin (d + 1) → K) :
    (matrix x n d).det * (∑ j, w j * a j) =
      ((matrix x n (d + 1)).updateRow (Fin.last d) w).det := by
  let M := (matrix x n (d + 1)).updateRow (Fin.last d) w
  have hc : M.adjugate (Fin.last d) (Fin.last d) = (matrix x n d).det := by
    rw [adjugate_fin_succ_eq_det_submatrix, (Even.add_self _).neg_one_pow,
      one_mul, submatrix_updateRow_succAbove, Fin.succAbove_last]
    rfl
  have hz (i : Fin d) : (M *ᵥ a) i.castSucc = 0 := by
    change M i.castSucc ⬝ᵥ a = 0
    rw [show M i.castSucc = (matrix x n (d + 1)) i.castSucc from
      updateRow_ne (Fin.castSucc_ne_last _)]
    exact ha.2 i
  have hw : (M *ᵥ a) (Fin.last d) = ∑ j, w j * a j := by
    change M (Fin.last d) ⬝ᵥ a = _
    rw [show M (Fin.last d) = w from updateRow_self]
    rfl
  have he : M.adjugate *ᵥ (M *ᵥ a) = M.det • a := by
    rw [mulVec_mulVec, adjugate_mul, smul_mulVec, one_mulVec]
  have h := congrFun he (Fin.last d)
  rw [Pi.smul_apply, smul_eq_mul, ha.1, mul_one] at h
  change (∑ i, M.adjugate (Fin.last d) i * (M *ᵥ a) i) = M.det at h
  rw [Fin.sum_univ_castSucc] at h
  simpa only [hz, mul_zero, Finset.sum_const_zero, zero_add, hc, hw] using h

/-- Apply the last row of the adjugate to the sole remaining residual. -/
theorem residual_det (ha : Fit x n a) :
    (matrix x n d).det * row (delta x) (n + d) a = (matrix x n (d + 1)).det := by
  have h := weighted_det ha (matrix x n (d + 1) (Fin.last d))
  rw [updateRow_eq_self] at h
  exact h

/-- Main identity, including singular matrices when the monic fits exist. -/
theorem cross_det (ha : Fit x n a) (hb : Fit x (n + 1) b) :
    (matrix x n d).det * (row x (n + 1) b * mass a - row x n a * mass b) =
      (matrix x n (d + 1)).det := by
  rw [shift_residual ha hb, residual_det ha]

/-- Increasing the order at a fixed origin uses exactly the same residual
as advancing the window at fixed order. Only the leading coefficient of the
longer fit sees the extra shift. -/
theorem order_residual {c : Fin (d + 2) → K} (ha : Fit x n a) (hc : Fit x n c) :
    row x n c * mass a - row x n a * mass c = row (delta x) (n + d) a := by
  have he := exchange_orders x n c a
  simp only [show ∀ j : Fin (d + 1), row x (n + j.val) c = row x n c from
    fun j => hc.constant j.castSucc, ← Finset.mul_sum] at he
  rw [row_delta, show mass a = ∑ i, a i from rfl, he]
  unfold mass
  rw [Fin.sum_univ_castSucc, Fin.sum_univ_castSucc c]
  simp only [Fin.val_castSucc, ha.constant, Fin.val_last, hc.1, mul_one, ← Finset.mul_sum]
  have h := ha.constant (Fin.last d)
  rw [Fin.val_last] at h
  rw [mul_add, mul_one, add_sub_add_left_eq_sub, h, Nat.add_assoc]

/-- Division-free identity for an increase in order at the same origin. -/
theorem order_cross_det {c : Fin (d + 2) → K} (ha : Fit x n a) (hc : Fit x n c) :
    (matrix x n d).det * (row x n c * mass a - row x n a * mass c) =
      (matrix x n (d + 1)).det := by
  rw [order_residual ha hc, residual_det ha]

/-- Differencing successive columns converts the all-ones boundary
into the first basis vector, leaving the Hankel block of second differences. -/
theorem mass_det (ha : Fit x n a) :
    (matrix x n d).det * mass a = (-1 : K) ^ d * (matrix (delta x) n d).det := by
  let A := (matrix x n (d + 1)).updateRow (Fin.last d) fun _ => 1
  let B : Matrix (Fin (d + 1)) (Fin (d + 1)) K := Matrix.of fun i =>
    Fin.cases (A i 0) fun j => A i j.succ - A i j.castSucc
  have he : A.det = B.det := by
    apply det_eq_of_forall_col_eq_smul_add_pred (fun _ => 1)
    · intro i
      simp only [B, of_apply, Fin.cases_zero]
    · intro i j
      simp only [B, of_apply, Fin.cases_succ, one_mul, sub_add_cancel]
  have sub : B.submatrix (Fin.last d).succAbove (0 : Fin (d + 1)).succAbove =
      matrix (delta x) n d := by
    ext i j
    simp only [B, A, submatrix_apply, Fin.succAbove_last_apply, Fin.zero_succAbove,
      of_apply, Fin.cases_succ, updateRow_ne (Fin.castSucc_ne_last _)]
    rfl
  have h := weighted_det ha (fun _ => 1)
  simp only [one_mul] at h
  rw [mass, h, he, det_succ_row B (Fin.last d), Fin.sum_univ_succ, sub]
  simp [B, A, updateRow_self]

end Ring

section Field

variable {K : Type*} [Field K] {d : ℕ} {x : ℕ → K} {n : ℕ} {a b : Fin (d + 1) → K}

/-- Right side of the d-by-d linear system. -/
def rhs (x : ℕ → K) (n d : ℕ) (i : Fin d) : K := -(delta x (n + i.val + d))

/-- The monic fit is exactly the square system with the highest coefficient fixed. -/
theorem fit_iff :
    Fit x n a ↔ a (Fin.last d) = 1 ∧ matrix x n d *ᵥ Fin.init a = rhs x n d := by
  refine and_congr_right fun h => ?_
  constructor
  · intro rows
    funext i
    have r := rows i
    unfold row at r
    rw [Fin.sum_univ_castSucc, h, mul_one] at r
    exact eq_neg_of_add_eq_zero_left r
  · intro sol i
    unfold row
    rw [Fin.sum_univ_castSucc, h, mul_one]
    exact add_eq_zero_iff_eq_neg.mpr (congrFun sol i)

/-- The coefficients computed by equation (15), when the leading block is invertible. -/
noncomputable def coefficients (x : ℕ → K) (n d : ℕ) : Fin (d + 1) → K :=
  Fin.snoc ((matrix x n d)⁻¹ *ᵥ rhs x n d) 1

/-- Nonvanishing of the leading determinant guarantees an exact fit. -/
theorem coefficients_fit (hd : (matrix x n d).det ≠ 0) :
    Fit x n (coefficients x n d) := by
  rw [fit_iff, coefficients, Fin.snoc_last, Fin.init_snoc, mulVec_mulVec,
    mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr hd), one_mulVec]
  exact ⟨rfl, rfl⟩

/-- The monic fit is unique on an invertible block. -/
theorem fit_unique (hd : (matrix x n d).det ≠ 0) :
    ∃! v : Fin (d + 1) → K, Fit x n v := by
  refine ⟨coefficients x n d, coefficients_fit hd, ?_⟩
  intro v hv
  obtain ⟨hv, hs⟩ := fit_iff.mp hv
  rw [coefficients, ← hs, mulVec_mulVec,
    nonsing_inv_mul _ (isUnit_iff_ne_zero.mpr hd), one_mulVec, ← hv]
  exact (Fin.snoc_init_self v).symm

/-- Equation (16), used only in the nonzero-mass branch of the reconstruction. -/
def estimate (x : ℕ → K) (n : ℕ) (a : Fin (d + 1) → K) : K :=
  row x n a / mass a

/-- Normalized one-step variation for two fits of the same order. -/
theorem estimate_shift (ha : Fit x n a) (hb : Fit x (n + 1) b)
    (ma : mass a ≠ 0) (mb : mass b ≠ 0) :
    (estimate x (n + 1) b - estimate x n a) * mass a * mass b * (matrix x n d).det =
      (matrix x n (d + 1)).det := by
  rw [← cross_det ha hb, estimate, estimate]
  field_simp

/-- Exact change when raising the fitted order by one without shifting. -/
theorem estimate_order {c : Fin (d + 2) → K} (ha : Fit x n a) (hc : Fit x n c)
    (ma : mass a ≠ 0) (mc : mass c ≠ 0) :
    (estimate x n c - estimate x n a) * mass a * mass c * (matrix x n d).det =
      (matrix x n (d + 1)).det := by
  rw [← order_cross_det ha hc, estimate, estimate]
  field_simp

/-- Two adjacent regular orders can never produce equal estimates
at the same origin. -/
theorem order_ne {c : Fin (d + 2) → K} (ha : Fit x n a) (hc : Fit x n c)
    (ma : mass a ≠ 0) (mc : mass c ≠ 0) (hd : (matrix x n (d + 1)).det ≠ 0) :
    estimate x n c ≠ estimate x n a := by
  intro h
  apply hd
  rw [← estimate_order ha hc ma mc, h, sub_self, zero_mul, zero_mul, zero_mul]

/-- With invertible leading block, equality is equivalent to a vanishing next minor. -/
theorem stable_iff (ha : Fit x n a) (hb : Fit x (n + 1) b)
    (ma : mass a ≠ 0) (mb : mass b ≠ 0) (hd : (matrix x n d).det ≠ 0) :
    estimate x (n + 1) b = estimate x n a ↔ (matrix x n (d + 1)).det = 0 := by
  rw [← estimate_shift ha hb ma mb]
  simp [ma, mb, hd, sub_eq_zero]

/-- Detect denominator failure from the leading second-difference block alone. -/
theorem mass_ne_zero_iff (ha : Fit x n a) (hd : (matrix x n d).det ≠ 0) :
    mass a ≠ 0 ↔ (matrix (delta x) n d).det ≠ 0 := by
  have h := congrArg (fun c => c ≠ 0) (mass_det ha)
  simpa [mul_ne_zero_iff, hd] using h

/-- On the regular branch the change is a ratio of four observable minors.
Only adjacent windows are used. -/
theorem variation (hd : (matrix x n d).det ≠ 0) (hd' : (matrix x (n + 1) d).det ≠ 0)
    (hq : (matrix (delta x) n d).det ≠ 0) (hq' : (matrix (delta x) (n + 1) d).det ≠ 0) :
    estimate x (n + 1) (coefficients x (n + 1) d) - estimate x n (coefficients x n d) =
      (matrix x n (d + 1)).det * (matrix x (n + 1) d).det /
        ((matrix (delta x) n d).det * (matrix (delta x) (n + 1) d).det) := by
  have ha := coefficients_fit hd
  have hb := coefficients_fit hd'
  have ma := (mass_ne_zero_iff ha hd).mpr hq
  have mb := (mass_ne_zero_iff hb hd').mpr hq'
  have m : (matrix (delta x) n d).det * (matrix (delta x) (n + 1) d).det =
      ((matrix x n d).det * mass (coefficients x n d)) *
      ((matrix x (n + 1) d).det * mass (coefficients x (n + 1) d)) := by
    rw [mass_det ha, mass_det hb, mul_mul_mul_comm ((-1 : K) ^ d), ← pow_add,
      (Even.add_self d).neg_one_pow, one_mul]
  rw [eq_div_iff (mul_ne_zero hq hq'), m, ← estimate_shift ha hb ma mb]
  ac_rfl

/-- Determinant-only formula for the vertical step of the table.
For real observations its sign depends only on the two second-difference
minors when both orders are regular. -/
theorem order_variation (hd : (matrix x n d).det ≠ 0) (hd' : (matrix x n (d + 1)).det ≠ 0)
    (hq : (matrix (delta x) n d).det ≠ 0) (hq' : (matrix (delta x) n (d + 1)).det ≠ 0) :
    estimate x n (coefficients x n (d + 1)) - estimate x n (coefficients x n d) =
      -((matrix x n (d + 1)).det ^ 2) /
        ((matrix (delta x) n d).det * (matrix (delta x) n (d + 1)).det) := by
  have ha := coefficients_fit hd
  have hc := coefficients_fit hd'
  have ma := (mass_ne_zero_iff ha hd).mpr hq
  have mc := (mass_ne_zero_iff hc hd').mpr hq'
  have m : (matrix (delta x) n d).det * (matrix (delta x) n (d + 1)).det =
      -(((matrix x n d).det * mass (coefficients x n d)) *
      ((matrix x n (d + 1)).det * mass (coefficients x n (d + 1)))) := by
    rw [mass_det ha, mass_det hc, mul_mul_mul_comm ((-1 : K) ^ d), ← pow_add,
      ← Nat.add_assoc, pow_succ, (Even.add_self d).neg_one_pow, one_mul, neg_one_mul, neg_neg]
  rw [eq_div_iff (mul_ne_zero hq hq'), m, mul_neg, neg_inj, sq]
  conv_rhs =>
    lhs
    rw [← estimate_order ha hc ma mc]
  ac_rfl

end Field

#print axioms order_variation
#print axioms order_ne
#print axioms estimate_order
#print axioms variation
#print axioms mass_det
#print axioms fit_unique
#print axioms cross_det
#print axioms estimate_shift
#print axioms stable_iff

end OKHAM.Hankel
