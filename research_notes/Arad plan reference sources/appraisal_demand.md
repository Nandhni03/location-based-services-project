# Appraisal and demand-response reference sources (Arad 15-minute city)

Purpose: give us citable numbers for estimating how many car trips would switch to public transport if Arad doubled tram/bus frequency on its main lines and gave trams signal priority, and the appraisal framework (SUMP, MCA, value of time, health) to present the result. Researched 2026-12-16. "Verified" = I opened the source document or its official record page. Page and table numbers refer to the document version linked.

## 1. Public transport demand elasticities (service/frequency, fares, short vs long run)

### Takeaway
The UK evidence base (Balcombe et al. 2004 / Paulley et al. 2006) gives a bus service (vehicle-km) elasticity of about **+0.4 short run and +0.7 long run** and a bus fare elasticity of about **-0.4 short run, -0.56 medium run, -1.0 long run**. Litman (VTPI, June 2025 edition) recommends **+0.5 to +0.7 short run and +0.7 to +1.1 long run** for service. A doubling of frequency is a +100% change, so apply the elasticity in constant-elasticity form: ridership factor = 2^e. That gives about **+30% (e = 0.38) to +58% (e = 0.66)** more riders on the improved lines.

### Cited Findings
- **Paulley, N., Balcombe, R., Mackett, R., Titheridge, H., Preston, J., Wardman, M., Shires, J., White, P. (2006). "The demand for public transport: The effects of fares, quality of service, income and car ownership." *Transport Policy* 13(4), 295–306. doi:10.1016/j.tranpol.2005.12.004** (verified; author post-print read in full). It summarises the TRL593 guide. Its context is urban surface transport in Great Britain, with international sources added. — [White Rose eprint 2034 (PDF)](https://eprints.whiterose.ac.uk/id/eprint/2034/1/ITS23_The_demand_for_public_transport_UPLOADABLE.pdf); [DOI](https://doi.org/10.1016/j.tranpol.2005.12.004)
  - Bus fare elasticity: about -0.4 short run, -0.56 medium run, -1.0 long run. Metro: -0.3 short run, -0.6 long run. Short run = 1–2 years; long run = about 12–15 years (Section 2). Table 1 means: Bus UK short run -0.42 (range -0.07 to -0.86, n = 33); Bus UK long run -1.01 (n = 3); Bus UK peak -0.26, off-peak -0.48. — [Paulley et al. 2006](https://eprints.whiterose.ac.uk/id/eprint/2034/1/ITS23_The_demand_for_public_transport_UPLOADABLE.pdf)
  - **Service elasticity (Table 4, Section 3.3): bus demand with respect to vehicle-km is 0.38 short run (n = 27) and 0.66 long run (n = 23). Rail is 0.75 short run (n = 3 only).** Service elasticities are higher in evenings and on Sundays, when service is sparse. — [Paulley et al. 2006](https://eprints.whiterose.ac.uk/id/eprint/2034/1/ITS23_The_demand_for_public_transport_UPLOADABLE.pdf)
  - Waiting time: the bus demand elasticity with respect to waiting time averages **-0.64**. Wait time is valued at about 1.6× in-vehicle time for bus and 1.2× for rail. Walk access/egress is weighted 1.4–2.0× in-vehicle time. — same, Section 3.3
  - In-vehicle time (IVT) elasticity: **-0.4 to -0.6 for bus** (3 studies); **-0.4 to -0.9 for urban/regional rail** (5 studies). Service reliability: the perceived penalty is roughly the standard deviation × the value of wait/IVT. — same, Sections 3.4 and 3.8
  - Interchange penalty: on average 21 min of IVT on bus trips and 37 min on rail trips, smaller with high-frequency urban services. — same, Section 3.7
- **Balcombe, R. (ed.), Mackett, R., Paulley, N., Preston, J., Shires, J., Titheridge, H., Wardman, M., White, P. (2004). *The demand for public transport: a practical guide*. TRL Report TRL593. Crowthorne: TRL.** This is the parent report of the figures above, cited as such in Paulley 2006 and in Litman 2025. I did not open the TRL page or PDF in this session, so treat page numbers as unverified and cite the Paulley 2006 tables for the numbers. — referenced in [Paulley et al. 2006](https://eprints.whiterose.ac.uk/id/eprint/2034/1/ITS23_The_demand_for_public_transport_UPLOADABLE.pdf)
- **Litman, T. (2025). "Transit Price Elasticities and Cross-Elasticities." Victoria Transport Policy Institute, edition of 17 June 2025** (verified; full PDF read). It is an updated version of the paper in *Journal of Public Transportation* 7(2), 2004. — [vtpi.org/tranelas.pdf](https://www.vtpi.org/tranelas.pdf)
  - Table 15 (p. 20), recommended values. Ridership with respect to transit **service**: 0.50–0.7 short term, 0.7–1.1 long term. Ridership with respect to **fares**, overall: -0.2 to -0.5 short, -0.6 to -0.9 long; peak: -0.15 to -0.3 short, -0.4 to -0.6 long. Ridership with respect to auto operating costs: 0.05–0.15 short, 0.2–0.4 long. **Automobile travel with respect to transit costs: 0.03–0.1 short, 0.15–0.3 long.** — [Litman 2025](https://www.vtpi.org/tranelas.pdf)
  - Headway (frequency) elasticity averages 0.5, larger where service is infrequent (citing Redelmeier & El-Geneidy 2024). New routes take 1–3 years to reach full ridership (p. 12). Portland "Streamline" Frequent Service routes: +16.3% vehicle-hours gave +18.2% ridership, an implied elasticity of 1.11 (p. 12). — [Litman 2025](https://www.vtpi.org/tranelas.pdf)
  - Long-run elasticities are typically 2–3× short-run (p. 5). Fearnley & Bekken (2005), in Table 12: local public transport service level 0.43 short run, 0.75 long run; fare -0.44 short, -0.76 long. — [Litman 2025](https://www.vtpi.org/tranelas.pdf)
  - Dargay et al. (2002), Table 4: transit vehicle-km elasticity **France 0.29 short run, 0.57 long run**; England 0.57 short, 0.77 long. France fare elasticity -0.32 short, -0.61 long. This is the most relevant continental-European comparator in the document. — [Litman 2025](https://www.vtpi.org/tranelas.pdf)
  - Large changes: apply elasticities incrementally or multiplicatively, not linearly, because each step acts on a new base (p. 3). — [Litman 2025](https://www.vtpi.org/tranelas.pdf)
- **Holmgren, J. (2007). "Meta-analysis of public transport demand." *Transportation Research Part A* 41(10), 1021–1035. doi:10.1016/j.tra.2007.06.003** (record verified). Its meta-regression short-run values, as quoted by Litman (p. 11): fare -0.59, **level of service +1.05**, income -0.62, petrol price +0.4, car ownership -1.48. The values are US-calibrated. It recommends treating service as endogenous. — [RePEc record](https://ideas.repec.org/a/eee/transa/v41y2007i10p1021-1035.html); values via [Litman 2025](https://www.vtpi.org/tranelas.pdf)
- **Currie, G. & Wallis, I. (2008). "Effective ways to grow urban bus markets – a synthesis of evidence." *Journal of Transport Geography* 16(6), 419–429. doi:10.1016/j.jtrangeo.2008.04.007** (record verified; full text not read). Per its abstract and the Travelwest summary: the largest patronage growth comes from service-level increases and from BRT/bus priority aimed at reliability. The most cost-effective measures are low-floor buses, **bus priority at traffic signals**, new interchanges and real-time information. Reliability fixes typically give up to 10–20% more patrons where reliability is poor. — [RePEc](https://econpapers.repec.org/RePEc:eee:jotrge:v:16:y:2008:i:6:p:419-429); [Travelwest summary](https://travelwest.info/essential-evidence/no-160-effective-ways-to-grow-the-urban-bus-market)
- **Dunkerley, F., Wardman, M., Rohr, C., Fearnley, N. (2018). *Bus fare and journey time elasticities and diversion factors for all modes: a rapid evidence assessment*. RAND Europe / SYSTRA for UK DfT, RR-2367-DfT** (verified; PDF read). It found little new evidence on bus fare elasticities and does not recommend changing the overall range. Table 34 reproduces Dargay & Hanly (1999) urban full-fare elasticities: -0.2 to -0.3 short run, -0.4 to -0.6 long run. — [gov.uk PDF](https://assets.publishing.service.gov.uk/media/5b320789e5274a55d7a54aa0/bus-fare-journey-time-elasticities.pdf); [RAND page](https://www.rand.org/pubs/research_reports/RR2367.html)

### Inferences
- Worked estimate for Arad (main lines, frequency doubled = +100% vehicle-km on those lines). Ridership factor = 2^e:
  - short run, e = 0.38 → ×1.30 (+30%)
  - long run, e = 0.66 → ×1.58 (+58%)
  - Litman's upper long-run value, e = 1.0 → ×2.0
  - France-specific values: 0.29 short run → +22%; 0.57 long run → +48%
  - Recommended central range for the report: **+25–35% in 1–2 years, +50–60% long run**.
- Applying elasticities to a doubling stretches them beyond the marginal changes most were estimated on. Present the result as a range, not a point.
- Tram signal priority acts through in-vehicle time and reliability, not frequency. With an IVT elasticity of -0.4 to -0.6 (Paulley 2006), a 10% cut in tram running time gives roughly +4–6% tram riders, before any reliability bonus. Waiting time also falls when frequency doubles: the average wait is about half the headway, so the wait elasticity of -0.64 gives a consistent cross-check on the frequency effect. Do not add the two effects together, because that double-counts.

### Gaps
- I did not open the TRL593 report itself (trl.co.uk). Use the Paulley 2006 table numbers above as the citable figures.
- I could not open Holmgren 2007 or Currie & Wallis 2008 in full. Holmgren's numbers are quoted via Litman.
- I found no Romanian or Arad-specific elasticity estimates. Arad's current tram/bus ridership by line (CTP Arad) is needed to turn percentages into trips.

## 2. Car-to-transit shift: cross-elasticities and diversion ratios

### Takeaway
Only part of the new public transport riders come out of cars. UK recommended diversion factors say **about 25–30% of new bus riders and about 20–22% of new light-rail riders would otherwise have driven**. The recommended ranges are 0.20–0.35 (bus) and 0.15–0.30 (light rail/metro). Litman's rule of thumb is "a quarter to half". Car-use cross-elasticities with respect to transit are small: about **0.03–0.1 short run, 0.15–0.3 long run**.

### Cited Findings
- Dunkerley et al. (2018), Table A1 (p. xiv), recommended diversion factors for an intervention on **bus** (share of new bus users who would otherwise have used each mode):
  - car: 0.24 national weighted mean; 0.25 metropolitan; 0.30 metropolitan with no light rail; 0.30 metropolitan commute; 0.30 urban conurbation
  - walk: 0.14–0.26
  - no travel (generated trips): 0.10–0.19
  - It is based on 934 diversion factors in total. — [Dunkerley et al. 2018](https://assets.publishing.service.gov.uk/media/5b320789e5274a55d7a54aa0/bus-fare-journey-time-elasticities.pdf)
- Dunkerley et al. (2018), Table 29 (p. 38), intervention on **light rail/metro**: from bus 0.31, from **car 0.20** (0.22 for commuting), rail 0.20, walk 0.02, cycle 0.05, no travel 0.15. Most of the data come from Greater Manchester. In Table A2 the recommended range from car is **0.15–0.3 for light rail** and **0.20–0.35 for bus** in urban areas (both all purposes). — [Dunkerley et al. 2018](https://assets.publishing.service.gov.uk/media/5b320789e5274a55d7a54aa0/bus-fare-journey-time-elasticities.pdf)
- Litman (2025), p. 3: when bus ridership grows through lower fares, "typically 10-50%" of the added trips replace a car trip. When parking fees or tolls cut car trips, 20–60% shift to transit. On p. 19: "a quarter to half of increased transit ridership represents a reduction in automobile travel". Short-run car–transit cross-elasticity is about 0.05, rising to about 0.3 (perhaps 0.4) long run. — [Litman 2025](https://www.vtpi.org/tranelas.pdf)
- Paulley et al. (2006), Table 5 (London, Glaister 2001): **car use with respect to bus miles = 0.09**; car use with respect to Underground miles = 0.03; car use with respect to bus fare = 0.04. Table 6 (other UK urban areas): car use with respect to bus cost = 0.057, rail cost = 0.054. By contrast, bus use with respect to car cost = 0.55. In the authors' words, "public transport use is remarkably sensitive to car costs, but car use is much less dependent on public transport costs". — [Paulley et al. 2006](https://eprints.whiterose.ac.uk/id/eprint/2034/1/ITS23_The_demand_for_public_transport_UPLOADABLE.pdf)

### Inferences
- Formula for the Arad estimate: **car trips removed = (current riders on improved lines) × (2^e − 1) × diversion-from-car factor**. Example with placeholder ridership R: the long-run case gives R × 0.58 × 0.25 ≈ 0.15 R car trips removed, and the short-run case gives R × 0.30 × 0.25 ≈ 0.075 R. For the tram lines use the 0.20 light-rail factor; for bus lines, 0.25–0.30.
- Cross-check against Paulley's London car-use elasticity with respect to bus-miles (0.09): doubling bus-km gives 2^0.09 − 1 ≈ −6% car use in the served market in London-type conditions. Arad's public transport share is lower than London's, so expect a smaller car-side percentage. This supports presenting the car-traffic reduction in SUMO as a single-digit percentage, not tens of percent.
- The asymmetry is a strong argument for pairing more service with a car-side measure (parking pricing, see section 4). Car-side measures move transit demand much more than transit improvements move car demand.

### Gaps
- There is no diversion-factor evidence for Romanian or Central/Eastern European cities. The UK values are mostly from metropolitan areas.

## 3. Tram/light-rail introduction or upgrades and car use in European cities

### Takeaway
The evidence that trams alone reduce city-wide car use is mixed. A recent cross-city study (Prieto-Curiel 2025, *Nature Cities*) found **cities with a metro have significantly lower car shares, but cities with only a tram do not** differ from cities with no rail. French tram evaluations stress the urban-regeneration effects, and warn that appraisals overstate the benefit of modal shift. Present tram upgrades as part of a package (frequency + priority + parking/traffic restraint), not as a stand-alone car-reduction measure.

### Cited Findings
- **Prieto-Curiel, R. (2025). "Metros reduce car use in European cities but trams do not." *Nature Cities*, doi:10.1038/s44284-025-00342-7; arXiv:2511.08280** (verified on the arXiv abstract page, 11 Nov 2025). It uses harmonised modal-share data (CitiesMoving.com, ABC framework). Finding: "cities with a metro have a significantly lower share of car journeys than those with only a tram or no rail system". — [arXiv](https://arxiv.org/abs/2511.08280)
- **Darbéra, R. (2009/2010)**, on French tram appraisal (HAL halshs-00568222). Modal shift from car to tram is a central aim of tram projects. Appraisals often double-count the benefits of car reduction and ignore forgone fuel and parking tax revenue, so the net benefit of modal shift is "much lower than generally presumed". Summary seen via the RePEc record only; full text not read. — [RePEc](https://ideas.repec.org/p/hal/journl/halshs-00568222.html)
- The SINTROPHER (2012) state-of-the-art report notes that the scientific literature is sceptical about tram systems' transport impacts on territories (search snippet only). — [HAL PDF](https://halshs.archives-ouvertes.fr/halshs-01386524v1/file/rapport%202012%20SINTROPHER%20phase%201%20eng%20pre.pdf)
- A ULB master's thesis (Schneider, 2011/12) analyses household travel surveys (EMD) for Bordeaux, Grenoble, Nantes and Strasbourg on whether new tram users come from modal transfer or induced travel. Findings not verified. — [ULB PDF](https://mem-envi.ulb.ac.be/Memoires_en_pdf/MFE_11_12/MFE_Schneider_11_12.pdf)
- UK light-rail diversion evidence (mostly Greater Manchester Metrolink) gives a 0.20 share from car (Dunkerley et al. 2018, Table 29). — [Dunkerley et al. 2018](https://assets.publishing.service.gov.uk/media/5b320789e5274a55d7a54aa0/bus-fare-journey-time-elasticities.pdf)

### Inferences
- Arad already has a tram network, so the relevant evidence is about *upgrades* (frequency, priority, reliability), where the service/IVT elasticities in section 1 apply. Evidence on *new* tram systems is less relevant.
- The Prieto-Curiel finding argues for honesty in the report: tram quality improvements raise ridership, but the car-share effect depends on accompanying restraint measures.

### Gaps
- I found no verified before/after car modal-share figures for Strasbourg or Nantes. The French agency reports (ADEUS, AURAN, CERTU/CEREMA syntheses) and EMD comparisons would be the sources, but I did not retrieve them.
- I did not find the UK National Audit Office (2004) light-rail review or UK post-opening evaluations in this session.

## 4. Parking pricing elasticity of car trips to city centres

### Takeaway
Car trips are moderately sensitive to parking price. The meta-analytic mean is about **-0.4 to -0.5**, varying widely by context. The European TRACE values for total car-driver trips are lower, at **-0.16**. CBD-specific studies show strong substitution between parking locations, so parking measures must cover the whole centre.

### Cited Findings
- **Litman (2025), Table 10 (TRACE 1999, Tables 32–33)**, parking price elasticities of trips. Car driver: commuting -0.08, business -0.02, education -0.10, other -0.30, **total -0.16**. Public transport: total +0.02 (other purposes +0.04). — [Litman 2025](https://www.vtpi.org/tranelas.pdf)
- **Litman (2025), Table 11 (Hensher & King 2001, Sydney CBD)**: car trips to preferred CBD parking have an own elasticity of -0.541. A 10% price rise gives +3.63% park-and-ride, +2.91% public transport and -4.69% total CBD trips. Parking prices and tolls affect transit ridership 1.5–2× more than fuel costs, because they are paid per trip (p. 14). — [Litman 2025](https://www.vtpi.org/tranelas.pdf)
- **Concas, S. & Nayak, N. (2012)**, meta-analysis of parking price elasticity (25 articles, 169 elasticity estimates). Per FHWA: mean about -0.48, range about -6.22 to 0; a meta-model value for the US of -0.39 (FHWA attributes this to the meta-analysis; the attribution is inferred from context). I could not confirm the original venue (presented at TRB 2012). Treat it as partially verified. — [FHWA Office of Operations, ch. 2](https://ops.fhwa.dot.gov/publications/fhwahop23023/ch2.htm)
- **Lehner, S. & Peer, S. (2019). "The price elasticity of parking: A meta-analysis." *Transportation Research Part A* 121, 177–191** (50 studies; record verified). This is the more recent and better-documented meta-analysis to cite alongside Concas & Nayak. — [RePEc](https://ideas.repec.org/a/eee/transa/v121y2019icp177-191.html); [WU research portal](https://research.wu.ac.at/en/publications/the-price-elasticity-of-parking-a-meta-analysis-3/)

### Inferences
- For the Arad centre, a -0.16 (TRACE, all purposes) to -0.4 (meta-analytic) car-trip elasticity is a defensible range. For example, a 50% parking price increase gives 1.5^-0.16 ≈ -6% to 1.5^-0.4 ≈ -15% of car trips to the centre, before relocation to unpriced streets.

### Gaps
- I did not read the Lehner & Peer headline mean elasticity directly. Look it up before quoting a number.

## 5. SUMP guidance and the Romanian legal basis for PMUD

### Takeaway
The EU reference is the **SUMP Guidelines, 2nd edition (Rupprecht Consult, 2019)**, published by the European Commission/Eltis. In Romania the PMUD was brought into the planning system by **OUG 7/2011 and Legea 190/2013, amending Legea 350/2001**. The application norms are in **Ordinul MDRAP 233/2016**, and Arad's PMUD 2021–2027 sits within that framework.

### Cited Findings
- **Rupprecht Consult (ed.) (2019). *Guidelines for Developing and Implementing a Sustainable Urban Mobility Plan*, Second Edition.** Authors: S. Rupprecht, L. Brand, S. Böhler-Baedeker, L. M. Brunner. Launched 2 October 2019 at the CIVITAS Forum, Graz. Developed with DG MOVE, CIVITAS SUMP projects, Eltis and INEA. Licence CC BY-NC-ND 4.0. Hosted on Eltis with topic guides and practitioner briefings; an annex/glossary followed in February 2020. — [EC DG MOVE news](https://transport.ec.europa.eu/news-events/news/new-guidelines-sustainable-urban-mobility-planning-2019-10-02_en); [Rupprecht Consult](https://www.rupprecht-consult.eu/news/news-detail/news/second-edition-of-sump-guidelines-released-at-civitas-forum); [Zenodo record](https://zenodo.org/record/3888371); [Eltis](https://www.eltis.org/mobility-plans/sump-guidelines)
- The SUMP cycle in the 2nd edition (4 phases, 12 steps, 32 activities) is from my prior knowledge. I did not verify it on a page this session, so check it in the PDF before citing.
- Romania: the EU Urban Mobility Observatory has a member-state profile for SUMPs in Romania. — [Urban Mobility Observatory, Romania profile](https://urban-mobility-observatory.transport.ec.europa.eu/sustainable-urban-mobility-plans/member-state-profiles/romania_en)
- Legea 350/2001 (land-use planning and urbanism) was amended so that the urban mobility plan became part of the planning system: OUG 7/2011 and Legea 190/2013. The application norms are Ordinul MDRAP nr. 233/26.02.2016. Ordinul MDLPA 3232/2022 set up the national support group for optimising PMUDs. These are from search summaries; I did not read the consolidated article text. — [Ordinul 233/2016 (PDF, Baia Mare copy)](https://www.baiamare.ro/Baiamare/Servicii/Serviciul%20Dezvoltare%20Urbana/PUZ-uri/ORDIN%20%20Nr.%20233%20din%2026%20februarie%202016%20pentru%20aprobarea%20Normelor%20metodologice%20de%20aplicare%20a%20Legii%20nr.%20350_2001.pdf); [Ordin MDLPA 3232/2022](https://legeaz.net/monitorul-oficial-1228-2022/ordin-mdlpa-3232-2022)

### Inferences
- In the report, cite "Legea 350/2001, as amended (incl. OUG 7/2011, Legea 190/2013), and its methodological norms (Ordinul MDRAP 233/2016)". Avoid citing a specific article number until it is checked on legislatie.just.ro.

### Gaps
- I did not confirm the exact article (often cited as art. 46 / art. 46^1) or which municipalities must adopt a PMUD. Check the consolidated text on legislatie.just.ro.

## 6. Multi-criteria appraisal (MCA / MAMCA)

### Takeaway
Cite **Macharis & Bernardini (2015)** for MCDA in transport appraisal and the case for a multi-actor approach (MAMCA). Cite the **EC CBA Guide (2014)** as the EU economic appraisal reference that MCA complements.

### Cited Findings
- **Macharis, C. & Bernardini, A. (2015). "Reviewing the use of Multi-Criteria Decision Analysis for the evaluation of transport projects: Time for a multi-actor approach." *Transport Policy* 37, 177–186** (record verified). It reviews MCDA in transport appraisal and finds stakeholder integration uncommon. It proposes MAMCA (Multi-Actor Multi-Criteria Analysis). A citing paper reports that it reviewed 276 publications from 1985–2012, with AHP dominant (secondary, unverified). — [RePEc](https://econpapers.repec.org/RePEc:eee:trapol:v:37:y:2015:i:c:p:177-186); [KU Leuven Lirias](https://lirias.kuleuven.be/retrieve/752208)

### Inferences
- A MAMCA framing fits a council-facing app: show the same scenarios scored by different actor groups (residents, commuters, businesses, the PT operator, the city).

### Gaps
- I did not retrieve the JASPERS options-analysis guidance or a Romanian "Ghid ACB" for urban transport this session.

## 7. Value of travel time (EU CBA Guide 2014, HEATCO) and annualisation

### Takeaway
The **EC DG REGIO *Guide to Cost-Benefit Analysis of Investment Projects* (December 2014)** does not publish a Romanian value-of-time table. It says to prefer national values, otherwise derive work time from gross wage plus overheads, and set non-work time at **25–40% of work VoT**. HEATCO values are a "last resort". VoT should grow with GDP per capita (elasticity 0.7 work, 0.5 non-work). Use the **5% social discount rate for Cohesion countries** (Romania).

### Cited Findings
- **European Commission, DG Regional and Urban Policy (2014). *Guide to Cost-Benefit Analysis of Investment Projects: Economic appraisal tool for Cohesion Policy 2014–2020*.** Brussels, December 2014 (verified; PDF read). — [EC PDF](https://ec.europa.eu/regional_policy/sources/studies/cba_guide.pdf)
  - Work time VoT: the cost-saving approach (gross hourly labour cost from the national statistical office + employer costs and overheads). Official national values are preferred (Section 3.8.1). — [EC CBA Guide 2014](https://ec.europa.eu/regional_policy/sources/studies/cba_guide.pdf)
  - Non-work VoT: inferred from behaviour. Without national data, set it as a share of work VoT, "usually ranges between 25 % and 40 %". HEATCO suggests 30–42%. — same
  - Growth over time: VoT escalates with GDP per capita, recommended elasticity 0.7 (work) and 0.5 (non-work). "If HEATCO values are adopted as a last resort, the use of lower elasticity is recommended." — same
  - Apply VoT to passengers, not vehicles, using occupancy rates. Generated traffic gets half the benefit (rule of half). — same
  - Social discount rate: **5% for major projects in Cohesion countries, 3% for other Member States** (2014–2020). — same
  - Worked road case study in the guide: work trips EUR 12.90/h (from the national average wage), non-work EUR 4.30/h (1/3 of work). This is an illustrative example, not a Romanian default. — same
- **HEATCO (2006). *Deliverable 5: Proposal for Harmonised Guidelines*** (Bickel, P. et al., IER University of Stuttgart, EU FP6 project 502481). It gives country-specific VTTS for EU-25 + CH (2002 €, PPP). The Romanian table was not extracted this session. — [HEATCO D5 (Stuttgart repository)](https://elib.uni-stuttgart.de/server/api/core/bitstreams/99416160-e71b-4e00-a4ec-74b22c81da54/content); [CORDIS project](https://www.cordis.europa.eu/project/id/502481/results)

### Inferences
- Annualisation, which these sources did not give: the usual practice is peak-hour savings × peak hours per day × working days per year. National guidance typically uses about 250–260 working days for commuting and a separate inter-peak/weekend factor. Example: annual saving = Δminutes per trip × trips in the peak hour × (peak-to-daily expansion factor) × ~250 days ÷ 60 × VoT. **This is a modelling convention, not a sourced figure**, so state the assumption explicitly in the report.
- For Romania, derive work VoT from INS gross average earnings plus employer costs, and set non-work VoT at about 30% of it, citing the EC Guide's method.

### Gaps
- I did not get the Romanian HEATCO VTTS value, or a Romanian official VoT (CNAIR / Master Plan de Transport). The JASPERS road/urban transport appraisal guidance may hold Romanian defaults; not retrieved.

## 8. WHO HEAT for walking and cycling

### Takeaway
Cite **Kahlmeier et al. (2017), WHO Regional Office for Europe**. HEAT uses all-cause mortality relative risk **0.89 for walking (168 min/week, ages 20–74, benefit cap 30%)** and **0.90 for cycling (100 min/week, ages 20–64, cap 45%)**, valued with the VSL. A newer edition (2024, with e-bikes and global applicability) exists.

### Cited Findings
- **Kahlmeier, S., Götschi, T., Cavill, N., Castro Fernandez, A., Brand, C., Rojas Rueda, D., Woodcock, J., Kelly, P., Lieb, C., Oja, P., Foster, C., Rutter, H., Racioppi, F. (2017). *Health economic assessment tool (HEAT) for walking and for cycling. Methods and user guide on physical activity, air pollution, injuries and carbon impact assessments*. Copenhagen: WHO Regional Office for Europe. ISBN 978 92 890 5278 8** (verified; PDF read; I saw the first three authors and the ISBN, and the rest of the author list is from the WHO record). — [WHO publication page](https://www.who.int/europe/publications/i/item/9789289052788); [PDF copy (rsu.lv)](https://www.rsu.lv/sites/default/files/book_download/heat.pdf)
  - Relative risk of all-cause mortality: **cycling 0.90 (CI 0.87–0.94) at 100 min/week**, ages 20–64, maximum risk reduction 45%; **walking 0.89 (CI 0.83–0.96) at 168 min/week**, ages 20–74, maximum 30%. Linear dose–response. The meta-analysis covers 7 cycling and 14 walking studies (Section 1.1.2 and the table of inputs). — [HEAT 2017](https://www.rsu.lv/sites/default/files/book_download/heat.pdf)
  - It values deaths prevented with the VSL, based on the OECD (2012) review (EU average VSL cited as €2.132 million in its source), and recommends a local VSL where one exists. Benefits build up over a ramp-up period. — same
  - A 2024 update makes HEAT globally applicable, adds e-biking, and covers physical activity, air pollution, road fatalities and carbon. — [WHO Europe (2024 edition record)](https://www.who.int/europe/publications/i/item/9789289058377)
- Tool: heatwalkingcycling.org (online calculator). Cite the methods guide plus the tool version and access date.

### Inferences
- For Arad, HEAT can value the extra walking to and from stops by new public transport riders (switching from car adds walk access/egress). Use the Romanian country defaults in the tool.

### Gaps
- I did not extract the full author list of the 2024 edition or its bibliographic details.
