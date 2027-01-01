import Hankel
import Mathlib.GroupTheory.Perm.Fin

/- Brezinski and Redivo-Zaglia (2018). Fixed order on the regular branch. -/
namespace Forensic
open OKHAM.Hankel Matrix
noncomputable section
variable {K : Type*} [Field K] {d n : ℕ} {x : ℕ → K}

def H (y : ℕ → K) (m k : ℕ) :=
  (Matrix.of fun i j : Fin k => y (m + i.val + j.val)).det

def shanks (y : ℕ → K) (m k : ℕ) :=
  H y m (k+1) / H (delta (delta y)) m k

theorem normalizer {a : Fin (d+1) → K} (ha : Fit x n a) :
    (matrix x n d).det * row x n a = (-1:K)^d * H x n (d+1) := by
  let A := Matrix.of fun i j : Fin (d+1) => x (n+i.val+j.val)
  let B : Matrix (Fin (d+1)) (Fin (d+1)) K := Matrix.of fun i j =>
    Fin.cases (A 0 j) (fun k => A k.succ j - A k.castSucc j) i
  have he : A.det = B.det := by
    apply det_eq_of_forall_row_eq_smul_add_pred (fun _ => 1)
    · intro j
      simp [B]
    · intro i j
      simp [B]
  have hr : (matrix x n (d+1)).updateRow (Fin.last d) (fun j => x (n+j.val)) =
      B.submatrix (finRotate (d+1)) id := by
    ext i j
    cases i using Fin.lastCases with
    | last => simp [B, A]
    | cast i =>
      have e : finRotate (d+1) i.castSucc = i.succ := finRotate_of_lt i.isLt
      simp only [updateRow_ne (Fin.castSucc_ne_last _), matrix, of_apply, submatrix_apply,
        e, id_eq, B, Fin.cases_succ, A, Fin.val_succ, Fin.val_castSucc, delta]
      rw [show n+(i.val+1)+j.val = n+i.val+j.val+1 by omega]
  change _ = _ * A.det
  rw [OKHAM.Hankel.row, weighted_det ha (fun j => x (n+j.val)), hr, det_permute, sign_finRotate, he]
  simp

/- The normalized OKHAM quotient is exactly equation (1). -/
theorem fitted_is_shanks (hd : (matrix x n d).det ≠ 0)
    (hq : (matrix (delta x) n d).det ≠ 0) :
    estimate x n (coefficients x n d) = shanks x n d := by
  have ha := coefficients_fit hd
  have ma := (mass_ne_zero_iff ha hd).mpr hq
  change _ / mass _ = H x n (d+1) / (matrix (delta x) n d).det
  rw [div_eq_div_iff ma hq]
  apply mul_left_cancel₀ hd
  rw [← mul_assoc, normalizer ha, mul_left_comm _ (H x n (d+1)), mass_det ha]
  ac_rfl

/- Equation (10) of 2018 on the common regular domain. -/
theorem eq10 (hd : (matrix x n d).det ≠ 0) (hd' : (matrix x (n+1) d).det ≠ 0)
    (hq : (matrix (delta x) n d).det ≠ 0) (hq' : (matrix (delta x) (n+1) d).det ≠ 0) :
    H (delta x) n (d+1) * H (delta x) (n+1) d =
    H (delta (delta x)) n d * H x (n+1) (d+1) -
      H (delta (delta x)) (n+1) d * H x n (d+1) := by
  have e := variation hd hd' hq hq'
  rw [fitted_is_shanks hd' hq', fitted_is_shanks hd hq, shanks, shanks] at e
  change H x (n+1) (d+1) / (matrix (delta x) (n+1) d).det -
    H x n (d+1) / (matrix (delta x) n d).det =
    (H (delta x) n (d+1) * H (delta x) (n+1) d) /
      ((matrix (delta x) n d).det * (matrix (delta x) (n+1) d).det) at e
  rw [← (eq_div_iff (mul_ne_zero hq hq')).mp e]
  change _ = (matrix (delta x) n d).det * H x (n+1) (d+1) -
    (matrix (delta x) (n+1) d).det * H x n (d+1)
  field_simp

/- First relation after (8) with k = d+1 on the common domain. -/
theorem after8 (hd : (matrix x n d).det ≠ 0) (hd' : (matrix x n (d+1)).det ≠ 0)
    (hq : (matrix (delta x) n d).det ≠ 0) (hq' : (matrix (delta x) n (d+1)).det ≠ 0) :
    shanks x n (d+1) = shanks x n d -
      (H (delta x) n (d+1))^2 / (H (delta (delta x)) n (d+1) * H (delta (delta x)) n d) := by
  have e := order_variation hd hd' hq hq'
  rw [fitted_is_shanks hd' hq', fitted_is_shanks hd hq, neg_div, mul_comm
    (matrix (delta x) n d).det] at e
  rw [sub_eq_iff_eq_add.mp e, add_comm, ← sub_eq_add_neg]
  rfl

#print axioms normalizer
#print axioms fitted_is_shanks
#print axioms eq10
#print axioms after8
end
end Forensic
