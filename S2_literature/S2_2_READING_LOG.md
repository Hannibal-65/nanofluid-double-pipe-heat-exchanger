# S2.2 Reading log for Chapter 2

**What this is:** everything read for Chapter 2, in the four groups the college rubric names: books, research papers, websites and standards, and face-to-face. **For:** supplement S2 of the project repository (extended literature review and full reading log), behind Chapter 2 of the report. **Written by:** CH02 agent · **Date:** 14 November 2026 · **Status:** for Abdullah's approval before anything is pushed.

Section, table and figure numbers in this file are those of the Version 1 chapter (30 October 2026). The report's Chapter 2 is Version 2; `README.md` in this folder maps the old numbers to the new. Version 1 was written when the rig loadings were 0.3 and 0.6 % by volume; the rig now runs 2 % of each fluid and a hybrid of 1 % + 1 %. Values computed at φ = 0.006 are kept as written and labelled with that loading.

## Books

| Source | Type | What we used it for |
|---|---|---|
| Bergman and Lavine (2017) | book | Textbook source of internal-flow, free-convection and exchanger equations |
| Kim et al. (2019) | book | Definitions of verification and validation in CFD |
| Kirkup (2019) | book | uncertainty propagation for independent inputs, Section 2.7.3 |
| Munson et al. (2010) | book | Stokes settling law, Section 2.6.4 |

## Research papers

