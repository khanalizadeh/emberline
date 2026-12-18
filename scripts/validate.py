"""Validate Emberline's portable Rainmeter files without loading any skins."""
from pathlib import Path
import configparser
import re

ROOT=Path(__file__).resolve().parents[1]/'Emberline'

def read(p):
    b=p.read_bytes()
    assert b.startswith(b'\xff\xfe'), f'Expected UTF-16 LE BOM: {p}'
    return b.decode('utf-16')

def config(p):
    c=configparser.ConfigParser(interpolation=None, delimiters=('=',), strict=True)
    c.optionxform=str
    c.read_string(read(p))
    assert 'Variables' in c, f'Missing [Variables]: {p}'
    return c

skins=list(ROOT.rglob('*.ini'))
assert len(skins)==9, len(skins)
for p in ROOT.rglob('*'):
    if p.suffix in {'.ini','.inc'}:
        c=config(p)
        if p.suffix=='.ini':
            assert {'Rainmeter','Metadata','Variables'}.issubset(c.sections()),p
            h=int(c['Rainmeter']['SkinHeight']); w=int(c['Rainmeter']['SkinWidth'])
            assert h>0 and w>0
            for section in c.sections():
                for key,val in c[section].items():
                    if (key.startswith('@Include') or key=='ScriptFile') and val.startswith('#@#'):
                        target=ROOT/'@Resources'/val[3:].replace('\\','/')
                        assert target.is_file(),f'Missing dependency: {target}'
                    if key in ['MeasureName','MeasureName2']:
                        assert val in c, f'{p.name}: {val}'
                    if key=='Y' and val.isdigit(): assert 0<=int(val)<h,(p,section,key,val,h)
        print(f'OK {p.relative_to(ROOT)}')
    elif p.suffix=='.lua':
        read(p)
        print(f'OK {p.relative_to(ROOT)}')
assert not re.search(r'(?m)^\[(?:Measure|Meter)Drive2',read(ROOT/'StorageNetwork/SingleDrive.ini'))
assert 'timezone=auto' in read(ROOT/'Weather/Weather.ini')
assert '#SensorLogDir#' in read(ROOT/'Temperatures/Temperatures.ini')
assert 'TryTogglePlayPauseAsync()' in read(ROOT/'NowPlaying/Windows.ini')
assert 'Measure=MediaKey' not in read(ROOT/'NowPlaying/Windows.ini')
assert 'PlayerName=CAD' in read(ROOT/'NowPlaying/MusicBee.ini')
assert 'MouseActionCursorName=HAND' in read(ROOT/'Audio/Audio.ini')
print(f'Validated {len(skins)} skin variants, dependencies and markup.')
