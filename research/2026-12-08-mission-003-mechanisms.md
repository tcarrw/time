# Mission 003 continuation · Competing formation and injection models

The [closed-bounce calculation](2026-12-08-mission-003-transfer.md) concerns
ordinary evolution through a smooth minimum of the scale factor. Here the
alternative models use a gravitating vacuum wall, a quantum selection
operation, and a relational clock. The different transition rules are kept
explicit so a success in one setting does not silently become a claim
about another.

## 1. Post-formation injection through a gravitating spherical wall

**Question.** In a specified Lorentzian thin-wall geometry, can a controllable
exterior perturbation give an explicit interior response? Does the same
calculation determine formation imprint?

Use c = ℏ = 1 and gravitational coupling G > 0. A spherical pure-tension
wall (surface density and tension σ > 0) separates a Minkowski interior
from a de Sitter exterior. Set `s = 4πGσ` and `h² = Λ_+/3`. Assume
h > s > 0. Both have inverse-length units. The zero-mass static metric
functions are `f_− = 1` and `f_+ = 1−h²r²`. The normal points from
inside to outside. If R(τ_w) is shell radius and τ_w its proper time,
`β_± = n·∇r` satisfies
`β_±² = Ṙ² + f_±(R)`. The Israel angular jump gives β_−−β_+ = sR.
Subtracting the squares gives h²R², so on the signed branch

```text
β_− = AR,  β_+ = BR,
A = (h²+s²)/(2s),   B = (h²−s²)/(2s) > 0,
A²−B² = h².
```

The turning radius A⁻¹ is inside the outer static patch because A > h.
The regular expanding solution is `R = cosh(Aτ_w)/A`, taking τ_w ≥ 0.
In the Minkowski interior `t_- = sinh(Aτ_w)/A`. All Israel components
are satisfied: the angular eigenvalue is β/R, and the time eigenvalue
is `(R̈+f′/2)/β`. It equals A inside and B outside, so their jump is −s
even at Ṙ = 0. Constant tension is compatible with zero tangential
stress flux from the two vacua. In the flat-space limit with
`h² = 8πGΔV/3` and fixed vacuum density difference ΔV and wall tension,
`A → ΔV/(3σ)`, which recovers the usual thin-wall radius `3σ/ΔV`.
The Lorentzian solution alone specifies neither the preparation of a
nucleated state nor a quantum tunneling rate.

### Exact linear radial channel

