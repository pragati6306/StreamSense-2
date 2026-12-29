import sys, json, zipfile, io
from pathlib import Path
import pandas as pd
sys.path.insert(0, 'code_data_model/scripts')
from data_preprocessing import SpotifyDataPreprocessor

# python build_pages.py path/to/maven.zip
with zipfile.ZipFile(sys.argv[1]) as archive:
    raw = pd.read_csv(archive.open('spotify_history.csv'))
raw['ts'] = pd.to_datetime(raw.ts).dt.strftime('%d-%m-%Y %H:%M')
df = SpotifyDataPreprocessor(io.StringIO(raw.to_csv(index=False))).run_full_preprocessing()
assert len(df) == 148078 and df.spotify_track_uri.nunique() == 16527 and df.artist_name.nunique() == 4113

def summary(d):
    def stats(key):
        return d.groupby(key).skipped.agg(['size','sum']).reset_index().values.tolist()
    return dict(plays=len(d), hours=round(d.ms_played.sum()/3600000,1), skips=int(d.skipped.sum()),
                artists=d.artist_name.nunique(), tracks=d.spotify_track_uri.nunique(),
                months=stats(d.timestamp.dt.strftime('%Y-%m')), platforms=sorted(stats('platform'),key=lambda x:-x[1]),
                hourly=stats(d.timestamp.dt.hour), artistTop=d.artist_name.value_counts().head(10).reset_index().values.tolist(),
                trackTop=d.groupby(['track_name','artist_name']).size().nlargest(10).reset_index().values.tolist())

data={'All years': summary(df)}
for year, group in df.groupby(df.timestamp.dt.year):
    data[str(year)] = summary(group)
Path('docs/data.js').write_text('const report='+json.dumps(data)+';\n', encoding='utf8')

