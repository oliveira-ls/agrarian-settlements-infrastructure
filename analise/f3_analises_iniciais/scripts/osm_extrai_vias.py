"""Extrai as vias (highway) de um recorte .osm.pbf para parquet, com as mesmas classes de f3_08."""
import sys, os
import osmium, geopandas as gpd
CLASSES = {'motorway','trunk','primary','secondary','tertiary','motorway_link','trunk_link','primary_link',
           'secondary_link','tertiary_link','unclassified','residential','living_street','track'}
arq, out = sys.argv[1:3]
cache = out + '.nos'
wkb = osmium.geom.WKBFactory(); geo, cls, ids = [], [], []
fp = osmium.FileProcessor(arq).with_locations(f'sparse_file_array,{cache}').with_filter(osmium.filter.KeyFilter('highway'))
for o in fp:
    if o.is_way() and o.tags.get('highway') in CLASSES:
        try:
            geo.append(wkb.create_linestring(o)); cls.append(o.tags.get('highway')); ids.append(o.id)
        except Exception:
            pass
if os.path.exists(cache): os.remove(cache)
g = gpd.GeoDataFrame({'way': ids, 'highway': cls}, geometry=gpd.GeoSeries.from_wkb(geo, crs=4326)).to_crs(5880)
g.to_parquet(out, index=False, write_covering_bbox=True); print(os.path.basename(arq), len(g), flush=True)
