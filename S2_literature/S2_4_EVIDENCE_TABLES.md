# S2.4 Evidence tables for Chapter 2

**What this is:** the two long evidence tables of the Version 1 chapter, in full: the double-pipe and nearest laminar studies (Version 1 Table 2.2, Version 2 Table 2.2 in short form) and the benefits of nanofluids graded by evidence (Version 1 Table 2.6, Version 2 Table 2.6 in short form). **For:** supplement S2 of the project repository (extended literature review and full reading log), behind Chapter 2 of the report. **Written by:** CH02 agent · **Date:** 14 November 2026 · **Status:** for Abdullah's approval before anything is pushed.

Section, table and figure numbers in this file are those of the Version 1 chapter (30 October 2026). The report's Chapter 2 is Version 2; `README.md` in this folder maps the old numbers to the new. Version 1 was written when the rig loadings were 0.3 and 0.6 % by volume; the rig now runs 2 % of each fluid and a hybrid of 1 % + 1 %. Values computed at φ = 0.006 are kept as written and labelled with that loading.

## Double-pipe and nearest laminar studies

**Table 2.2:** The double-pipe and nearest laminar studies, read against the four questions of this chapter, with each gain graded by its evidence.

| Study | Particle, loading, size | Regime and geometry | Held fixed | Properties |
|---|---|---|---|---|
| Alhulaifi (2025) | Cu, CuO, Al₂O₃, SiO₂, fly ash; 5 %; 40 nm | laminar, Re 400–2 000; counter-flow double pipe, 14 mm × 1.8 m; CFD | same Re | modelled |
| Alhulaifi (2024a) | TiO₂ 0.2–0.6 %, 21 nm | turbulent, Re 4 000–18 000; 8.13 mm × 1.5 m; CFD | same Re; counter against parallel flow | modelled (effective-property rules, Eqs. 5–8) |
| Mikkola et al. (2018) | SiO₂, Al₂O₃, polystyrene, micelles; 0.1–1.8 %; 8–58 nm | Re 1 000–11 000; vertical double pipe, 6 mm × 1.47 m | same Re; same Re and Pr; equal pumping power | measured k, μ, ρ; c_p by mass |
| Halelfadl et al. (2014) | MWCNT, 0.026 vol% | laminar, Re 500–2 500; co-current coaxial, 18.7 mm × 0.66 m | same Re | measured k, μ; ρ and c_p by mixture |
| Álvarez-Regueiro et al. (2019) | graphene platelets in glycol–water, 0.25–1.0 wt% | Re 3 300–16 500; horizontal tube-in-tube | same volumetric flow; same Re also plotted | measured, GUM k = 2 |
| Allahyari et al. (2011) | Al₂O₃ 0–4 %, 28 nm | laminar mixed, Re 300, Richardson number up to 5; inclined copper tube, half-heated; two-phase model | same Re and Richardson number | modelled (mixture model) |
| Aghayari et al. (2014) | γ-Al₂O₃ 0.1–0.3 %, 20 nm | turbulent, Re ≈ 26 500; counter-flow double pipe, 6 mm | same Re | modelled (Maxwell k) |
| Kumar and Shaik (2024) | MXene 0.01–0.05 % | laminar double pipe, nanofluid in annulus | same Re | tabulated; c_p −15.3 % |
| Onyiriuka et al. (2019) | mango bark 0.2–6 %, 100 nm | turbulent double pipe; mixture model | same Re | modelled; k rule has no k_p |

| Study | Reported gain and grade | How we use it |
|---|---|---|
| Alhulaifi (2025) | Nu +2.52 % (Cu) to +17.16 % (fly ash) at Re 2 000; computed from properties | the model we carry to our own fluids (Section 2.1.6) |
| Alhulaifi (2024a) | Nu +6.1 % over parallel flow at 0.2 %, Re 16 200; no significant effect on heat rate; computed from properties | a configuration effect, separate from the particle |
| Mikkola et al. (2018) | Nu above water at same Re; within 5 % of water with Re and Pr; at or below water at equal pumping power; measured in a related rig | comparator on all three bases (Sections 2.3.3 and 2.4) |
| Halelfadl et al. (2014) | h about +10 to +16 %, k +9.6 to +15.4 %; no pressure drop result; measured in a related rig | comparator on the thermal side only |
| Álvarez-Regueiro et al. (2019) | h at most +7.1 % at 0.25 wt%; below base fluid at 1.0 wt%; measured in a related rig | comparator: measured properties and an uncertainty budget |
| Allahyari et al. (2011) | 0 to 2 %: h about +5 %, pressure drop about +31 %; computed from properties | size of the particle effect under buoyancy |
| Aghayari et al. (2014) | Nu +19 % and +25 % at 0.3 %; measured in a related rig | check 1: no uncertainty budget; not a comparator |
| Kumar and Shaik (2024) | h +75.1 %; computed from properties | check 2: Nu and h computed from Sieder–Tate and the table |
| Onyiriuka et al. (2019) | Nu +58 % (text) or +68 % (abstract) at Re 5 000; h 1.3 to almost 2 times; computed from properties | check 3: gain not separable from the rule |


