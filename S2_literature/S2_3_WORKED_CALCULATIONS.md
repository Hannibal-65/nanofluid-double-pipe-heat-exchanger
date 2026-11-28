# S2.3 Worked calculations behind Chapter 2

**What this is:** the full substitutions behind the one-line results of Chapter 2, Version 2. **For:** supplement S2 of the project repository (extended literature review and full reading log), behind Chapter 2 of the report. **Written by:** CH02 agent · **Date:** 14 November 2026 · **Status:** for Abdullah's approval before anything is pushed.

Calculations 1 to 3 do not depend on the particle loading and are copied from Version 1. Calculations 4 to 7 depend on it and are recomputed here for the run-week loadings, 2 % of each fluid and 1 % + 1 % for the hybrid, with the team's measured ash density of 1 886 kg/m³. Water is taken at 22 °C: ρ = 999.6 kg/m³, μ = 9.548 × 10⁻⁴ Pa·s.

## 1. Flow regime in one cold plate (Section 2.1.1)

A cold-plate channel may also have the same kind of flow as our tube. Sources rarely state the regime, so we estimated it for one plate with published dimensions: the finned plate of Atik (2017, §2), with a finned area of 36 × 23.5 mm, which we take as 36 mm long and 23.5 mm wide, and fins 1 mm deep at a spacing of 0.48 mm and 0.5 mm thick, which gives about 23 channels. The hydraulic diameter is D_h = 2 × 0.48 × 1/(0.48 + 1) = 0.649 mm. If 1 L/min divides evenly among the channels, ignoring the jet plate above them, the velocity is (1/60 000)/(23 × 0.48 × 10⁻³ × 1 × 10⁻³) = 1.51 m/s and the Reynolds number of water at 25 °C is about 1 100. Equation (2.4) in Section 2.1.3 then gives a thermal entrance length of 0.05 × 1 098 × 6.2 × 0.649 mm = 221 mm, six times the length of the plate. At 0.3 L/min the Reynolds number is 329 and the entrance length 66 mm; at 2 L/min they are 2 196 and 442 mm. The channel studies we read sit in the same range: Re 350–550 in the heat sink measured by Wu et al. (2026), Re 100–550 in the channels measured by Apmann et al. (2022, §8), Re 100–900 computed by Khan et al. (2020), and Re 50–700 modelled by Alkasmoul (2015, Chs. 5 and 6). On this estimate, a cold-plate channel is laminar and thermally developing along its whole length, as our tube is, and a single plate runs at 0.5–2 L/min (Shahi et al., 2023) against our 0.2–1.3 L/min. The cold plate still differs from our tube in five ways. Its channel is 0.65 mm against our 14 mm; it has a jet plate, fins and a chip-level heat flux; and buoyancy is absent, because with the same ΔT the Grashof number of Section 2.1.4 scales with the cube of the diameter, 1.0 × 10⁵ × (0.649/14)³ = 10, so Gr/Re² is 10/1 098² = 8 × 10⁻⁶ against our 0.025–0.63.

## 2. Thermal entrance length of our tube (Section 2.1.3)

For water at 295 K, Pr = 6.62 (Bergman and Lavine, 2017, Table A.6). With D = 0.014 m, L_t = 0.05 × 400 × 6.62 × 0.014 = 1.85 m at Re = 400 and 0.05 × 2 000 × 6.62 × 0.014 = 9.27 m at Re = 2 000, so the shortest value already equals our 1.8 m tube. For velocity and temperature profiles developing together in forced convection, Everts and Meyer (2020, Eq. 22) measured C = 0.12, which gives 4.4 m and 22 m. For forced convection, which is what our model solves, the whole tube is therefore an entrance region at every flow.

## 3. Grashof number and the mixed-convection entrance length (Section 2.1.4)

