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
assert len(skins)==8, len(skins)
resources=ROOT/'@Resources'
theme=config(resources/'Core/ThemeMenu.inc')
menu=theme['Rainmeter']
assert menu['RightMouseUpAction']=='[!CommandMeasure MeasureThemeSelection "OpenMenu()"]'
popup=theme['MeasureThemePopup']
assert popup['FinishAction']=='[!CommandMeasure MeasureThemeSelection "SelectItem()"]'
assert theme['MeasureThemeSelection']['ScriptFile']==r'#@#Core\ThemeMenu.lua'
assert popup['Program']==r'""#@#Core\ThemeMenu.exe""'
assert popup['Parameter']=='#Palette# #Appearance# #Transparency# #BackgroundOnly# "EmberlineMenu-#CURRENTCONFIG#"'
assert popup['DynamicVariables']=='1' and popup['UpdateDivider']=='-1'
assert theme['MeasureThemeOwner']['WindowName']=='EmberlineMenu-#CURRENTCONFIG#'
assert theme['MeasureThemeWatch']['CheckMenu']=='[!UpdateMeasure MeasureThemeOwner][!CommandMeasure MeasureThemeSelection "CheckMenu()"]'
assert (resources/'Core/ThemeMenu.exe').read_bytes().startswith(b'MZ')
helper=(resources/'Core/ThemeMenu.cs').read_text(encoding='ascii')
handler=read(resources/'Core/ThemeMenu.lua')
assert config(resources/'Theme.inc')['Variables']['Transparency']=='0'
assert config(resources/'Theme.inc')['Variables']['BackgroundOnly']=='0'
assert "'!SetVariableGroup', key, value, 'Emberline'" in handler
assert "backgroundOnly and '255' or alpha(255, percent)" in handler
assert 'setShared(\'BackgroundOnly\'' in handler
choices=re.findall(r'"(\w+)"',helper.split('Choices = {')[1].split('};')[0])
assert menu['Group']=='Emberline' and menu['ContextTitle4']=='-'
palettes=('Ember','Forest','Noir')
modes=('Light','Dark','System')
assert choices==['Cancel',*palettes,*modes,*map(str,range(0,100,10)),'Refresh','Rainmeter','BackgroundOnly']
for index,choice in enumerate((*palettes,None,*modes),1):
    if not choice:
        continue
    suffix='' if index==1 else str(index)
    key='Palette' if choice in palettes else 'Appearance'
    assert f"{choice}='{key}'" in handler
    assert menu['ContextTitle'+suffix]==f'#{choice}Mark# {key} - {choice}'
    assert menu['ContextAction'+suffix]==(
        f'[!WriteKeyValue Variables {key} {choice} "#@#Theme.inc"][!RefreshGroup Emberline]')

def load_variables(path, values, selection):
    for key,value in config(path)['Variables'].items():
        if key.startswith('@Include'):
            target=re.sub(r'#(\w+)#',lambda m:values[m[1]],value[3:])
            load_variables(resources/target.replace('\\','/'),values,selection)
        else:
            values[key]=value
    if path==resources/'Theme.inc':
        values.update(selection)

for palette in palettes:
    for mode,tone in [('Dark','Light'),('Light','Dark'),('System','Light'),('System','Dark')]:
        selection=dict(Palette=palette,Appearance=mode,SystemTone=tone)
        values={}
        load_variables(resources/'Core/ThemeMenu.inc',values,selection)
        effective=tone if mode=='System' else mode
        assert values['IsLight']==str(int(effective=='Light'))
        for choice in (*palettes,*modes):
            assert values[choice+'Mark']==('●' if choice in (palette,mode) else '○')
        for color in ('Panel','Border','Text','Muted','Accent','Accent2','Track','Divider','Hot'):
            rgba=values[color].split(',')
            assert len(rgba)==4 and all(0<=int(v)<=255 for v in rgba)

for p in ROOT.rglob('*'):
    if p.suffix in {'.ini','.inc'}:
        c=config(p)
        if p.suffix=='.ini':
            shape=c['MeterBackground']['Shape']
            assert 'Fill Color #Panel#' in shape and 'Stroke Color #Border#' in shape
            assert c['Variables']['@IncludeTheme']==r'#@#Core\ThemeMenu.inc',p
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
media=read(ROOT/'NowPlaying/NowPlaying.ini')
assert 'TryTogglePlayPauseAsync()' in media and 'Measure=MediaKey' not in media
assert 'PlayerName=CAD' in media and 'PlayerType=State' in media
assert '!ActivateConfig' not in media
assert 'MouseActionCursorName=HAND' in read(ROOT/'Audio/Audio.ini')
print(f'Validated {len(skins)} skin variants, dependencies and markup.')