Use a **single** real massless test scalar ψ extending across the wall,
with curvature coupling ξ = 1/6 and surface action
`−½∫_wall κ ψ² dvol_wall` for fixed κ ≥ 0 of inverse-length dimension.
The background value ψ = 0 leaves the wall and bulk metric unchanged
at linear order. Require ψ continuous. The only singular curvature term
in its wave equation comes from the wall's stress trace. The Einstein
trace gives `R⁴_dist = 24πGσ δ_wall = 6s δ_wall`, with the delta
defined using proper normal distance. Integrating
`(□−ξR⁴)ψ = κψ δ_wall` gives `[∂ₙψ] = (κ+s)ψ).

For a spherical wave put Ψ = rψ. On smooth sides the warped-product
formula for □ acting on Ψ/r removes the first derivative of r and gives
`(□₂−ξR⁴−(□₂r)/r)Ψ=0`. For each static vacuum side
`(□₂ r)/r = f′/r = −2Λ/3`, and `ξR⁴ = 2Λ/3). They cancel,
leaving the two-dimensional massless wave equation, locally conformal
to the flat one. There is also a *surface* cancellation:
`[∂ₙr]/R = (β_+−β_−)/R = −s), so

```text
[Ψ] = 0,   [∂ₙΨ] = κΨ.
```

This cancellation is specific to the conformal coupling, vacuum
background and spherical sector. It fails in general for a minimally
coupled scalar or an angular harmonic. For a minimally coupled
massless scalar, for example, the wall term for Ψ is
`[∂ₙΨ] = (κ−s)Ψ` and the exterior bulk potential need not vanish.
Geometry alone also allows a model with independent inside and
outside fields and reflecting boundary data, for which the
corresponding transfer is identically zero.

Use outward radial null coordinates u = t−r_* and v = t+r_* in
each side, with the obvious r_* = r inside and dr_*/dr = 1/f_+
outside. Consider an exterior incident waveform F(v_+) and reflected
wave L(u_+), with no incoming interior field before the signal. At the
wall write F_w = F(v_+(τ_w)) and let U_w be the value of the inward
interior waveform U(v_−). Center regularity requires Ψ = U(v_−)−U(u_−)
inside. The return from the center cannot reach this wall segment
because `u_{−,w} = −exp(−Aτ_w)/A < 0`, while response rays from
center reception have positive u_−. Thus at the wall the interior
outward contribution is zero. Normal derivatives of ingoing and
outgoing null waves along a future-directed timelike wall are,
respectively, plus and minus their wall proper-time derivatives.
This follows from u,v being null and the normal and tangent
differing by the sign of the spatial projection. Continuity gives
L_w = U_w−F_w. The jump is then
`2Ḟ_w−2U̇_w = κU_w`, so the retarded map is

```text
U_w(τ_w) = ∫₀^τ_w exp[−κ(τ_w−t)/2] Ḟ_w(t) dt
```

for initially vanishing pulse and response. For κ = 0 the reduced
waveform is exactly transmitted. For κ > 0 the map remains one-to-one
on eligible waveforms with fixed zero prehistory because
Ḟ_w = U̇_w + κU_w/2. This inverse is a uniqueness claim with ideal
traces, not a noise guarantee. Along the wall
`v_{−,w} = exp(Aτ_w)/A), with strictly monotonic v_+ before exit
from the exterior static chart. Choose a smooth compact exterior
pulse that intersects a finite segment in that chart. It can be
specified on an exterior annulus at the turning slice, with the
appropriate ingoing normal derivative. At r = 0 the receiver sees
`ψ(t_−,0) = 2 U′(t_−)`. The trace over the corresponding finite
interval and zero prehistory determine U and then F_w. This is a
nonzero retarded response for explicit ordinary post-formation
injection on a connected geometry with a wall.

One can also exhibit a genuine later source in the exterior patch.
Choose the ingoing packet F and a smooth switch q(t_+) that rises from
0 to 1 after the turning slice and before the packet reaches the wall.
The function q(t_+)F(v_+) solves the exterior reduced equation with
source `−q″F−2q′F′` in the flat 1+1 null-coordinate wave operator
`−∂²_t+∂²_{r_*}`. This follows by differentiating the product.
Where q changes, choose the packet support in an annulus separated
from the wall and the chart horizon. For a bulk source `(□−ξR)ψ=J_ext`
the reduced source is `r f_+ J_ext`, so the required source is
compact and entirely exterior in that switching interval. Before
the switch it and the response vanish. Once q = 1 the incident packet
obeys the homogeneous equation and the wall map above applies.
This makes causal post-formation injection explicit in the idealized
connected geometry. It still supplies no formation-state map.

### Spatially localized injection when the wall is transparent

