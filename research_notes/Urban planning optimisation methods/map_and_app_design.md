# Map and app design for urban and transport scenario communication

Research notes for redesigning the Arad SUMO/OSM maps (waiting-time change per street, closures, before/after, neighbourhood accessibility) and for building a shareable interactive page for Arad city council. Collected 2026-12-16. Note: only about 15 searches and fetches were made. Several named exemplars (TfL LTN maps, FT/NYT pieces, Swisstopo, Topi Tjukanov, Kontur, Uber Movement) could not be checked within that budget. They are listed under Gaps and not described as fact.

## 1. Cartographic rules for street-network change maps

### Takeaway
Waiting-time change has a meaningful zero, so use a diverging scale: a light neutral midpoint (beige or light grey, not saturated), two perceptually uniform, colour-blind-safe arms, a symmetric range and a labelled legend. Hue alone is not enough. Change must also differ in lightness from the basemap, and size (line width) is one of only two variables readers perceive quantitatively.

### Cited findings
- Use a diverging scale when the data has a meaningful midpoint (zero, a target, an average). Use a sequential scale when it has none. The choice is "an editorial choice": sequential tells a story about the highest values, diverging about both extremes. — [Muth, Datawrapper, 16 Mar 2021](https://www.datawrapper.de/blog/diverging-vs-sequential-color-scales)
- Each half of a diverging scale covers only half the value range, so differences look more pronounced. Readers need a clear legend, and the title can double as the colour key ("red = longer waits"). Annotate, and use intuitive colours such as red for bad. Values near the midpoint fade to a light neutral (beige). — [Muth, Datawrapper 2021](https://www.datawrapper.de/blog/diverging-vs-sequential-color-scales)
- Label the midpoint so readers know what the scale diverges from. Datawrapper and Flourish set the midpoint by default as the mean of the data's min and max, not at a meaningful value such as 0, so set it to 0 by hand. — [PolicyViz, "Your legend is a chart", 2022](https://policyviz.com/2022/02/07/your-legend-is-a-chart/)
- Diverging palettes "show deviation of data values in one of two directions relative to a neutral midpoint." — [Socrata docs](https://support.socrata.com/hc/en-us/articles/360060353473-Maps-Diverging-Scale-and-Midpoint); see also the [Ordnance Survey cartography guide on colour](https://docs.os.uk/more-than-maps/geographic-data-visualisation/guide-to-cartography/colour)
- Visual variables: Bertin treated only position and size as quantitative. Size, value (lightness) and position are ordered. Hue is associative and selective but not ordered, so it suits categories (for example closure type), not magnitudes. Size and lightness are "dissociative": they make features stand apart from the group. — [Axis Maps Cartography Guide: Visual variables](https://axismaps.com/guide/visual-variables)
- Rainbow and red-green colour maps distort data through uneven perceptual steps; in one example the divergence from the true data was over 7%. Colour-blind readers cannot read them. Crameri et al. offer free perceptually uniform, colour-blind-safe "Scientific colour maps", including diverging ones. — [Crameri, Shephard & Heron, Nature Communications 11:5444 (2020)](https://www.nature.com/articles/s41467-020-19160-7); download at fabiocrameri.ch/colourmaps
- About 8% of men and 1% of women have deficient colour vision. — [University of Oslo / Titan, 2021](https://titan.uio.no/english/2021/improper-use-colours-can-distort-scientific-data)
- A secondary summary of Axis Maps' advice: choose colours that differ in lightness from the background, not only in hue. — [CASRAI map design guide](https://casrai.org/guides/map-design) (secondary; original page not checked)
- The tmap book and Gimond's spatial-analysis text explain how visual variables map to data types; useful references for symbol classes. — [tmap book ch. 6](https://r-tmap.github.io/tmap-book/visual-variables.html); [Gimond ch. 4](https://mgimond.github.io/Spatial/symbolizing-features.html)

### Inferences (design rules for the Arad maps, from the findings above plus standard cartographic practice)
- **Encode twice.** On the waiting-change map, colour gives the sign and size of change (diverging, 5–7 classed steps, symmetric, for example ±5/15/30/60 s per vehicle). Line width gives the importance of the street (traffic volume or road class). Streets with negligible change (inside the neutral class) should be thin and light grey so they recede. That makes the readable figure "only the streets that changed".
- **Classed, not continuous.** Classed steps with round break values make legends readable for officials, and they hide the noise of tiny model changes. Set a "no meaningful change" band from seed-to-seed variation (the project already judges changes "consistent across seeds").
- **Colour-blind-safe pair.** Use blue (better) to orange/red (worse), for example ColorBrewer RdBu or PuOr, or Crameri "vik" or "roma". Avoid red-green.
- **Basemap restraint.** Use a very light basemap (or none): river, parks, built-up area in faint tints, a few street names in a muted grey. The data lines sit on top with a thin white casing, so they stay legible where they cross other lines.
- **Labels.** Label only the 8–15 streets the story is about (in the data colour or dark grey, halo-ed), plus landmarks officials know (Podul Traian, Piața Avram Iancu, Theatre, City Hall, the Mureș). The project brief already notes that the teacher's maps have no street names; this is the single biggest fix.
- **Closures and interventions** are a separate categorical layer drawn above the change layer (black or dark hatched line, modal-filter glyph, "no entry" bar) so readers see cause and effect together.
- **Before/after vs difference.** For decisions, the difference map is primary. Before and after side by side (small multiples with the same scale and extent) works as a supporting view. Never use two maps with different auto-scaled legends.
- **Locator/inset.** Each zoomed scenario map needs a small inset of Arad showing the extent box, plus a scale bar (in metres, or "5 min walk"). North arrow only if the map is rotated; a normal north-up web map does not need one.
- **Small multiples** for packages 0b / A / B / C: same extent, same classes, one shared legend, short titles stating the finding ("Zone 30: waits rise on 3 boundary streets, fall in 41 residential ones").

### Gaps
- Could not verify Axis Maps' pages on visual hierarchy or line weight; line-width rules above are inference from Bertin's "size is quantitative".
- Kenneth Field's "Cartography." (Esri Press) was not checked directly; only a sample-page PDF surfaced ([Esri](https://esri.com/content/dam/esrisites/en-us/esri-press/book-pages/sample-page/cartography-definitive-guide-making-maps-sc.pdf)).
- The full Muth post on choropleth palettes ([link](https://www.datawrapper.de/blog/how-to-choose-a-color-palette-for-choropleth-maps)) was not read.

## 2. Distinctive exemplary projects (2015–2026)

### Takeaway
The strongest exemplars do three things. They show the network logic (cells, sectors, filters) rather than raw numbers. They pair a city-wide headline with a street-level drill-down. They are honest about boundary roads. Only some named projects could be verified in this pass.

### Cited findings
- **Ghent Circulation Plan (2017):** the centre was split into six sectors (plus an enlarged car-free core), reachable only via the ring road, with no driving between sectors. About 40% of central motor traffic was through traffic before the plan. The city publishes a "digital map of the Circulation Plan". — [Stad Gent: The Circulation Plan](https://stad.gent/en/mobility-ghent/circulation-plan); [Original plan PDF 2016](https://stad.gent/sites/default/files/page/documents/20161024_CirculatieplanBinnenstadGent.pdf); [EU Urban Mobility Observatory case study](https://urban-mobility-observatory.transport.ec.europa.eu/resources/case-studies/gents-traffic-circulation-plan-belgium_en). The TML Leuven evaluation found that residents and users needed further information through signage and *interactive communication*. — [TML Leuven](https://www.tmleuven.be/en/project/circulatieplangent). Reported outcomes: cyclists +25%, public transport +28%, about €5 million cost, planned over 2.5 years and implemented in one weekend. — [CIHT magazine Feb 2018](https://www.ciht.org.uk/media/10927/february-magazine-2018-ghent-traffic-free-city-centre.pdf); [T&E](https://www.transportenvironment.org/news/how-belgian-city-cutting-rush-hour-traffic) (secondary)
- **London LTN monitoring (Lambeth):** the stage 1 and 2 reports map traffic change for inside streets and boundary roads separately. Railton stage 2: Effra Rd and Coldharbour Lane East −20%, Coldharbour Lane West +16%. Ferndale's report states openly that TfL boundary roads (Brixton Rd, Stockwell Rd) were not counted. — [Railton stage 2 report](https://www.lambeth.gov.uk/streets-roads-transport/low-traffic-neighbourhood-monitoring-reports/railton-ltn-stage-two-monitoring-report); [Railton stage 2 PDF](https://www.lambeth.gov.uk/sites/default/files/2021-09/Railton%20LTN%20Stage%202%20Monitoring%20Report_FINAL.pdf); [Ferndale stage 1](https://www.lambeth.gov.uk/streets-roads-transport/ferndale-low-traffic-neighbourhood-stage-one-monitoring-report/analysis). A meta-analysis of 46 London LTNs found the schemes only marginally associated with boundary-road changes. — [Thomas & Aldred, Westminster (2023)](https://westminsterresearch.westminster.ac.uk/download/74b26baccb2dbc0d26f1ca1773b3cdcd08402ef0e79fae1908f79d77c2cb7653/6168872/1-s2.0-S2213624X23001785-main.pdf) (snippet-level; not read in full)
- **A/B Street LTN tool / Connected Neighbourhood Tool (Dustin Carlino, 2022–):** a free browser tool that shows the routes drivers could take through a neighbourhood to avoid main roads (rat-runs), so modal filters can be placed and tested "intuitively and rapidly". The first version was used with Bristol City Council in a liveable-neighbourhood consultation with in-person workshops. It was later developed with Sustrans and funded by Transport Scotland (cnt.scot). No mobile support. — [A/B Street LTN docs](https://a-b-street.github.io/docs/software/ltn/index.html); [CNT user guide](https://a-b-street.github.io/ltn/user_guide.html); [SotM 2021 talk](https://media.ccc.de/v/sotm2021-9963-a-b-street-using-osm-for-transportation-advocacy); [GitHub](https://github.com/a-b-street/abstreet)
- **15-minute city platform (Bruno et al., Sony CSL, Nature Cities 2024):** open-access web platform using OSM and GeoPandas for about 10,000 cities worldwide. It maps average walking or cycling time to essential services on a hexagon grid. — [Platform](https://whatif.sonycsl.it/15mincity); [Paper arXiv 2408.03794](https://arxiv.org/html/2408.03794v1); [CSH Vienna](https://csh.ac.at/publication/a-universal-framework-for-inclusive-15-minute-cities/); [EurekAlert image](https://www.eurekalert.org/multimedia/1042024)
- **Washington Post "How walkable is your neighborhood?" (Dec 2024):** neighbourhoods coloured by walking time to nine amenity categories, about 200 US metros, built on the Sony CSL framework. FlowingData judged it easier to use than the Sony map, though narrower in scope. — [FlowingData, 20 Dec 2024](https://flowingdata.com/2024/12/20/map-of-walkable-neighborhoods/); [Google Maps Mania](https://googlemapsmania.blogspot.com/2024/12/do-you-live-in-15-minute-city.html) (secondary; WaPo page not fetched)
- **Barcelona Superilla:** the city runs an interactive "map of urban transformations" (completed, in progress, planned) and a strong graphic identity. The "#" (the grid "cushion") is the recurring graphic device of the Superilla book. Superblocks group nine blocks, with a 10 km/h limit inside; Sant Antoni NO₂ −33% (City Council figure). — [Superilles site](https://ajuntament.barcelona.cat/superilles/en); [Pla Superilla](https://barcelona.cat/pla-superilla-barcelona/en/barcelona-superblock); [Superilla book PDF](https://ajuntament.barcelona.cat/bcn-llibres/estatics/files/20249/ca0ee5c3_bcn-superilla-baixa-esp.pdf); [Datawrapper blog, Morillo 2021](https://www.datawrapper.de/blog/barcelona-urban-planning-superblocks)
- **Paris Plan Vélo 2021–2026:** €250M; a "Vélopolitain" core network styled like a metro network, plus a secondary network; layers are published as open data. — [paris.fr (EN)](https://www.paris.fr/en/pages/a-new-cycling-plan-for-a-100-bikeable-city-28350); [data.gouv.fr dataset](https://www.data.gouv.fr/datasets/plan-velo-2021-2026); [Press kit 2024](https://cdn.paris.fr/paris/2025/04/23/plan-velo_dossier-de-presse_fr-2024-web-W8kI.pdf). Km figures conflict between sources (130 km secured + 52 km made permanent vs "about 180 km new").
- **Eric Fischer "Locals and Tourists" (Flickr/Picasa geotags):** a classic restrained three-colour dot map on a dark ground (blue = locals, red = tourists, yellow = unclear). Older than 2015 but still the reference for minimal categorical density mapping. — [Smithsonian](https://www.smithsonianmag.com/science-nature/cities-as-seen-by-locals-or-tourists-45348217/); [ArchDaily](https://www.archdaily.com/920002/a-series-of-maps-reveals-the-difference-in-how-cities-are-perceived-by-tourists-and-locals)
- **NYC congestion pricing (2025) results graphics:** NYU C2SMART congestion tracker (hourly speed change, year on year), StreetLight route travel times, NBER speed-change time series against control cities. Good examples of "before vs after plus control". — [C2SMART tracker](https://c2smart.engineering.nyu.edu/manhattan-congestion-tracker/); [StreetLight](https://www.streetlightdata.com/is-congestion-pricing-working-in-nyc/); [NBER digest](https://www.nber.org/digest/202506/impact-new-york-citys-congestion-pricing-program); [Bloomberg CityLab, 22 Dec 2025](https://www.bloomberg.com/news/articles/2025-12-22/nyc-congestion-pricing-is-the-controversial-program-working)

### Inferences
- For Arad, the **Ghent sector diagram** (a ring plus coloured sectors, with arrows showing you exit to the ring) is the most transferable visual for scenario 9 (Ghent sectors) and Zone 30. It explains the logic before any numbers appear.
- The **Lambeth pattern** of reporting inside streets and boundary roads separately and admitting the gaps fits our "judge street by street" caveat. Officials worry most about boundary roads, so show them explicitly.
- The **A/B Street rat-run view** is the model for showing why a filter works. Draw the possible cut-through routes before and after a closure.
- **Hexagon accessibility** in the Sony CSL/WaPo style (minutes to services, sequential palette) suits the Plan step 5 accessibility layer.

### Gaps
- Not verified in this pass, so no claims are made about them: TfL's own LTN/Streetspace maps, NYT/Guardian/FT/Pudding urban interactives, Kontur and Mapbox showcases, Uber Movement (shut down in 2023, from memory, unverified), Swisstopo, Topi Tjukanov's work, Datawrapper locator maps, Observable maps. Search returned nothing usable on Tjukanov and nothing specific on the NYT congestion-pricing graphic.
- No source analysed the communication design (legend, hierarchy) of the Barcelona or Ghent maps themselves.

## 3. Interactive scenario explorer patterns

### Takeaway
A "martini glass" structure is supported for planning engagement: a short author-led linear story (scroll) followed by an open, reader-driven map. Evidence that specific widgets (swipe vs toggle vs slider) change officials' decisions was not found.

### Cited findings
- The martini-glass structure: a "stem" (author-driven linear narrative, done with scrollytelling) followed by a "bowl" (reader-driven exploration on an interactive map). It was evaluated for an urban-heat map narrative (conference abstract; preliminary). — [Beisenbayev & Gartner, TU Wien, Abstracts of the ICA 12:10 (Sept 2026)](https://ica-abs.copernicus.org/articles/12/10/2026/); [PDF](https://ica-abs.copernicus.org/articles/12/10/2026/ica-abs-12-10-2026.pdf)
- A planning consultancy found that scrolling linear narratives suit engagement, where a project has to be justified before feedback is asked for. Surveys embedded in its Highway 1 story drew about 500 public responses. — [Urban Systems](https://urbansystems.ca/?p=3642)
- Los Angeles City Planning built a story map for each community-plan update to show proposed changes and collect input. — [LA City Planning](https://planning.lacity.gov/node/133298)
- Mapbox publishes a no-code scrollytelling template (storytelling with chapters that fly the map to set views). — [Mapbox Impact Tools: interactive storytelling](https://labs.mapbox.com/education/impact-tools/interactive-storytelling)
- Ghent's evaluators specifically recommended interactive communication to explain a circulation change. — [TML Leuven](https://www.tmleuven.be/en/project/circulatieplangent)
- A/B Street's LTN tool makes filter placement "rapidly explorable" and was used live in council workshops. — [A/B Street docs](https://a-b-street.github.io/docs/software/ltn/index.html)

### Inferences (recommended pattern for the Arad page)
1. **Opening headline** in one sentence with one number, plus a city map of Arad with the 3 scales outlined.
2. **Scroll chapters** (stem), one per package (0b → A → B → C). Each chapter flies the map to the area, highlights the intervention in black and the change in the diverging colour, with a 2–3 line plain-language caption stating the value ("waits on Bd. Revoluției −18 s per car; 2 boundary streets +6 s").
3. **Explorer** (bowl): a segmented scenario toggle (not a dropdown) to switch the change layer; an optional before/after swipe for one scenario; hover or tap on a street opens a card (name, before, after, change, caveat on seed consistency).
4. **Accessibility tab:** hexagons of minutes to services, with a toggle for walk/cycle and current/with scenario.
5. **Honesty panel:** "what the model can and cannot say" (traffic volumes copied from Timișoara, cars and trucks only). Officials trust caveats that are stated plainly, as in the Lambeth reports.
- Sliders suit continuous parameters (for example a "% traffic evaporation" assumption). Discrete scenarios should use toggles.

### Gaps
- No user-study evidence specific to city officials or councillors was found. The ICA abstract's results were not read (PDF not fetched).

## 4. Typography and colour that feel editorial rather than default

### Takeaway
Few sourced findings exist in this pass. The main sourced points: let one restrained accent carry the story, make the title the key, use intuitive semantic colours, and avoid software-default rainbows. Specific font pairings below are inference.

### Cited findings
- Software defaults (once rainbow in MatLab, Paraview and others) persist through inertia. Deliberately chosen perceptual palettes communicate more honestly. — [Crameri et al. 2020](https://www.nature.com/articles/s41467-020-19160-7)
- Turn the title into the colour key and annotate directly on the graphic, not only in a legend. — [Muth, Datawrapper 2021](https://www.datawrapper.de/blog/diverging-vs-sequential-color-scales)
- Datawrapper's guide to colour in data-vis style guides (palette roles: one highlight, greys for context). — [Datawrapper: colors for data vis style guides](https://blog.datawrapper.de/colors-for-data-vis-style-guides)
- A strong project identity can come from one graphic device repeated everywhere, as with Barcelona Superilla's "#" grid motif. — [Superilla book](https://ajuntament.barcelona.cat/bcn-llibres/estatics/files/20249/ca0ee5c3_bcn-superilla-baixa-esp.pdf)

### Inferences
- **Palette:** a warm off-white paper ground (for example #F4F1EA), ink near-black (#1D1D1B), the Mureș in a single desaturated blue, parks in a faint sage. Data colours come only from the diverging pair (blue for improvement, burnt orange or red for worsening) plus black for interventions. Everything else stays grey.
- **Type:** an editorial serif for headlines and numbers (for example Fraunces, Source Serif, Newsreader) paired with a clean grotesk for UI and labels (Inter, IBM Plex Sans, Public Sans). Use tabular figures for numbers. All are open fonts; embed them as base64 or subsets in a single HTML file so nothing depends on Google Fonts at runtime.
- **Local identity:** a recurring motif from Arad itself (the bend of the Mureș, or the ring as a circle glyph) as the "#" equivalent, used in section markers.

### Gaps
- No sourced NYT/FT graphics-desk style writing was retrieved in this pass.

## 5. Technical: lightweight libraries for one self-contained HTML page

### Takeaway
For a city-scale street network (a few thousand segments), Leaflet with GeoJSON, or plain D3/SVG with no tiles at all, is fast enough and fully self-contained. MapLibre adds smooth vector styling, but labels and basemaps need glyph and tile files, which break offline unless bundled (PMTiles helps). deck.gl is overkill at this size.

### Cited findings
- A peer-reviewed benchmark (2025) found Leaflet and OpenLayers fastest for vector datasets up to 50,000 lines and 10,000 polygons. WebGL libraries (MapLibre, Mapbox GL) showed no clear scaling advantage there. For 50,000+ points, Mapbox GL ranked first. — [ISPRS IJGI 14(9):336 (2025)](https://www.mdpi.com/2220-9964/14/9/336); [ICA abstract 10:14 (2025)](https://ica-abs.copernicus.org/articles/10/14/2025/ica-abs-10-14-2025.pdf)
- deck.gl is aimed at very large datasets and is usually layered on MapLibre or Leaflet. — [Solmetra comparison](https://www.solmetra.com/maps-integration/); [Jawg: MapLibre vs Leaflet](https://blog.jawg.io/maplibre-gl-vs-leaflet-choosing-the-right-tool-for-your-interactive-map/)
- **PMTiles:** a single-file vector-tile archive that MapLibre reads by HTTP range request, so no tile server is needed. Register the `pmtiles://` protocol with `maplibregl.addProtocol`. The Protomaps CLI can extract a city area from the world basemap. OSM/ODbL attribution is required. The MapLibre demo glyph server is for demos only: labels fail offline unless the glyphs are self-hosted. — [MapLibre PMTiles example](https://www.maplibre.org/maplibre-gl-js/docs/examples/pmtiles/); [Protomaps docs: PMTiles + MapLibre](https://docs.protomaps.com/pmtiles/maplibre); [PMTiles GitHub](https://github.com/protomaps/PMTiles); [Protomaps FAQ](https://protomaps.com/faq)
- Range requests need a served file. A file packed inside a single HTML (base64) would need a custom loader. Bundling is practical for small regional extracts (under about 50 MB). — [MapLibre Flutter PMTiles notes](https://maplibre.org/flutter-maplibre-gl/advanced/pmtiles/)

### Inferences (trade-offs for a Claude artifact or single HTML page)
| Option | Self-contained? | Pros | Cons |
|---|---|---|---|
| **D3 + GeoJSON → SVG, no tiles** | Fully (inline GeoJSON + inlined d3 or a CDN copy) | Total design control (paper look, custom labels, river, small multiples, print-quality); smallest; no tile dependency | Pan and zoom must be built (d3-zoom); label collision handled by hand |
| **Leaflet + GeoJSON, no basemap or a light raster** | Yes, if no tile layer (draw our own OSM context layers as GeoJSON) | Simple, robust, mobile-friendly; fast for about 10k lines per the benchmark | Raster tiles from OSM/CARTO are external and may be blocked or rate-limited; styling less refined |
| **MapLibre GL + inline GeoJSON (empty style)** | Yes if `glyphs` is avoided (use HTML labels or symbol-free) | Smooth zoom, data-driven `line-width`/`line-color` expressions, swipe compare plugins | Text labels need a glyph server; heavier JS |
| **MapLibre + PMTiles basemap** | Only with a hosted .pmtiles file | Real vector basemap, very fast | Needs file hosting and range requests; not a single file |
| **deck.gl** | With a CDN | GPU, animated trips (SUMO FCD) | Overkill for about 5k edges; weaker cartographic text |
- Recommendation: a **D3/SVG main map** (an editorial, distinctive look, with streets, river and labels pre-projected from the SUMO network and OSM, and only the relevant streets labelled) plus **small-multiple SVGs** for package comparisons. Optionally Leaflet for a "zoom anywhere" explorer with self-drawn context layers. This avoids every external tile dependency.

### Gaps
- No benchmark of D3/SVG against canvas or WebGL at thousands of lines was found. SVG with about 5–10k paths is generally fine in modern browsers, but that is unverified here; test with the Arad network.
- Whether Claude artifacts allow external CDN scripts and tile URLs was not checked here (the `pages` guide of the artifacts server should be consulted).
