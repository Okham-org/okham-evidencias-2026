import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic
import LinearFluidInvariant

/- Compare the explicit scalar profiles, taking the metric and field reductions
as inputs. The logarithmic change of variable is introduced in this audit. -/
namespace CurvatureComparison

theorem separated (x y w : ℝ) (hy : 0 < y) (hw : 0 < w) :
    let j := (1+3*w^2)*y^2
    let k := 12*x^2-8*x*y+(3+2*w+3*w^2)*y^2
    0 < j ∧ j < k := by
  dsimp only
  constructor
  · positivity
  · have hp : 0 < (2+6*w)*y^2 := by positivity
    linarith [sq_nonneg (3*x-y)]

theorem above_one (x y w : ℝ) (_hy : 0 < y) (hw : 0 < w) :
    1 < LinearFluidInvariant.Ratio w x y := by
  unfold LinearFluidInvariant.Ratio
  apply (lt_div_iff₀ (by positivity)).mpr
  linarith [sq_nonneg (3*(x/y)-1)]

theorem radiation :
    let x := (3 : ℝ)/7
    let y := x
    let w := (1 : ℝ)/3
    (1+3*w^2)*y^2 = 12/49 ∧ 12*x^2-8*x*y+(3+2*w+3*w^2)*y^2 = 72/49 := by
  norm_num

theorem inverse_fourth_echo {r : ℝ} (_hr : 0 < r) (t L : ℝ) (n : ℕ) :
    let K := fun s : ℝ => 72 / (49 * (r * Real.exp (-s))^4)
    K (t + n * L) = Real.exp (4 * (n * L)) * K t := by
  dsimp only
  rw [neg_add, Real.exp_add, Real.exp_neg (n * L), mul_pow, mul_pow, mul_pow, inv_pow]
  rw [show (4 : ℝ) * (n * L) = (4 : ℕ) * (n * L) by norm_num, Real.exp_natCast_mul 4 (n*L)]
  simp only [div_eq_mul_inv, mul_inv, inv_inv]
  ring

theorem distinct (K : ℝ → ℝ) (low : ∃ t, K t < 0) (r : ℝ → ℝ)
    (hr : ∀ t, 0 < r t) : ¬ ∀ t, K t = 72 / (49*(r t)^4) := by
  rintro h
  obtain ⟨t, ht⟩ := low
  rw [h t] at ht
  have pos := hr t
  exact ht.not_ge (by positivity)

#print axioms radiation
#print axioms separated
#print axioms above_one
#print axioms inverse_fourth_echo
#print axioms distinct
end CurvatureComparison