The same signed geometry has a conformally flat glued chart which gives
a nonradial example. In common Minkowski coordinates let
`z = |x|²−t²` and `R₀ = A⁻¹). Put the shell at z = R₀² and take
`g = Ω² η`, with Ω = 1 inside and `Ω = C/(1+kz)` outside, where
`C = 1+s²/h²` and `k = h² C²/4`. Direct substitution in the
four-dimensional conformal Ricci formula gives
`Ric(g) = (12k/C²)g = 3h²g` outside. Equivalently, using
`∂_μ z = 2x_μ` and `∂_μ∂_ν z = 2η_μν`, the (x_μx_ν) terms
cancel and the remaining expression is
`12k η/(1+kz)²`. On the shell (kR₀² = s²/h²), so Ω = 1
and the outward derivative on the outer side is
`∂ₙΩ = −2kR₀/C = −s`. The Minkowski hyperboloid's mixed extrinsic
curvature is (A I). The conformal transformation shifts it by
((∂ₙΩ) I) at Ω = 1, giving the exterior (B I) and the same
Israel jump derived above. The chart describes a Lorentzian region,
and no claim is made about a full extension across its boundaries.

Let `varphi = Ωψ`; this is continuous and
`[∂ₙvarphi] = κ varphi` by the product rule and the same trace jump.
In each bulk, the conformal wave identity gives
`(□_g−R[g]/6)(Ω⁻¹ varphi) = Ω⁻³□_η varphi`.
At κ = 0 both first normal data match, so the two expressions
combine to the ordinary Minkowski wave equation
`□_η varphi = Ω³ J_ext` without a surface delta. One can verify this
without assuming a smooth conformal factor across the shell: apply
the smooth formula on each piece, then integrate across the shell
and use the matched derivative.

A smooth nonnegative compact source around an exterior point
`(t_p,x_p)` with t_p > 0 and `|x_p|²−t_p² > R₀²` can be chosen
strictly outside the wall. Take the retarded solution. A center
observation at `T = t_p + |x_p|` has interior Ω = 1 and

```text
ψ(T,0) = −(4π)^−1 ∫ Ω³(T−|y|,y) J_ext(T−|y|,y) / |y| d³y.
```

The minus sign follows from the `−∂²_t+Δ` sign convention.
Choose the bump positive on a portion of the past light cone, so
this integral is nonzero. The null ray from the source to the center
crosses the shell once. Along any future causal curve on this chart,
u = t−r is nondecreasing. A return from the center after reception
has u > 0 and cannot meet this shell segment, where u < 0. This
exhibits a spatially localized later injection with gravity present
in the prescribed background, relying on conformal coupling and
vanishing wall interaction κ. It does not infer an acausal channel
from the one-way behavior. Spectator backreaction and the existence
and preparation of the shell before this Lorentzian description
remain separate issues.

The all-angle localized result also persists for sufficiently small
nonzero κ at a fixed finite receiver time. In the conformal chart the
equation is `□_η varphi = Ω³ J_ext + κ δ_wall varphi`.
Writing R(t) = √(R₀²+t²), the surface delta in Minkowski coordinates is
`(R₀/R(t))δ(r−R(t))`, from the proper normal gradient at the wall.
The wall trace f solves `f = f₀ + κKf` by the retarded Green
function. At the wall point R(t)n and earlier shell radius R(s),
the angular integral of `δ(t−s−|R(t)n−R(s)m|)/|R(t)n−R(s)m|`
is `2π/[R(t)R(s)]`. To verify it, change the polar cosine to the distance.
The light-cone intersection exists for s < t because
`|R(t)−R(s)| < t−s < R(t)+R(s)`. With the delta and area factors this
implies `||Kf(t)||∞ ≤ ½∫₀ᵗ||f(s)||∞ds`. Iteration of the Volterra
equation gives a bound `||f(t)||∞ ≤ exp(|κ|t/2) ||f₀||∞` on a finite
interval (the j-th iterate is bounded by `(t/2)^j/j!`).
At the center, the same integral is evaluated at the unique
`s + R(s) = T` and is bounded in absolute value by
`R₀||f||∞/(1+Ṙ(s))`. Therefore a nonzero calibrated center response at
κ = 0 persists for small |κ| over that finite interval. This is a
finite-window linear stability estimate for a specified interface,
not an all-time backreaction bound. It also gives the first correction
at fixed center time: write `f = f₀ + O(κ)` on the finite segment.
Then `ψ_κ(T,0) = ψ₀(T,0) − κR₀ f̄₀(s)/(1+Ṙ(s)) + O(κ²)`,
where f̄₀ is the angular average on the shell at the retarded time s.
The sign uses the same retarded Green convention as the transparent case.
A zero angular average kills this first correction to the center
readout, without implying vanishing response elsewhere.

**Independent limits.** The wall is moving so a time-translation flux
identity for a static barrier does not guarantee conserved exterior
plus interior spectator energy. Real κ does preserve matching of the
normal bilinear wave current. This calculation is restricted to finite
causal neighborhoods and linear response. In the related flat
forever-accelerating proxy, nonzero κ yields a generic reflected tail
proportional to (−u)^{κR₀/2} near its null asymptote. Indeed U decays as
exp(−κτ_w/2) after a compact incident pulse while
u_w = −R₀ exp(−τ_w/R₀). Squaring its null derivative gives a divergent
integrated reflected flux if (0 < κR₀/2 ≤ 1/2) and the tail amplitude
is nonzero. This furnishes an explicit reason not to extend the
finite-time injection result into an all-time uniform backreaction
claim. Incoming data outside the receiver's causal past yield no local
response in the retarded model. Requiring a new disconnected Cauchy
component conflicts with a smooth globally hyperbolic Cauchy splitting.

**Decision and next calculation.** Keep this exact exterior-to-interior
center response as a check on the signed-wall machinery. Next, vary the
angular momentum or curvature coupling while keeping the signed wall
and actual causal domain. Compute the first correction to an interior
smeared retarded observable. Determine separately which bulk modes can
be prepared *before* formation in a model with a genuine nucleation
initial-state map. A semiclassical Euclidean saddle or a WKB transition
rate does not specify that map by itself.

## 2. Quantum conditioning with a physical flag

**Question.** How much sender dependence can come from a selected branch
if the selection flag is missing, delivered, or only partially resolvable?

Assume a fixed joint parent–daughter state and ordinary local quantum
operations on the parent after separation. The unnormalized conditional
daughter operators are σ_b for acceptance and ρ−σ_b for rejection,
with b ∈ {0,1}, `0 ≤ σ_b ≤ ρ`, `Tr ρ = 1` and p_b = Tr σ_b.
The independence of the daughter marginal ρ follows from
trace-preserving locality. For a receiver channel R on daughter
matter, let the carrier communicating the flag be in state κ_f
conditional on f ∈ {0,1}, independent of b and the matter state
once f is given. The actual output is

```text
Ω_b = κ₁ ⊗ R(σ_b) + κ₀ ⊗ R(ρ−σ_b).
```

Put Δ = σ₀−σ₁. Then `Ω₀−Ω₁ = (κ₁−κ₀) ⊗ R(Δ)`. Singular values of a
tensor product are pairwise products, and trace norm is contractive for
Hermitian inputs under a channel. With D_tr(X,Y) = ||X−Y||₁/2,

```text
D_tr(Ω₀,Ω₁) = D_tr(κ₁,κ₀) ||R(Δ)||₁
             ≤ D_tr(κ₁,κ₀) min(p₀+p₁, 2−p₀−p₁).