For water at 300 K, Bergman and Lavine (2017, Table A.6) give β = 276.1 × 10⁻⁶ K⁻¹ and ν = μ v_f = 855 × 10⁻⁶ × 1.003 × 10⁻³ = 8.58 × 10⁻⁷ m²/s. With an illustrative ΔT = 10 K, Gr = 9.81 × 276.1 × 10⁻⁶ × 10 × 0.014³/(8.58 × 10⁻⁷)² ≈ 1.0 × 10⁵, so Gr/Re² ≈ 0.63 at Re = 400 and 0.025 at Re = 2 000. Everts and Meyer's mixed-convection correlation (2020, Eq. 25) is L_t = 0.12 Re Pr D [1 − Gr^0.1/(Pr^0.5 Re^0.07)]. It gives 0.12 × 400 × 6.62 × 0.014 × [1 − 3.162/(2.573 × 1.521)] = 0.85 m at Re = 400 and, by the same steps, 6.2 m at Re = 2 000. In the buoyant rig at the lowest flow, then, the temperature profile may develop inside the tube. This result is only indicative, because the correlation is for uniform heat flux and Re = 400 lies just below its range.

## 4. Stokes numbers of an ash particle and of TiO₂ in our tube (Section 2.3.5)

Equation (2.17) gives the relaxation time t_p = ρ_p d_p²/(18μ). For a 10 µm ash particle at the measured 1 886 kg/m³, t_p = 1 886 × (10⁻⁵)² / (18 × 9.548 × 10⁻⁴) = 1.10e-05 s. At the Re-1200 flow the mean velocity is V = 1 200 × 9.548 × 10⁻⁴ / (999.6 × 0.014) = 0.082 m/s and the flow time scale is D/V = 0.014/0.082 = 0.171 s, so the Stokes number is 1.10e-05/0.171 = 6.4e-05. For TiO₂ of 40 nm at 4 250 kg/m³, t_p = 4 250 × (40 × 10⁻⁹)² / (18 × 9.548 × 10⁻⁴) = 3.96e-10 s and the Stokes number is 2.3e-09. Both particles follow the flow in the drag sense; settling (calculation 6) is the one effect outside a single-phase model.

## 5. Equation (2.18) applied to our property sets at 2 % (Section 2.4.3)

With μ_r ≈ 1 + C_μφ and k_r ≈ 1 + C_kφ at φ = 0.02: for set A, (1.02)^11.3 = 1.2508, so C_μ = 12.54, and (1.02)^1.37 = 1.0275, so C_k = 1.375; the ratio C_μ/C_k is 9.12, above 4, and the screen fails. For set B's titania, Brinkman gives (0.98)^−2.5 = 1.0518, so C_μ = 2.59, and Maxwell with k_p = 8.4 and k_bf = 0.6011 W/m·K gives β = (8.4 − 0.6011)/(8.4 + 1.2022) = 0.8122 and k_r = (1 + 2β × 0.02)/(1 − β × 0.02) = 1.0495, so C_k = 2.477 and the ratio is 1.05: the screen passes. For the palm ash in set B, taken as brick-shaped, μ_r = 1 + 1.9 × 0.02 + 471.4 × 0.02² = 1.2266 and C_μ = 11.33; Hamilton–Crosser with n = 3.7 gives C_k = 0.564 for k_p = 1.0 W/m·K (ratio 20.1) and C_k = 1.440 for k_p = 2.0 W/m·K (ratio 7.9). For any k_p below water's 0.60 W/m·K, C_k is negative and the screen fails whatever the viscosity. Our tube is fixed and the flow is developing, so Equation (2.18) only screens these fluids; Equation (2.27) and Section 8.8 give the answer for this exchanger.

## 6. Settling of a 5–8 µm ash particle in our tube (Section 2.6.4)

Equation (2.24) with Δρ = 1 886 − 999.6 = 886.4 kg/m³: a 5 µm particle settles at 886.4 × 9.81 × (5 × 10⁻⁶)² / (18 × 9.548 × 10⁻⁴) = 1.265e-05 m/s, or 45.5 mm/h, and an 8 µm particle at 3.238e-05 m/s, or 116.6 mm/h. The particle Reynolds number is ρ u_s d/μ = 6.6e-05 and 2.7e-04, far below one, so Stokes' law holds. At Re = 400 the mean velocity is 400 × 9.548 × 10⁻⁴ / (999.6 × 0.014) = 0.0273 m/s, so a particle spends 1.8/0.0273 = 66.0 s in the tube and falls 0.83 mm (5 µm) to 2.14 mm (8 µm), 6.0 to 15.3 % of the 14 mm bore. At Re = 2 000 the transit is 13.2 s and the fall 0.17 to 0.43 mm, 1.2 to 3.1 % of the bore. For porous grains these are upper bounds, and they treat the fluid as still across the tube.