| Source | Type | What we used it for |
|---|---|---|
| Abdulrahman and Alharbi (2024) | review (preprint) | Tabulated Nusselt correlations and their ranges for tube flow |
| Aghayari et al. (2014) | experiment | Turbulent double-pipe measurement with alumina; Nu and h gains over water |
| Ait Messaoudene et al. (2022) | numerical (finite difference) | Buoyancy-driven secondary flow in a laminar eccentric annulus, no particles |
| Alade et al. (2019) | theory or model | Specific heat data fitted; mass-weighted and volume-weighted rules scored |
| Alam et al. (2022) | experiment | Laminar shell-and-tube measurement with zinc oxide rods in glycol |
| Alami et al. (2023) | review (with recalculation) | Recalculation of published h claims from textbook Nusselt correlations |
| Alfaryjat et al. (2019) | experiment | CPU water block with three oxides at equal mass flow |
| Alhulaifi (2025) | numerical (2-D axisymmetric, steady, single-phase, ANSYS Fluent) | Anchor study: laminar double-pipe CFD that this project extends and compares with |
| Alhulaifi (2024a) | numerical (2-D axisymmetric, SST k-omega, ANSYS Fluent) | Turbulent double-pipe CFD with titania; counter-flow against parallel flow |
| Alhulaifi (2024b) | numerical | Follow-on turbulent double-pipe titania CFD; dropped from the text until held |
| Alissa et al. (2025) | life-cycle assessment | Life-cycle savings of cold plates against air cooling; data-centre motivation |
| Alkasmoul (2015) | experiment and model (PhD thesis) | Thesis: cost of oxide nanofluids in server cooling plates; water cheapest |
| Al-Kutti et al. (2019) | experimental materials study | Date palm ash composition and mortar strength at 10 to 30 % |
| Allahyari et al. (2011) | numerical (3-D, two-phase mixture model, conjugate) | Laminar mixed convection in an inclined tube with alumina, two-phase model |
| Álvarez-Regueiro et al. (2019) | experiment | Tube-in-tube measurement with graphene at equal flow rate and equal Re |
| Amran et al. (2021) | review | Composition and properties of palm-oil fuel ash from concrete literature |
| Apmann et al. (2022) | review and experiment | Microchannel Reynolds number range; mechanism wording not used |
| Ashraf et al. (2020) | experimental thermal test plus building energy simulation | Mortar conductivity falls with date palm ash; ash itself not measured |
| Atik (2017) | experiment (MSc thesis) | Cold-plate resistance with boron nitride and alumina, equal flow and pumping power |
| Aybar et al. (2015) | review | Review of conductivity models; classical models do not explain reported gains |
| Ba et al. (2022) | numerical | Hybrid titania-silica CFD in a tube, single-phase with measured properties |
| Barber et al. (2011) | review | Boiling and critical heat flux results; outside sensible-heat duty |
| Benkhedda and Boufendi (2024) | numerical | Book chapter: source of the viscosity rule and Hamilton-Crosser exponent used |
| Binti Mohd Sufian et al. (2026) | experiment | Biosilica yield from palm-oil fuel ash by acid leach |
| Buongiorno et al. (2009) | experiment with model | International conductivity benchmark; effective-medium theory reproduces the data |
| Buschmann, Colla and Fedele (2016) | theory or model with experimental data | Laminar mixed-convection scaling in horizontal pipes; particles delay the onset |
| Buschmann et al. (2018) | review with compiled experiments from five teams | Compiled data from five teams collapse on single-phase correlations |
| Cabaleiro et al. (2013) | experiment | Titania in glycol rheology; shear-thinning at all loadings |
| Cabaleiro et al. (2017) | experiment with model | Measured k and viscosity with figures of merit for graphene |
| Celik et al. (2008) | standard | Grid convergence index procedure for CFD discretisation uncertainty |
| Chandra Paul et al. (2019) | review | Properties of rice-husk and other agricultural ashes from concrete literature |
| d'Ambrosio et al. (2021) | experiment | Resuspension of a settled bed by laminar shear, particle fraction profiles |
| Das et al. (2019) | experiment | Coal fly ash slurry specific gravity and viscosity with dispersant |
| Deymi et al. (2023) | theory or model | Specific heat correlations scored against 2 084 literature points |
| Duan et al. (2011) | experiment | Alumina viscosity before and after ageing and re-sonication |
| Dutkowski et al. (2024) | experiment | Critical Reynolds number shifts with capsule concentration in a pipe |
| Eapen et al. (2010) | theory or model | Conductivity data compared with mean-field bounds, read as classical conduction |
| Elanthikkal et al. (2023) | experiment | Elemental composition of date-palm biomass ash from Al-Ahsa |
| El-Behery et al. (2022) | numerical (3-D RANS, RSM, single-phase, ANSYS Fluent 15) | Turbulent double-pipe CFD with swirl; four oxides in the annulus |
| Erdoğan and Taşkaya (2026) | experiment with model (CFD) | Radiator measurement with oxides at equal flow and air speed |
| Everts (2017) | experiment | Measured free convection in laminar horizontal tubes; Nu above forced value 4.36 |
| Everts and Meyer (2020) | experiment | Entrance lengths in laminar horizontal tubes with mixed convection |
| Fedele et al. (2011) | experiment | stability against zeta potential, Section 2.6.3 |
| Fernández-Seara et al. (2007) | review, more than one hundred publications by its own count | Review of Wilson-plot methods and their modifications |
| Gabir et al. (2024) | experiment | U-bend double-pipe measurement with magnesium oxide; h and pressure drop |
| Gerardi et al. (2011) | experiment | Boiling critical heat flux raised by a deposited particle layer |
| Godson et al. (2010) | review | Review: defines particle size range; micron suspensions rejected for settling |
| Halelfadl et al. (2014) | experiment | laminar coaxial experiment: h gain about equals k gain, Section 2.1.5 |
| Haq et al. (2022) | experiment | Date-leaf carbon particles by milling; oil recovery, no heat transfer |
| Hassaan (2025) | experiment | Shell-and-tube measurement with nanotube-alumina hybrid against distilled water |
| Hentschke (2016) | theory or model | Specific heat of nanofluids against the mass-additive rule |
| Heydari et al. (2024) | experiment | Measured direct-to-chip rack data; data-centre cooling motivation |
| Hussain et al. (2026) | review | Density, pH and composition of wood fly and bottom ash |
| Janbezar et al. (2026) | experiment with model | Silica viscosity in aqueous liquids over 60 days; Brinkman fits |
| Jang and Choi (2007) | theory or model | Brownian-motion conductivity model; large predicted gain for small copper |
| Jóźwiak and Dzido (2026) | experiment | Conductivity and rheology of incineration fly ash in choline chloride glycol |
| Kanti et al. (2024) | experiment with model | Measured conductivity of silica, titania and graphene oxide in water |
| Kanti et al. (2020) | numerical (STAR-CCM+) | Fly ash in water CFD in a turbulent copper tube |
| Kanti et al. (2021) | numerical (STAR-CCM+) | Fly ash and copper hybrid CFD in a turbulent tube |
| Karamperidou et al. (2026) | climate analysis | Climate analysis of free-cooling limits; share of data-centre electricity |
| Khan et al. (2020) | numerical | Microchannel heat sink CFD at low Reynolds number |
| Kleinstreuer and Feng (2011) | review | Review: no single conductivity model fits the wide range of data |
| Kouloulias et al. (2016) | experiment | Natural-convection cell where Nu fell with loading; fouling layer credited |
| Kumar and Shaik (2024) | experiment | Laminar double-pipe measurement with MXene; h from Sieder-Tate correlation |
| Liu and Yu (2011) | experiment | Minichannel measurement; gain falls along the tube and in transition |
| Louis et al. (2022) | review | Review of double-pipe nanofluid studies, h gains up to 30 % |
| Lyu et al. (2020) | experiment with model | Measured k and viscosity feed figures of merit; computed h gain |
| Mahian et al. (2019a) | review | Review of modelling approaches; no model named best |
| Mahian et al. (2019b) | review | Review of 3D CFD methods; single-phase against two-phase ranking varies |
| Mačiūnas et al. (2022) | numerical with experiment | Conductivity of refractory concrete with fly ash cenospheres, finite elements |
| Manimaran et al. (2025) | review | Review of hybrid nanofluid stability and conductivity gains |
| Manninen et al. (1996) | theory or model | Mixture model derivation and particle relaxation time validity condition |
| Meyer et al. (2019) | experiment | Measured Nu above 4.36 in inclined tube; laminar and transitional flow |
| Meyer et al. (2013) | experiment | Nanotube fluid compared with water at same Re and same velocity |
| Mikkola et al. (2018) | experiment | Vertical tube-in-tube Nu against Gnielinski; h at equal pumping power |
| Mirahmad et al. (2025) | review | Review of conductivity and specific heat together, including molten salts |
| Mueller et al. (2010) | experiment with model fits and numerics | Suspension viscosity fits across particle shapes and maximum packing |
| Myers et al. (2017) | theory or model | Buongiorno model parameter values compared with those used in the literature |
| Nam et al. (2023) | numerical (two-phase Eulerian, k-epsilon, ANSYS Fluent) | Helical double-pipe CFD with a two-phase model and alumina |
| Nasir and Al-Kutti (2019) | experimental materials study | Date palm ash composition from a cement replacement study |
| Nasser (2014) | experiment | Quantity of date-palm trimming residue in the Kingdom |
| Nasser et al. (2016) | experiment | Ash content of seven parts of the date palm |
| Nayebpashaee (2026) | experiment with model | Viscosity of a four-oxide hybrid with surfactants; shear thickening |
| O'Hanley et al. (2012) | experiment with model comparison | Measured specific heat; thermal-equilibrium rule against volume-weighted rule |
| Okonkwo et al. (2021) | narrative review of papers published in 2019 | review-level list of device gains, with obstacles, Section 2.4.5 |
| Ong et al. (2020) | review | Extraction routes and purity of nanosilica from agro-waste |
| Onokoko and Galanis (2012) | numerical | Settling of ice particles in a laminar horizontal pipe; wall friction |
| Onyiriuka et al. (2019) | numerical (2-D axisymmetric, mixture model, realizable k-epsilon) | Counter-flow double-pipe CFD with mango bark particles in turbulent flow |
| Parrales et al. (2019) | experiment with model (neural networks, modified Wilson plot) | Modified Wilson plot with neural networks in a helical evaporator |
| Pastoriza-Gallego et al. (2011a) | experiment with model | Alumina in glycol conductivity and viscosity against loading and size |
| Pastoriza-Gallego et al. (2011b) | experiment | Hematite in glycol rheology; shear-thinning, thixotropic, viscoelastic |
| Penkavova et al. (2011) | experiment | Titania viscosity and wall slip; Newtonian at low loading |
| Prabhat et al. (2012) | critical re-analysis of 12 published data sets, no new experiment | re-analysis of 12 data sets: entrance-region excess, Section 2.3.3 |
| Rajesh Kumar et al. (2025) | experiment | Laminar double-pipe measurement with copper-MXene hybrid in four base fluids |
| Rashid et al. (2026) | review | Review of double-pipe nanofluid work; names open challenges |
| Rashidi et al. (2021) | review | Review of hybrid nanofluid properties; specific heat reductions reported |
| Rouhani et al. (2026) | experiment | Composition and pH of Miscanthus biomass ash |
| Rudyak (2013) | review | Review of nanofluid viscosity; size dependence of linear coefficients |
| Ruiz et al. (2026) | experiment | Mesoporous silica from incineration fly ash; adsorption uptake |
| Saeed et al. (2022) | experiment | Date-kernel ash composition: calcium and potassium rich, low silica |
| Saeedian et al. (2013) | theory or model | Titania particle heat capacity rises sharply below about 15 nm |
| Sakanova et al. (2015) | numerical, single-phase 3D conjugate CFD | changing the wall against changing the fluid, computed, Section 2.4.5 |
| Sergis and Hardalupas (2011) | review (statistical) | Statistical count of reported gains and deteriorations by mode |
| Shahi et al. (2023) | experiment | Measured cold-plate resistance of PG25 against treated water |
| Shishkin et al. (2023) | experiment | Density, size and conductivity of fly ash cenosphere powders |
| Skouras et al. (2024) | numerical | Aggregate structure and effective conductivity of two-particle suspensions |
| Souza et al. (2022) | review | Review of conductivity measurement techniques and their disagreement |
| Sundar et al. (2017) | review | Review of hybrid nanofluids; specific heat agrees with mass-weighted rule |
| Tavousi (2024) | numerical (finite volume, ANSYS Fluent) | Laminar double-tube CFD with rib turbulators and nine particle types |
| Taylor et al. (2011) | experiment with model | Solar absorption at volume fractions below 1e-5; outside sensible duty |
| Teng et al. (2011) | experiment | Air-cooled finned-tube exchanger with alumina; laminar heat exchange gain |
| Tenza and Aphane (2026) | review | Recovery routes for aluminium and silicon from coal fly ash |
| Tielke et al. (2021) | review (statistical regression) | Regression of 1 656 conductivity points compared with Maxwell |
| Timofeeva et al. (2011) | review | Ranking of nanofluid parameters; viscosity to conductivity ratio criterion of 4 |
| Vallejo et al. (2022) | review | Review of hybrid against both parent fluids in tube flow |
| Várady et al. (2022) | experiment | Silica with and without titania coating: conductivity and viscosity |
| Venerus et al. (2010) | experiment | Viscosity benchmark across about ten laboratories |
| Wang and Mujumdar (2008a) | review | Review printing Maxwell, Hamilton-Crosser and Brinkman equations |
| Wang and Mujumdar (2008b) | review | Review of convective studies; h below water at constant velocity |
| Wang et al. (2024) | experiment | Sesame-stalk biochar in glycol: conductivity, viscosity, settling |
| Wang et al. (2025) | experiment | Sand transport and critical velocities in inclined pipes; settling reference |
| Warrier and Teja (2011) | experiment with model | Silver in glycol conductivity with a size-dependent model |
| Wohld et al. (2022) | review | Three hybrid conductivity models scored against independent data |
| Wu et al. (2026) | experiment | Titania-silica hybrid with xanthan gum in laminar heat sink channels |
| Yadav and Fulekar (2020) | review | Coal fly ash hazards and recovery of iron, aluminium and silicon |
| Yasmin et al. (2023) | review | Review of factors affecting conductivity; size effect disputed |
| Zainon and Azmi (2021) | review | Review of nanofluid properties; density and specific heat mixing rules |
| Zhang et al. (2016) | experiment | Rice-husk silica dispersion: zeta potential and seven-day settling |
| Zhu et al. (2018) | experiment with model | Copper oxide wires and spheres in dimethicone: conductivity and viscosity |

