# Mission 003 continuation · Can an inhomogeneous record survive a closed bounce?

This is an analytical continuation of the [homogeneous model](2026-12-08-mission-003.md),
at TIME source commit [`f6edc5b`](https://github.com/tcarrw/time/commit/f6edc5b89eab8625956e060e52f6aa9180c3342a).
The calculation yields three different results: exact constraint-compatible
localized data, invertible finite-time linear transfer, and a readout-dependent
asymptotic transfer. Each uses standard Einstein–scalar dynamics on one
connected spacetime. See [competing mechanisms](2026-12-08-mission-003-mechanisms.md)
and the [source review and critique](2026-12-08-mission-003-review.md).

## 1. Background and an exact localized pair of preparations

Use c = ℏ = 1, metric signature (−,+,+,+), two free canonical real scalars
and a positive cosmological constant. In proper time τ the background is
ds² = −dτ² + a²(τ)dΩ₃², with a a length and dΩ₃² the metric on the unit
three-sphere. Write λ = Λ/3, and rotate the two fields to σ along the
background momentum and s perpendicular to it. The constant background
momentum is J > 0, with a³ σ̇ = J and ṡ = 0. The Friedmann equation is

```text
H² = λ − a⁻² + D a⁻⁶,    D = 4πG J²/3,    H = ȧ/a.
```

The large-radius branch for 0 < D < 4/(27λ²) bounces at a positive
minimum a_b. D has units L⁴. The background is symmetric in a about
τ = 0. Proper time is regular at H = 0.

**Question.** Can two different matter data sets with support for their
difference in a ball satisfy the full gravitational constraints with *the
same* induced metric and extrinsic curvature?

On a contracting Cauchy slice τ_i < 0, keep its FLRW data `h = a_i² γ`
and `K = H_i h`, with K = ½ℒ_n h for the future unit normal n and γ
the unit sphere metric. Keep both scalar values spatially constant,
choosing the origin s = 0 there. Let θ(x) be a smooth real bump supported
in an open ball, equal to θ₀ on a smaller ball of radius r, and choose
0 < |θ₀| < π/2. Set the normal velocities to

```text
(n·∇σ, n·∇s) = J a_i⁻³ (cos θ(x), ± sin θ(x)).
```

The stress projected onto the slice has energy density
`ρ = ½[(n·∇σ)² + (n·∇s)² + |Dσ|² + |Ds|²] = J²/(2a_i⁶)`
and zero momentum density because both spatial gradients vanish. Thus
`³R + K² − KᵢⱼKⁱʲ = 2Λ + 16πGρ` and the momentum constraint are
exactly the background constraints for either choice. This argument also
checks an objection to pure linear entropy initial data: adding only a
velocity perturbation in s while keeping σ̇ fixed would increase ρ at
quadratic order. Here the cos θ factor supplies the required correction.

On the plateau the data coincide with those of a globally homogeneous
solution whose scalar velocity is rotated by ±θ₀. Geometric uniqueness
on the common domain of dependence gives that solution inside the plateau's
causal development. If the elapsed conformal time to a central reception
event at τ_f > 0 is less than r, the event is in this domain. The metric
there is the exact homogeneous bouncing metric, and the scalar quotient

```text
R = (∇s · ∇σ)/(∇σ · ∇σ) = ±tan θ₀
```

is well defined because ∇σ is timelike and nonzero there. The plateau can
cross the local H = 0 surface for sufficiently nearby finite slices.
One can specify the observation event using the normal observer through
the tagged center of the initial ball and its accumulated proper time.
This uses no slicing-dependent comparison of coordinate velocities.
The two globally continued metrics are also isometric under the exact
reflection symmetry of the matter action, wherever the corresponding
developments exist.

**What is accessible.** R is invariant under spacetime diffeomorphisms,
but odd under the reflection s ↦ −s. The sign readout needs a reference
that fixes orientation in the internal field space. A metric-only receiver
or one restricted to internal reflection-invariant observables cannot
recover this sign. The receiver and the selection of localized initial
velocities are idealized inputs. Initial constraint compatibility does
not implement an actuator.

**Independent countercheck and alternative readout.** For a bump-present
preparation compared with θ = 0, an invariant of the two fields can
distinguish the cases without an orientation convention. At an initial
transition-zone point where dθ ≠ 0, define the two-form W = dσ ∧ ds.
Use local Gaussian proper time t from the initial surface. Put
V = J/a_i³. Since the initial spatial derivatives vanish, directly
expanding the gradients gives
`W₀ᵢ = ±V² ∂ᵢθ t + O(t²)` and `Wᵢⱼ = O(t²)`.
It follows that `−WᵤᵥWᵘᵛ/2 = V⁴ |dθ|²_h t² + O(t³)`.
The squared invariant is unchanged by constant field translations
and O(2) rotations or reflections. It vanishes identically in the
unperturbed homogeneous development. This distinguishes a different
pair of inputs, not the ± pair, and these two geometries need not
coincide. The Taylor result is local in time and does not prove a
global bounce for a general inhomogeneous geometry.

**Decision.** Exact finite-time survival is possible for this local
plateau in the existing connected model. Nonlinear global stability
and engineering of the initial data are separate problems.

## 2. Linear field and the receiver's causal domain

For independent verification, vary the free scalar equation for s. Under
an infinitesimal diffeomorphism generated by ξ, its perturbation changes
by the Lie derivative ξ·∂s_background, which vanishes. The metric
variation of □ acting on constant s_background vanishes as well. The
linear stress tensor of the s sector is zero. Consequently pure δs with
δσ = δg = 0 solves the full coupled system at *linear* order, including
the constraints. For a unit S³ harmonic satisfying
−Δ_γY_n = n(n+2)Y_n, write δs = u_n(τ)Y_n. Let k_n² = n(n+2) be the
dimensionless eigenvalue. Then

```text
(a³ u̇_n)̇ + a k_n² u_n = 0,
π_n = a³ u̇_n,    (u̇_n, π̇_n) = (a⁻³ π_n, −a k_n² u_n).
```

The coefficient matrix is smooth at H = 0 and trace zero. Therefore
the finite-time fundamental matrix has determinant one, by differentiating
the determinant or by checking directly that
`u₁π₂ − u₂π₁` is conserved for any two solutions of the same mode.
The symplectic map preserves the full pair of Cauchy coefficients.
A detector observing only one functional or only part of a slice can
still lose information. This argument controls the independent entropy
field. Curvature or density perturbations in the adiabatic sector
require their own constraint analysis. The inhomogeneous n = 1 entropy
mode is permitted here because its background is constant, independently
of exceptions for certain n = 1 metric scalar harmonics.

For original named fields (φ, χ) with momenta (P, Q), Q ≠ 0, the rotation
can be chosen with `δs = (Q δφ − P δχ)/J`. The variation of φ at fixed
χ is `δφ − (P/Q)δχ = Jδs/Q`. Its validity is local where χ is a usable
clock, with calibration of the named fields. As |τ| tends to infinity,
χ̇ ∝ a⁻³ approaches zero and the inverse conversion from χ error to
proper-time error grows unbounded. Ordinary proper time does not have
that loss of calibration.

### Causal span, including the near-critical regime

Conformal time η satisfies dη = dτ/a. A receiver point x can depend on
initial support U only if the unit sphere distance d(x,U) is at most
`η_f − η_i`. This follows from the radial null speed on the conformally
related static cylinder. For short intervals the antipodal region is
outside the domain. Conversely, choose a smooth compactly supported
final field in a receiver ball and set its final momentum to zero.
Backward wave evolution exists. Finite propagation keeps its initial
support inside the receiver ball enlarged by η_f − η_i. This supplies
an independent linear construction of a localized input with a nonzero
output. It uses full freely specified initial data, and does not give
an inverse when the actual sender can vary only a restricted set.

Finite *total* conformal time alone does not imply that some angular
region is out of reach over the full bounce. Let q = D/a_b⁴, so
`λa_b² = 1−q` and `0 < q < 1/3` on the large branch. With
z = a_b/a, `a_b²H² = (1−z²)[1−q(1+z²+z⁴)]`. Changing variables from
a to z in `dη = da/(a² H)` on the expanding half gives

```text
η_* = ∫₀¹ dz / √[(1−z²)(1−q(1+z²+z⁴))].
```

This is finite for fixed q < 1/3 and larger than π/2 for q > 0.
At q = 0 it equals π/2. At q ↑ 1/3 the integrand increases to
`√3 / [(1−z²)√(2+z²)]`, whose integral diverges at z = 1.
Thus a sufficiently early and sufficiently late finite slice can
have Δη > π, the sphere's diameter. Causal permission for a
given pair of points establishes neither a nonzero response for
every source nor recovery of all modes. For a late enough sender,
the remaining conformal time still tends to zero and fixes a
future causal restriction for each observer. Taking the critical
limit does not justify treating the double-root background as a
regular bouncing solution.

## 3. Frozen readout can discard or mix a mode

Define a signed angular coordinate
`θ = sgn(τ) arccos(a_b/a)` with θ in (−π/2,π/2).
The factorization above gives `dθ/dη = w`, where
`w = √[1−qg(θ)]` and `g(θ) = 1 + cos²θ + cos⁴θ`.
It is positive through the bounce. Transforming
`(a²u_η)'_η + a²k_n²u = 0`, and cancelling the constant a_b²,
gives the exact differential operator

```text
L_q u = (p_q u′)′ + k_n² r_q u = 0,
p_q = sec²θ w,    r_q = sec²θ / w,
```

where primes now mean θ derivatives. Let y_± be the positive distance to
the corresponding endpoint. Near either endpoint p and r are y⁻² times
even analytic functions with nonzero leading coefficients. The indicial
equation is `α(α−3)=0`. The equations preserve parity in y, so the
even series starting at exponent zero has no source at the odd
resonant order 3, while the odd series starts at y³. The basis can be
normalized as

```text
u = A_±[1 + k_n² y_±²/(2(1−q)) + O(y_±⁴)]
  + B_± y_±³[1+O(y_±²)].
```

The convergence and parameter dependence follow from the regular singular
expansions locally at each endpoint and ordinary differential equation
dependence in the interior. For q in a neighborhood of zero the
normalized bases are analytic in q. Only A_+ is seen by an ideal readout
of the frozen future value. It is a rank-one linear functional of the
full two-dimensional mode data. This does not contradict the conserved
finite-time symplectic form. A proper-time field derivative decays, and
the canonical momentum can instead grow for a generic frozen component
because of the a³ factor. A remote-time limit cannot be substituted for
an ordinary finite-time phase-space measurement.

### Exact de Sitter control and first variation

At q = 0, the geometry is closed de Sitter and θ = η is its conformal
coordinate. For n ≥ 1 two independent complex conjugate solutions are

```text
u_±(θ) = [sinθ ± i(n+1)cosθ] exp[± i(n+1)θ].
```

To derive the form, put v = secθ u, reducing the equation to
`v″ + [(n+1)² − 2 sec²θ]v = 0`. Apply
`∂_θ + tanθ` to the free wave `exp[±i(n+1)θ]`, or substitute
and differentiate. The solutions are independent for n ≥ 1. Both
lead values have ratio `A_+/A_− = (−1)^n`, so the past pure decaying
solution is also pure decaying at the future endpoint. This result
does not apply to n = 0, where the two independent solutions are
a constant and an integral of a⁻³ in proper time. The q = 0
background has no rolling matter clock.

**Question.** Do two preparations with the same past frozen value,
but different subleading data, remain indistinguishable to the future
frozen readout when q is positive? The pure-decaying past solution d_q
is fixed by A_− = 0 and B_− = 1. At q = 0, d_0 decays at both endpoints
and `B_+(0) ≠ 0`. Set v = ∂_q d_q at q = 0. Differentiating (L_q d_q = 0)
gives `L₀v = −(p₁d₀′)′ − k_n²r₁d₀`, with
`p₁ = −g sec²θ/2` and `r₁ = g sec²θ/2`.
Multiply by d₀ and subtract v L₀d₀. Integrating by parts gives the
endpoint Wronskian. Its past contribution vanishes by normalization.
At the future endpoint `d₀ ∼ B_+(0)y_+³`, so the Wronskian is
`3 B_+(0) A_+'(0)`. The boundary term from integrating
`−d₀(p₁d₀′)′` vanishes at both endpoints. Therefore

```text
3 B_+(0) A_+'(0) =
  −½ ∫ g sec²θ [(d₀′)² + k_n² d₀²] dθ < 0,
```

where the integral covers (−π/2,π/2). The integrand is integrable
and not identically zero. Thus for each fixed n ≥ 1, arbitrarily
small positive scalar backreaction produces a nonzero leading
future coefficient from this previously pure-decaying past mode.
The result holds for sufficiently small positive q for that mode.
It is not a bound uniform in n or a statement for all q.

For n = 1, d₀ = cos³θ and B_+(0) = 1. Expanding the integrand before
the prefactor ½ gives
`9 cos²θ + 3 cos⁴θ + 3 cos⁶θ − 6 cos⁸θ`, with integral 315π/64.
This uses `∫ cos^(2m)θ dθ = π binom(2m,m)/4^m` over that interval,
which follows by integration by parts. Hence

```text
A_+(q) = −(105π/128) q + O(q²)     (n = 1, B_− = 1).
```

The normalization is tied to the dimensionless angular distance y,
not to inverse scale factor. The sign and coefficient were obtained
independently using q above and δ = D/(λ a_b⁶) in the theorist pass.
They agree because q = δ/(1+δ), with unit derivative at zero.
Symbolic differentiation checked the mode solution and exact integration
moments. This is a model-specific transfer calculation. No survey
supports a priority or novelty claim in the literature.

### Where mixing fails again

The independent skeptic also found a nonperturbative qualification.
For fixed physical k_n², the condition A_+(q) = 0 is equivalent
to k_n² being an eigenvalue E_j(q) of the weighted one-dimensional
problem `−(p_q u′)′ = E r_q u`, with the cubic-decay branch at both
ends. The constant branch is not square integrable in r_q dθ.
Under the η change of variables and v = a u this is a Schrödinger
operator `−d²/dη² + a″/a` on the finite conformal interval.
The potential is asymptotic to 2 divided by the squared distance
to either endpoint. The decaying branch is the only square-integrable
branch there. For fixed q < 1/3 the quadratic form is bounded below
and its domain embeds compactly in L² on the finite interval, so the
spectrum is discrete. The eigenvalues are simple by the Wronskian
criterion for this separated problem.

At q = 0, put z = sinθ and u = (1−z²)^(3/2)Y(z). Substitution gives
`(1−z²)Y″ − 5zY′ + (E−3)Y = 0`. For E_j(0) = j(j+2),
the Gegenbauer polynomial of degree j−1 with parameter 2 solves it
and has j−1 interior zeros. Sturm oscillation orders these as the
entire spectrum, j ≥ 1. For q₂ > q₁ the factor
`w(q₂)/w(q₁) ≤ √[(1−q₂)/(1−q₁)] < 1` since g ≥ 1.
Then p decreases and r increases uniformly by the respective factors.
The min–max principle gives
`E_j(q₂) ≤ [(1−q₂)/(1−q₁)] E_j(q₁)`.
Positive coefficient comparison also gives continuity on any compact
subcritical q interval.

For each fixed j, E_j(q) tends to zero as q approaches 1/3.
Indeed, the conformal length of any fixed θ neighborhood of the
bounce tends to infinity, with a bounded ratio of maximum to
minimum a in that neighborhood. In η the Rayleigh quotient is
`∫a² |u_η|²/∫a²|u|²`. A j-dimensional subspace of Dirichlet sine
functions on the growing central interval, extended by zero outside,
bounds E_j by a fixed multiple of the squared j-th sine wavenumber.
That tends to zero. Thus for fixed n ≥ 1, every j > n crosses the
level k_n² exactly once. The crossing parameters are distinct,
increase with j, and accumulate only at the critical q = 1/3,
since the spectrum is unbounded at every subcritical parameter.
The j = n crossing is at q = 0. Consequently the decaying-to-frozen
matrix entry vanishes at an infinite sequence of background parameters
even though it is nonzero near zero and away from those resonances.
This is a spectral statement about a calibrated asymptotic global
harmonic, with no implication that a local finite receiver can tune
the background or resolve the zeros.

The zeros are simple. The differentiated Wronskian at any crossing has
future term `3 w(π/2) B_+ ∂_qA_+`, and the interior integral is
`∫[(∂_q p)(d′)² − k_n²(∂_q r)d²] < 0`. Here d is the nontrivial
decaying eigenfunction, ∂_q p < 0 and ∂_q r > 0. The endpoint
normalizations are regular at every subcritical crossing.

## 4. A regular metric mode and an independent nonlinear obstruction

For n ≥ 2, the trace-free scalar harmonic Hessian is nonzero and
longitudinal gauge is available in the usual scalar decomposition of
closed FLRW. For the longitudinal scalar metric potentials use
`g₀₀ = −(1+2ΦY_n)` and `hᵢⱼ = a²(1−2ΦY_n)γᵢⱼ`.
They agree by the trace-free spatial equation since canonical scalar
matter is free of linear anisotropic stress. Suppress the common Y_n
factor. Let `U = Φ̇+HΦ`, `σ̇ = J/a³`. The Hamiltonian and momentum
equations read

```text
(3−k_n²)Φ/a² − 3HU = 4πG(σ̇ δσ̇ − σ̇²Φ),
U = 4πG σ̇ δσ.
```

For the first identity, the intrinsic curvature variation is
`δ(³R) = 4(Δ_γ+3)ΦY_n/a²` and the mixed extrinsic curvature is
`Kⁱⱼ = (H − UY_n)δⁱⱼ` to first order. Insert these into the
Hamiltonian constraint. The momentum equation follows from the spatial
derivative of the same K and the scalar momentum density. With
`σ̈ = −3Hσ̇`, substitute the momentum constraint into the first equation
and obtain `U̇+6HU = [4πGσ̇²+(3−k_n²)/a²]Φ`.
Expanding U and using the background `Ḣ = 1/a² − 4πGσ̇²` yields

```text
Φ̈ + 7HΦ̇ + [6λ + (k_n²−8)/a²] Φ = 0.
```

Sufficiency can be checked independently of the elimination steps.
If Φ solves the displayed equation, reconstruct δσ from U. Both
constraints and the trace-free spatial equation vanish. Any remaining
linearized Einstein residual is spatial and proportional to Y_n times
the identity in mixed spatial components. The spatial Bianchi identity
has zero matter divergence to first order because the background σ has
no spatial derivative and satisfies its equation. It forces the spatial
gradient of that residual coefficient times Y_n to vanish, and therefore
the coefficient is zero for a nonconstant harmonic. The temporal
Bianchi identity then gives the perturbed scalar equation since σ̇ ≠ 0.
Thus regularity of this equation at H = 0 has physical content within
this sector. The first-order system for `(Φ,a⁷Φ̇)` also has determinant-one
finite-time transfer, an ODE statement without an identification of its
normalization with the reduced gravitational symplectic form. The
reconstruction does divide by σ̇. It is valid at finite time with D > 0,
and not a degree-of-freedom count at D = 0 or at asymptotic infinity.
Exceptional n = 0,1 metric harmonics are excluded and would need
separate constraints and gauge treatment.

**Independent second-order check.** An arbitrary solution of the
linear, metric-free entropy equation need not be tangent to a smooth
family of exact constrained data on compact S³. Suppose first-order
metric and σ data vanish and the s perturbation data are
(s₁, π₁), where π₁ is the perturbation of the scalar normal velocity.
The background s is constant and its normal velocity is zero. The
second-order momentum constraint can be integrated against a
background spatial Killing vector X. To see the gravitational term,
write `K = H_i h + K̃` on the initial slice. The divergence of the
background term is zero for any h since H_i is a constant. The first
nonzero term in K̃ is second order, so the second-order divergence is
taken with the background connection. Its integral paired with X
vanishes by integration by parts on compact S³ and the antisymmetry
of ∇X acting on a symmetric tensor. The σ matter term is proportional
to `∫ X(σ₂) dvol_h`, which is zero since its background normal
velocity is constant and X is divergence-free. The necessary remaining
condition is

```text
∫_{S³} π₁ X(s₁) dvol_h = 0    for each spatial Killing field X.
```

Choose s₁ smooth and localized with X(s₁) not identically zero, and
π₁ a positive constant multiple of X(s₁), with that constant carrying
the units needed for a normal velocity. The integral is strictly
positive. This is a counterexample to automatic embeddability with
that pure entropy tangent, in the usual differentiable perturbation
expansion. It does not forbid different first-order gravitational
data carrying compensating charge. The exact plateau family evades
this obstruction because s₁ vanishes on the initial slice, and the
adjustment of the parallel velocity solves the energy constraint
at every order. The charges are conserved by the linear wave. On the unit sphere
the time-dependent expression is `∫ a³u̇ X(u) dΩ₃`. Its derivative is
`a∫ Δ_γu X(u)dΩ₃ + a³∫ u̇ X(u̇)dΩ₃`. Each term is zero by
skew-adjointness of X and commutation of X with Δ_γ.

**A constructive converse for this data problem.** For any smooth
(s₁,π₁) obeying all these Killing orthogonality conditions,
keep h and σ spatially fixed, set s = s₀ + εs₁ and its normal velocity
to επ₁, and solve on the background sphere

```text
Dⱼ Sʲᵢ = 8πG π₁ Dᵢs₁,     Sᵢⱼ = D_(i V_j).
```

Here the Einstein momentum sign is for the future normal and
positive K = ½ℒ_n h. The operator on the vector V is elliptic:
its principal symbol at nonzero ξ is
`−(|ξ|²Vᵢ + ξᵢξ·V)/2`. It is self-adjoint by integration by
parts on the compact slice. Pairing it with V gives minus the
squared L² norm of the symmetrized gradient, so its kernel is
exactly the Killing fields. The Fredholm alternative and elliptic
regularity then give a smooth solution under precisely the
orthogonality conditions. Set
`Lᵢⱼ = Sᵢⱼ − ½ hᵢⱼ tr_h S` and `K = H_i h + ε²L`.
The momentum equation now holds exactly because h is fixed and
Dσ = 0. The Hamiltonian equation is solved pointwise by setting σ's
normal velocity to the positive square root of

```text
[³R + (tr_h K)² − |K|²_h − 2Λ]/(8πG)
       − ε²(π₁² + |Ds₁|²_h).
```

At ε = 0 this is `(J/a_i³)² > 0`, and the radicand remains
positive for all sufficiently small ε by smoothness and compactness.
Thus this is a smooth exact family with the stipulated first-order
tangent. Within this fixed-slice, free-field, rolling-background
problem the charges are necessary and sufficient. Solving the
elliptic equation can require a global second-order metric correction,
even if the linear input is supported in a small ball. The result
is about constraint integrability, not localized dynamical control
or global nonlinear stability. For π₁ = 0 the elliptic correction
can be zero, giving the explicit scalar-position family with
compensating parallel velocity. The velocity-plateau family is
another exact case.

### First local metric response of an exact position preparation

For the exact position data s = s₀ + εs₁ with normal s velocity zero,
the compensating σ velocity above leaves the initial intrinsic metric,
K and density unchanged, but the spatial stress is anisotropic at
quadratic order. Use Gaussian normal time t for a short interval from
that slice. For K = ½∂ₜh the mixed spatial Ricci components satisfy
`Rⁱⱼ = ³Rⁱⱼ + ∂ₜKⁱⱼ + (tr K)Kⁱⱼ`. This follows by raising an
index in the usual Gaussian-normal Ricci formula; the derivative of
the inverse metric cancels the explicit quadratic mixed K term.
For free canonical scalars the trace-reversed Einstein equation is
`Rⁱⱼ = Λδⁱⱼ + 8πG(Dⁱσ Dⱼσ + Dⁱs Dⱼs)`.
At t = 0, the intrinsic Ricci tensor and K are isotropic. Taking
the trace-free part gives the exact initial response

```text
∂ₜ(Kⁱⱼ)^TF |₀ = 8πG ε² (Dⁱs₁ Dⱼs₁)^TF.
```

This observable shear derivative of the tagged normal congruence
vanishes where the gradient vanishes and is unchanged under the
opposite-sign preparation. It is a concrete gravitational response
to gradient energy even when the initial energy and spatial geometry
match the background. The subsequent integrated receiver response,
for example along a finite worldline that encounters the gradient
region, needs second-order propagation with the constraints enforced.

## 5. What would falsify the useful extensions?

- A finite-interval readout restricted to field-reflection-invariant
  observables cannot distinguish the sign pair in the exact construction.
  A physically supplied reference must enter the observables or equations
  before sign recovery is a claim about a detector.
- Invertibility on full linear Cauchy data does not establish nonlinear
  stability. The s stress enters quadratically. Generic gradient energy
  can dilute as a⁻² while the homogeneous scalar kinetic density dilutes
  as a⁻⁶. Absolute dilution relative to Λ and relative smallness in the
  matter sector are different tests.
- A smooth globally hyperbolic continuation with the original compact
  Cauchy topology cannot by itself produce a disconnected daughter
  Cauchy component. The exact construction tests inheritance through a
  connected formation proxy, with conventional causal propagation.
- The boundary transfer coefficient applies to a global harmonic datum.
  The localized plateau or causal support argument answers a different
  question. Neither supplies a physically acting sender or observation
  error budget for a single receiver. Any later injection in this model
  still requires an allowed ordinary causal path.

**Next calculation.** Use the regular n ≥ 2 metric reduction to compute the
first gravitational response to the localized entropy data at quadratic
order, with initial constraints and compact-slice charges enforced. Calculate a smeared receiver observable on a
specified worldline or causal patch. Compare the induced geometry to
the exact plateau and the pure linear, metric-blind case. The regular
entropy result and its first variation are already established within
their assumptions and need not be rederived to choose that calculation.