Shear opposes settling only weakly. d'Ambrosio et al. (2021, Eq. 1.1 and Fig. 4(b)) measured how a settled layer expands under shear as a function of A = 9ηγ̇/(2Δρ·g·h₀), with η the fluid viscosity, γ̇ the shear rate and h₀ the layer height; the relative expansion rose from about 0.14 to about 0.6 over 10⁻³ < A < 1. Our wall shear rate 8V/D is 15.6 s⁻¹ at Re = 400 and 78 s⁻¹ at Re = 2 000. Version 1 took an illustrative deposit of h₀ = 0.1 mm with Δρ = 1 250 kg/m³ and found A ≈ 0.05 and 0.27, a layer thickened by about 25–40 % of its height and not lifted across the bore. With the measured Δρ = 886 kg/m³, A = 9 × 9.548 × 10⁻⁴ × 15.6 / (2 × 886 × 9.81 × 10⁻⁴) = 0.077 at Re = 400 and 0.39 at Re = 2 000, inside the same measured range; we have not re-read their figure for these two values. Their sediment was dense, with particles of 268 µm, so the transfer to a thin ash deposit is qualitative.

## 7. Where a hybrid has to lie (Section 2.5.2)

To first order in φ, Equation (2.12) is k_nf/k_bf ≈ 1 + 3βφ with β = (k_p − k_bf)/(k_p + 2k_bf). A two-stage rule, with the second particle added to the nanofluid formed by the first, gives (1 + 3β₁φ₁)(1 + 3β₂φ₂) ≈ 1 + 3(β₁φ₁ + β₂φ₂). Equation (2.22), with each parent evaluated at the total loading φ, gives (φ₁/φ)(1 + 3β₁φ) + (φ₂/φ)(1 + 3β₂φ) = 1 + 3(β₁φ₁ + β₂φ₂). Both are the loading-weighted mean of the parents and differ only at order φ². An effective-particle rule, which replaces the mean of β with β of the mean conductivity, lies above the mean but still between the parents. Einstein or Brinkman viscosity behaves the same way at first order.

At the run-week hybrid, 1 % TiO₂ (k_p = 8.4 W/m·K) and 1 % ash, with Maxwell's model throughout and k_bf = 0.6011 W/m·K:

| Ash k_p, W/m·K | Blend, Equation (2.22) | Effective particle | Two-stage |
|---|---|---|---|
| 1.0 | +3.02 % | +4.23 % | +2.99 % |
| 2.0 | +3.80 % | +4.37 % | +3.79 % |

The parents at 2 % are +4.95 % (TiO₂) and +1.09 % or +2.64 % (ash at 1.0 or 2.0 W/m·K), so every rule puts the hybrid between them.

## 8. The fly-ash gains of Kanti et al. traced through their printed properties (Section 2.6.1)

Our Semester 1 report called ash in convection an open question. A stricter check finds fly-ash fluids simulated in tubes (STAR-CCM+, single-phase, turbulent): Kanti et al. (2020) report about +60 % in h and +36 % in Nu for fly ash at 1.5 %, and Kanti et al. (2021) +66.0 % and +36.67 % for an 80:20 fly ash–Cu hybrid at 1 %. These gains are computed, and the Maxwell ceiling for dispersed spheres at those loadings is +4.6 % and +3.0 %, so we traced them through the papers' inputs. Since Nu = hD/k, the ratio of each pair is the conductivity ratio, 1.60/1.36 = 1.18 and 1.66/1.3667 = 1.215, and the second matches the measured 0.752 W/m·K (KD2 Pro) over water at 0.619 W/m·K. The basis is not named, but the quoted pairs appear in the figures only at equal flow rate, where the fluid's Re lies below water's (6 900 against 8 300 at 5 L/min in the second paper). On that basis the printed properties in the Dittus–Boelter correlation, which the papers' water results follow, give for the hybrid h_r = k_r^0.6 ρ_r^0.8 μ_r^−0.4 c_r^0.4 = 1.215^0.6 × 1.023^0.8 × 1.242^−0.4 × 0.971^0.4 = 1.037, or +3.7 %. We could not trace the rest of the gain from what the papers print, so we use their measured properties and not the computed gains (S2.1, Section A2.6.1).

## Open questions

1. The d'Ambrosio expansion at the measured density (calculation 6) has not been read off their Fig. 4(b); the two values of A are inside the measured range.