## Benefits graded by their evidence, and the four conditions

**Table 2.6:** Benefits of nanofluids graded by their evidence, with the basis of each. MA: measured in the application. MR: measured in a related rig. C: computed from properties or by simulation. R: claimed in a review.

| Study | Device | Fluid, loading | Basis | Result | Grade |
|---|---|---|---|---|---|
| Atik (2017, §3) | two cold plates, 0.3–2 L/min | hBN in water, 2 %; k +16.2 %, μ +10 % | equal flow | case-to-ambient resistance −7.8 % (finned), −11.2 % (flat); up to −10 % and −15.4 % at 0.3 L/min | MA |
| Atik (2017, §3) | commercial closed loop | hBN in water, 2 % | constant pumping power | resistance −4.3 % | MA |
| Atik (2017, §3) | same rigs | Al₂O₃ in water, 0.5 %; k +3.5 %, μ +18.3 % | equal flow; constant pumping power | no improvement; worse at constant pumping power | MA |
| Alfaryjat et al. (2019) | CPU water block | CeO₂, Al₂O₃, ZrO₂ in 20:80 glycol–water, up to 2 % | equal mass flow | h +29, +22, +17 %; the gain is about three times the conductivity gain; the paper offers Brownian motion and a rise in Pr without quantifying them | MA |
| Alkasmoul (2015, Ch. 4) | circular tube, turbulent | Al₂O₃, TiO₂, CuO in water | constant flow; same Re | water highest in h at constant flow; nanofluid higher in Nu at same Re, at more pumping cost | MR |
| Alkasmoul (2015, Ch. 6) | modelled server with a cooled plate | same | total cost over 3 years | water the most cost-effective fluid in both plate designs | C |
| Wu et al. (2026, §3.3.1) | microchannel heat sink, Re 350–550 | TiO₂–SiO₂ 1:1, 0.20 %, with xanthan gum | equal Re, against water | h +40 %; polymer and particle effects not separated (Section 2.5.3) | MR |
| Liu and Yu (2011) | 1.09 mm tube, laminar | Al₂O₃, 40 nm, up to 5 % | equal Re | +19 % at the entrance, under +9 % at the exit | MR |
| Khan et al. (2020) | multi-channel heat sink | Al₂O₃, ZrO₂, 1 and 3 % | equal Re | no improvement at Re about 100; ZrO₂ 3 %, Nu +20 % at Re 600 | C |
| Lyu et al. (2020) | no device: a conventional equation | MWCNT, up to 0.5 % | assumed geometry | h under +30 %, equal to the gain in k by construction | C |
| Sakanova et al. (2015) | wavy and straight microchannels, Re 99–232 | diamond, CuO, SiO₂ in water, 1–5 % | same inlet velocity, as we read it | with a nanofluid, wavy and straight walls give very similar resistance; rests on a modelled k near 1.9 times water's at 1 % | C |
| Okonkwo et al. (2021, pp. 2842–2849, 2859) | double pipes, electronics | many | mostly unstated | double-pipe h gains listed up to 60 %; "contrasting" reports on pumping power | R |
| Taylor et al. (2011) | direct-absorption solar collector | graphite, metals, φ below 10⁻⁵ | spectral extinction, measured on the fluid | over 95 % of sunlight can be absorbed in 10 cm or more | MR |
| Gerardi et al. (2011) | pool boiling | silica 0.1 %, diamond 0.01 % | against water | critical heat flux +81 %, +100 %; nucleate coefficient down by up to 50 % | MR |

Four conditions come out of this evidence.