```

The last bound follows from the triangle inequality on accepted
operators and then on rejected ones. Identical carrier states
give zero distinction. An ideal classical flag reaches
`||Δ||₁` if R is the identity. The bound before the receiver
channel is sharp: take diagonal qubit operators
`ρ = diag(a,1−a)`, `σ₀ = diag(a,p₀−a)`,
`σ₁ = diag(0,p₁)`, with a = min(p₀,1−p₁).
They obey the required positivity bounds and achieve equality.
An instrument on a purification realizes these ensembles:
on the support of ρ, the parent accepts its basis outcomes
according to the diagonal ratios `(σ_b)ⱼ/ρⱼ`.

Separately, for normalized accepted states τ_p, τ_q with rates p ≥ q > 0,
choose a Helstrom effect E, with `x = Tr Eτ_p` and `y = Tr Eτ_q`
so x−y = D_tr(τ_p,τ_q). Common domination by ρ implies
`1 ≥ px + q(1−y) = q + p(x−y)+(p−q)y`. Hence
`D_tr(τ_p,τ_q) ≤ min(1,(1−q)/p)`.
The accepted subset also changes the bit prior to
`p_b/(p₀+p₁)` when the original prior is equal. Conditional
prediction can look good just because acceptance itself is biased.
Neither this discrimination bound nor the earlier perfect-conditional
bound supplies a way to deliver the flag.

A factorization is sufficient for the marginal argument, but its
absence is not sufficient for signaling. For bounded parent Kraus
operators K_i in a common representation, `ΣK_i†K_i=I` and for a
daughter effect E the exact identity is

```text
Λ†(E) − E = Σ K_i† [E,K_i].
```

Commuting operations leave every daughter effect invariant. More
generally, using the column operator formed by the K_i as an isometry
bounds the operator norm of the right side by
`||Σ[E,K_i]†[E,K_i]||^(1/2)`. Gravity would require specifying an
actual observable algebra and implementable operations. Gravitational
dressing or formal noncommutation alone does not certify a signal.

A genuinely joint **formation** map `C` is a different premise.
In a finite-dimensional model with all states on an admissible
parent code subspace P selectable, every preparation gives the same
statistics on accessible effects E exactly when `PC†(E)P` is scalar
on P for every such E. This follows by expectation-value duality:
a nonscalar compressed effect has distinct extreme eigenvalues
and eigenstate preparations attaining them. The sup of its spectral
diameter over accessible effects is the maximum possible two-state
operational distinction on that subspace. For restricted preparations
test on the actual span of admissible state differences. A proposed
quantum-gravity formation map must first justify its operations,
state space and accessible algebra before this criterion can be applied.

**Decision and next calculation.** Require an explicit, physically
available flag or joint effect in any proposed formation scenario.
For a model with central, superselected labels left fixed by
admissible operations, those labels cannot be used as writable bits
by those operations. The next calculation is to make this effect
pullback explicit in one published channel model, and to specify
the obstruction if cosmological preparation and receiver effects
cannot be defined together.

## 3. Relational time baseline

Take two d-level systems, with energy eigenvalues mℏω on the clock
and nℏω on the system for 0 ≤ m,n ≤ d−1. The joint state

```text
|Ψ⟩ = Σ c_n |d−1−n⟩_C |n⟩_S
```

has fixed total energy (d−1)ℏω. Normalize Σ|c_n|² = 1.
Subtracting that fixed energy gives the stationary constraint.
On the clock, the Fourier states
`|t_j⟩ = d^(-1/2) Σ_m exp(−imωt_j)|m⟩` with
`t_j = 2πj/(dω)` form an orthonormal basis by the finite
geometric sum. Project Ψ on a clock outcome:

```text
⟨t_j|Ψ⟩ = d^(-1/2) exp[i(d−1)ωt_j]
                     exp(−iH_S t_j/ℏ)|ψ₀⟩,
|ψ₀⟩ = Σ c_n |n⟩.
```

Each outcome has probability 1/d. Conditional on j the system
obeys ordinary discrete samples of Schrödinger time evolution, with
alias period 2π/ω. Without that context its state remains diagonal
and unaffected by a trace-preserving local change of the clock.
If a joint readout must commute with the stationary constraint,
average the joint clock-and-system effect over the common continuous
period under total evolution. This produces an invariant effect
with the same expectation on the stationary sector. It still assumes
access to the joint correlations. This finite Page–Wootters-type
example is an existing relational mechanism. It adds no temporal law
and cannot carry a bit across causal separation by changing the
unread clock alone.

**Next calculation.** Compare a physically accessible joint
clock effect in a stated formation model with the classical scalar
clock readout. Identify which correlations are gauge-invariant
and whether the finite clock resolution compresses any proposed
matter difference. No new notion of time is necessary in the
examples above.