## Websites and standards

| Source | Type | What we used it for |
|---|---|---|
| JCGM (2008) | standard | Uncertainty propagation and expanded uncertainty rules |
| Taylor and Kuyatt (1994) | standard | NIST convention for combined and expanded uncertainty, k = 2 |
| OpenAlex (api.openalex.org) | bibliographic index | searches for laminar double-pipe experiments, ash and biomass suspensions, both-parent hybrid tests and equal-pumping-power comparisons since 2022; the works citing Alhulaifi (2025), 30 October 2026 |
| Europe PMC (europepmc.org) | full-text index | the open full texts of five papers, read as renderings, cited by section and table |
| NSF Public Access Repository (par.nsf.gov); White Rose eTheses; Boğaziçi University digital archive | repositories | accepted copies of Shahi et al. (2023) and Heydari et al. (2024); the theses of Alkasmoul (2015) and Atik (2017) |

## Face-to-face

These rows are the team's to fill: a date, who, and one line on what was discussed. None has been written for you.

| Date | Who | What was discussed |
|---|---|---|
| TBD (date, from the team) | Dr. Abdulaziz S. Alhulaifi, supervisor | TBD (from the team) |
| TBD (date, from the team) | workshop engineers | TBD (from the team) |

## Open questions

1. The face-to-face rows above.
2. Searched and not opened: of the nine works OpenAlex listed on 30 October 2026 as citing Alhulaifi (2025), one experimental and CFD conference paper (Jagadeesh et al., 2026, IEEE ICESST) is not open and has not been read. It is not cited. It could change the sentence "to the best of our knowledge" in Section 2.8.3.
3. Searched and not held: Sözen et al. (2016), two papers on fly-ash fluids in concentric tubes, are known from their titles and are not cited.
