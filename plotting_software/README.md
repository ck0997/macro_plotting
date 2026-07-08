# plotting_software

Helpers for putting per-province asset data on a map of China. Started as
the code behind the CO2 emissions maps, but none of it actually cares what
the numbers mean — capacity, demand, emissions, whatever — as long as the
CSV is shaped like `co2emissions.csv`: one row per asset/category, one
column per province.

## Quick start

```python
from plotting_software import plot_asset_map

plot_asset_map(
    "co2emissions.csv",
    output_path="co2_emissions_by_asset.png",
    title="CO2 Emissions by Asset",
    unit_label="tonnes",
)
```

`plot_asset_map` looks at how many rows (assets) are nonzero anywhere in the
table:

- **More than one** -> pie chart per province, wedges sized/colored by asset.
- **Exactly one** -> a single-color circle map, sized by that asset's value.
- **None** -> prints a message and returns `None`, nothing gets drawn.

If you already know which case you want, you can call `plot_pie_map` or
`plot_quantity_map` directly instead of going through the auto-picker.

## Files

**`io_utils.py`** — reads the CSV into a DataFrame indexed by asset name.
Pass `orient="province_rows"` if your table is transposed (provinces as
rows). `active_assets()` tells you which rows aren't all-zero, which is
what `plot_asset_map` uses to decide pie-vs-quantity.

**`geodata.py`** — loads the province boundaries (bundled GADM level-1 file
for China, `data/gadm36_CHN_1.json`). A few GADM names don't match what
shows up in the asset CSVs (e.g. "Nei Mongol" vs "Innermongolia"), so this
renames them by default. Pass `rename={}` if you don't want that, or
`map_path=` to point at different boundaries entirely.

**`maps.py`** — the actual drawing: `plot_pie_map`, `plot_quantity_map`,
and `plot_asset_map` which wraps both. Circle/wedge sizes scale with the
square root of the value so *area*, not radius, tracks the quantity. Only
handles non-negative values on purpose — a wedge or a circle can't
represent a negative amount, so negative input raises instead of quietly
drawing something wrong.

**`formatting.py`** — small number-formatting and color-assignment bits
used by the legend (rounding to 2 sig figs, picking a stable color per
category from a colormap, etc.). Not really meant to be called directly,
but nothing stops you.

## Things to know

- Province names in your data that don't match the map get printed as a
  warning and plotted as zero rather than silently dropped — usually means
  a typo or a romanization mismatch (check the warning list first before
  assuming the data's actually zero).
- `output_path=None` skips saving; pass `show=True` if you want the figure
  to pop up instead (or in addition).
- Colors for pie categories are assigned automatically from `tab20` if you
  don't pass your own `colors` dict, but they're not guaranteed stable
  across two calls with different category lists — pass explicit colors
  if you're stitching several plots together and need matching colors.