First, under a pumping constraint, the conductivity gain must outrun the viscosity penalty, and the rule depends on the constraint (Section 2.4.3). Boron nitride at 2 % gained in a cold plate at constant pumping power, and alumina at 0.5 % lost. Atik (2017, §4) states the condition more strictly than our rule does: the conductivity gain should exceed the viscosity gain. On our rule at m = 5.07, taken on k_r alone, the same alumina sits just inside the line, 1.183 against 1.035^5.07 = 1.191, and it lost in the commercial loop. That is one piece of evidence that our exponent does not transfer directly to a cold plate driven by a real pump. Relating our rule to a cold plate or a microchannel is an extension that we have not computed. The hBN result also comes from one MSc thesis, and its conductivity gain is well above the +6.1 % ceiling for dispersed spheres at 2 %, which a platelet may be able to pass.

Second, the gain is largest where the fluid film is the largest resistance, and it shrinks when the film is one of several. Atik (2017, §4) found 15.4 % on a flat plate against 10 % on a finned one at the lowest flow. In our exchanger the duty moves about a quarter as much as h (Section 8.7). A user whose film is a minor resistance gains little at any loading.

Third, the large effects appear where the particle gives the fluid a property it lacks or changes the wall: spectral absorption at volume fractions below 10⁻⁵ (Taylor et al., 2011), where viscosity and density changes are negligible by calculation, and critical heat flux raised by a deposited layer (Gerardi et al., 2011; Barber et al., 2011). Sergis and Hardalupas (2011) found critical heat flux the most strongly improved mode in their survey, most often by 100 to 200 %, though on only 23 observations and with low confidence. These lie outside a sensible-heat duty. For a sensible-heat duty, Timofeeva et al. (2011) draw design rules from how each parameter moves k and μ: they favour larger, more conductive, rounder particles with controlled surface charge, at some cost in stability. Liu and Yu (2011) recommend nanofluids in laminar or fully developed turbulent flow at sufficiently high Re, and advise against the transition region.

Fourth, there is the cost. Alkasmoul (2015, Table 6.2) lists 2015 catalogue prices of £67.50/kg for 35 wt% TiO₂ in water, which is 11.0 % by volume, against £0.35/kg for water in the same model. On that thesis's linear assumption, a 0.6 % fluid costs 0.35 + (67.50 − 0.35) × 0.6/11.0 = £4.01/kg, which is 11.5 times water. In the one economic study we read for a server, by simulation, water was the most cost-effective fluid in both plate designs. The author leaves erosion and corrosion out and calls nanofluids probably not economical there, while noting from the literature that they may pay where pumping costs are low or high-density cooling is required (§1.2.3). A low-cost particle acts on this condition: if the particle is nearly free, the cost term falls, but the viscosity and settling terms do not.

A nanofluid is worth considering if the flow is set by the process and the pump has margin, the fluid film is the largest resistance, the measured μ_r stays under the rule for that constraint, and the loop can carry solids. It is not worth it when pumping power is capped and the film is a minor resistance, or with a particle whose conductivity gain is below its viscosity penalty, or where the coolant's chemistry rules it out. Before any of this, a change of base fluid is the larger lever: going from treated water to PG25 changes the conductivity by −21 % (Section 2.1.1), and a change of flow rate can do more than a particle (Alami et al., 2023). Sakanova et al. (2015), by simulation, found that a wavy wall that lowers thermal resistance with water brings little once a nanofluid is in the channel, while the pressure drop keeps rising; that result rests on a modelled conductivity, and on our reading wall and fluid are alternatives to be costed together.

The bench loop of Shahi et al. (2023) carries a 50 µm screen, its coolants carry corrosion and biological inhibitors, additives change thermal performance even within one base coolant, and the authors report no standard reliability test. Atik (2017) saw no property change after the runs, in rigs cleaned after each fluid. Okonkwo et al. (2021, pp. 2845, 2854–2859) list erosion and corrosion, no standard method for stability, and production cost as open. A 5–8 µm ash passes a 50 µm screen, so the concern is settling, and a channel gap of about 0.5 mm leaves little room for a deposit (Section 2.6.4). Tielke et al. (2021, §5) suggest that the potential of nanofluids in engineering practice is limited, and on the evidence of Table 2.6 we would add where: the potential is limited at low loading on a fixed pump, and larger where a measured fluid clears the rule for its constraint.
