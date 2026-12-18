-- Run from the repository root with Lua 5.1 or later.
-- The deployed Rainmeter script is UTF-16LE with ASCII source text.
local file = assert(io.open('Emberline/@Resources/Core/Media.lua','rb'))
local bytes = file:read('*a')
file:close()
assert(bytes:sub(1,2)=='\255\254')
local source = bytes:sub(3):gsub('%z','')
assert((loadstring or load)(source, '@Media.lua'))()

local values,options,command = {},{},nil
SKIN = {}
function SKIN:GetMeasure(name)
    return {GetStringValue=function() return values[name] or '' end,
            GetValue=function() return values[name] or 0 end}
end
function SKIN:Bang(action,name,key,value)
    if action=='!SetOption' then options[name..key]=value end
    if action=='!CommandMeasure' then command=name..':'..key end
end

local function check(bee,status,expected,control,source)
    values.MeasureBeeState=bee
    values.MeasureTrack='Bee track'
    values.MeasureDuration=100
    values.MeasurePosition=30
    values.MeasureSession=status and ('Win track\tartist\talbum\t'..status..'\t10\t100\nSession=QQ==\nSource='..(source or 'Spotify')) or ''
    local progress=Update()
    assert(options.MeterModeText==expected, 'Expected '..expected..', got '..options.MeterModeText)
    command=nil
    Control('Toggle')
    assert(command==control,'Wrong control: '..tostring(command))
    if control=='MeasureTrack:PlayPause' then assert(progress==30) end
end
local win,bee='MeasureSessionControl:Run','MeasureTrack:PlayPause'
check(0,nil,'Auto',nil)
check(1,'Paused','MusicBee',bee)
check(1,'Playing','Spotify',win)
check(2,'Playing','Spotify',win)
check(2,'Paused','Spotify',win)
check(1,'Playing','MusicBee',bee)
check(2,'Paused','MusicBee',bee)
check(1,'Playing','MusicBee',bee,'MusicBee')
check(2,'Playing','MusicBee',bee,'MusicBee')
check(0,'Playing','Windows media',win,'Other')
check(0,nil,'Auto',nil)
