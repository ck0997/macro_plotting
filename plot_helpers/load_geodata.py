"""Load and dissolve China province GeoDataFrames from gadm41 + outline GeoJSON."""

import geopandas as gpd

# Maps gadm41 NAME_1 → model province names (add entries for new spellings)
GEOJSON_RENAME = {
    'NeiMongol':     'Innermongolia',
    'NingxiaHui':    'Ningxia',
    'XinjiangUygur': 'Xinjiang',
    'Xizang':        'Tibet',
}

# Regions in gadm41 that are not modelled as provinces
EXCLUDE_REGIONS = ['HongKong', 'Macau']


def load_gdf(geojson_path, outline_path):
    """Return (gdf, outline_gdf). gdf is dissolved to 31 provinces matching model names."""
    gdf = gpd.read_file(geojson_path)
    gdf['NAME_1'] = gdf['NAME_1'].replace(GEOJSON_RENAME)
    gdf = gdf[~gdf['NAME_1'].isin(EXCLUDE_REGIONS)]
    gdf = gdf.dissolve(by='NAME_1').reset_index()  # merge duplicate polygons (Xinjiang, Tibet)
    outline = gpd.read_file(outline_path)
    return gdf, outline
