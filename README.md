# Where in Sydney can you see the midnight fireworks?

A line of sight from every 5 m of Sydney within 10 km of the Harbour Bridge to the top of its arch, and how many people live under a rooftop that can see it. **Live version, with the video:** [getplotlay.com/showcase/sydney-fireworks-view](https://www.getplotlay.com/showcase/sydney-fireworks-view/)

![Midnight in Plotlay's 3D view: gold on the ground where the top of the arch is in sight, fireworks over the bridge and the barges](visuals/3d-midnight.jpg)

[![Open in Plotlay](https://img.shields.io/badge/Open_in-Plotlay-1d4f91)](https://app.plotlay.io/?example=sydney-fireworks-view&as=client)

## The numbers

About 285,000 of the 1,051,000 people who live within 10 km of the arch (2021 Census) live under a rooftop with a clear line of sight to its top, 134 m above the harbour: 27.1%.

| Within | Residents | In sight | Share |
|---|---:|---:|---:|
| 2 km of the arch | 33,093 | 18,711 | 56.5% |
| 5 km | 336,476 | 108,154 | 32.1% |
| 10 km | 1,050,999 | 285,102 | 27.1% |

Within 10 km, 9.3% of the open land (17.5 km²), 28.3% of the roofs (13.9 km²) and 23.7% of the water (18.3 km²) is in sight.

| SA2 | Residents within 10 km | In sight | Share |
|---|---:|---:|---:|
| Five Dock - Abbotsford | 21,006 | 14,133 | 67% |
| Drummoyne - Rodd Point | 18,345 | 13,021 | 71% |
| Concord - Mortlake - Cabarita | 16,864 | 12,856 | 76% |
| Neutral Bay - Kirribilli | 17,217 | 12,005 | 70% |
| Mosman - South | 14,552 | 10,119 | 70% |
| Balmain | 15,544 | 9,742 | 63% |

The parks with the most open ground in sight within 5 km (bushland reserves left out, as their trees are not in the study):

| Park | Open ground in sight | Share | From the arch |
|---|---:|---:|---:|
| Royal Botanic Garden | 23.1 ha | 85% | 1.4 km |
| Balls Head Reserve | 6.8 ha | 59% | 1.6 km |
| Domain Yurong Precinct | 6.0 ha | 63% | 1.7 km |
| The Domain | 5.1 ha | 79% | 1.8 km |
| Rozelle Parklands | 4.5 ha | 49% | 4.1 km |
| Clarkes Point Reserve | 3.7 ha | 85% | 3.7 km |
| Bicentennial Park, Glebe | 3.7 ha | 85% | 3.9 km |
| Barangaroo Reserve | 3.5 ha | 56% | 1.1 km |

## How it was made

1. **The target.** A point 134 m above mean sea level on the middle of the bridge's span, the top of the arch.
2. **The ground and the buildings.** Geoscience Australia's 5 m LiDAR bare-earth terrain, the harbour at sea level, and every building from OpenStreetMap (97,769, 74% with an estimated height) and Microsoft's footprints where OpenStreetMap has none (128,362), each standing at its mapped or estimated height.
3. **The line of sight.** Plotlay's Seen from where? on 5 m squares out to 10 km (16 million squares): from each square, an eye 1.6 m above the ground, or above the roof inside a building's outline, looks at the target, allowing for the earth's curve and the usual bending of light. A square is in sight when nothing on the ground or in the buildings stands in the way. The outlines in `in_sight.geojson` keep patches of 500 m² and more.
4. **The residents.** Each of the 13,473 mesh blocks within 10 km has its 2021 Census residents spread over its roofs (over the whole block where it has none); the share of its roofs in sight is the share of its residents counted. Added up to SA2s.
5. **The parks.** OpenStreetMap's parks, gardens, reserves and beaches, with the area of their open ground in sight.
6. **The check.** `python scripts/check.py` adds up the mesh blocks and checks every number above.

## What's here

| File | What |
|---|---|
| [`data/geometry/in_sight.geojson`](data/geometry/in_sight.geojson) | The places in sight of the arch, land and roofs (ODbL, derived from OpenStreetMap and Microsoft's footprints) |
| [`data/geometry/sa2_in_sight.geojson`](data/geometry/sa2_in_sight.geojson) | The SA2s within 10 km with their residents in sight |
| [`data/geometry/sa2.topojson`](data/geometry/sa2.topojson) | The SA2 outlines for the Power BI Shape Map, keyed by `sa2_code_2021` |
| [`data/geometry/best_spots.geojson`](data/geometry/best_spots.geojson) | The parks within 5 km with their open ground in sight |
| [`data/geometry/firing_places.geojson`](data/geometry/firing_places.geojson) | The arch and the nine barges |
| [`data/tables/mesh_blocks_in_sight.csv`](data/tables/mesh_blocks_in_sight.csv) | Each mesh block: residents, dwellings, distance, roof squares, the share in sight and the residents counted |
| [`data/tables/sa2_in_sight.csv`](data/tables/sa2_in_sight.csv) | The same by SA2 |
| [`data/tables/parks_in_sight.csv`](data/tables/parks_in_sight.csv) | Every park within 10 km with its open ground and the share in sight |
| [`powerbi/README.md`](powerbi/README.md) | Loading the SA2 table and map into Power BI, with the measures |
| [`data/tables/firing_places.csv`](data/tables/firing_places.csv) | The firing places |
| [`data/numbers.json`](data/numbers.json) | Every number on the page |

## Read it carefully

- Only the ground and the buildings can block the view. Trees, awnings, cranes, temporary stands, boats and crowds are not modelled, so a place shown in sight may have its view blocked by them on the night.
- Accuracy depends on the terrain and the building heights. 74% of the OpenStreetMap buildings have no mapped height and are estimated from their kind and size, and Microsoft's heights are estimated from imagery; either can be several metres out.
- The target is one point at the top of the arch. The shells burst higher and over the barges too, so more places see some of the show than see the arch.
- "From home" means from the top of the building. In a block of flats the residents are spread over the roof, so a share of them is counted, not the floor they live on.
- The barge positions were read off Transport for NSW's exclusion zone map for New Year's Eve 2026, to within about 30 m. On the night they may sit a little differently.
- Residents are 2021 Census usual residents. ABS counts are slightly adjusted to protect privacy.

## Sources

- Ground: © Commonwealth of Australia (Geoscience Australia), 5 m LiDAR Digital Elevation Model, CC BY 4.0, through Mapterhorn.
- Buildings: © OpenStreetMap contributors, ODbL 1.0, through Protomaps tiles; Microsoft Global ML Building Footprints, ODbL 1.0.
- Residents and areas: Australian Bureau of Statistics, 2021 Census Mesh Block Counts and ASGS Edition 3 mesh blocks and SA2s, CC BY 4.0.
- Firing positions: read from Transport for NSW's Sydney Harbour New Year's Eve 2026 event exclusion zone map, © State of New South Wales, CC BY 4.0.
- Parks and base map: © OpenStreetMap contributors, ODbL.

Independent work using open data, not endorsed by the NSW Government, the City of Sydney or the ABS. Made with [Plotlay](https://www.getplotlay.com). See NOTICE for licences.
