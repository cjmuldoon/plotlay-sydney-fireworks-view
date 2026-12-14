# Residents in sight of the arch in Power BI

One table and one map file:

- `data/tables/sa2_in_sight.csv`: one row per SA2 within 10 km of the arch (87): `sa2_code_2021`, `name`, `residents_within_10km` (2021 Census, the part of the SA2 within 10 km), `in_sight` (the residents under a rooftop with a clear line of sight to the top of the arch) and `in_sight_pct`.
- `data/geometry/sa2.topojson`: the same SA2s for the Shape Map, keyed by `sa2_code_2021`.

## Load it

1. **Get data, Text/CSV**, pick `data/tables/sa2_in_sight.csv` (or **Get data, Web** with `https://raw.githubusercontent.com/cjmuldoon/plotlay-sydney-fireworks-view/main/data/tables/sa2_in_sight.csv`). In Power Query set `sa2_code_2021` to Text and `residents_within_10km` and `in_sight` to Whole number.
2. Add a **Shape Map** visual. In **Format visual, Visual, Map settings**, set **Map type** to **Custom map** and add `data/geometry/sa2.topojson`. Put `sa2_code_2021` in Location and the share measure below in Color saturation.

## Measures

A share must be worked out from the residents, never averaged across SA2s:

```
Residents = SUM ( sa2_in_sight[residents_within_10km] )
Residents in sight = SUM ( sa2_in_sight[in_sight] )
Share in sight = DIVIDE ( [Residents in sight], [Residents] )
```

With no filter, `Residents` reads 1,050,999, `Residents in sight` 285,102 and `Share in sight` 27.1%.

## The places in sight

`data/geometry/in_sight.geojson` has the land with a clear line of sight to the top of the arch, for the **Azure Maps** visual or any GIS. It is derived from OpenStreetMap buildings and shared under the ODbL (see `LICENSE-DATA`).
