# Emberline

**A warm little control center for your Windows desktop.**

Emberline brings system information, music, weather and everyday controls together in a modular set of Rainmeter skins. The original amber and teal palette was made to sit over warm, atmospheric wallpapers, but the widgets work independently of any wallpaper, monitor layout or particular PC.

**v1.1.0** · Windows 11 · Rainmeter 5.0+

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/screenshots/ember-light.png">
  <img src="docs/screenshots/ember-dark.png" alt="All seven Emberline widgets in the Ember palette, arranged in three columns">
</picture>

<details>
<summary><strong>Compare Ember, Forest and Noir in light and dark mode</strong></summary>

Each screenshot uses the same sample data and layout. Select a preview to see it at full size.

| Palette | Light | Dark |
| --- | --- | --- |
| **Ember** | [![Ember light](docs/screenshots/ember-light.png)](docs/screenshots/ember-light.png) | [![Ember dark](docs/screenshots/ember-dark.png)](docs/screenshots/ember-dark.png) |
| **Forest** | [![Forest light](docs/screenshots/forest-light.png)](docs/screenshots/forest-light.png) | [![Forest dark](docs/screenshots/forest-dark.png)](docs/screenshots/forest-dark.png) |
| **Noir** | [![Noir light](docs/screenshots/noir-light.png)](docs/screenshots/noir-light.png) | [![Noir dark](docs/screenshots/noir-dark.png)](docs/screenshots/noir-dark.png) |

</details>

## What's inside

| Widget | Features |
|---|---|
| Clock | Time, date and system uptime |
| Performance | CPU, RAM, Windows GPU activity, dedicated VRAM, activity graph and top CPU process |
| Storage & network | One- or two-drive variants, disk labels, usage, free space and live network activity |
| Audio | Volume slider, mute, incremental volume controls, active output name, next output, device icon |
| Now playing | Automatic switching between MusicBee and Windows media sessions (including Spotify), with artwork, progress and player-specific controls |
| Temperatures | CPU package temperature from LibreHardwareMonitor logs; NVIDIA GPU temperature via `nvidia-smi`, or best-effort compatible GPU sensors from LHM |
| Weather | Current conditions and five-day forecast via Open-Meteo |

Three palettes are included: **Ember**, **Forest** and **Noir**. All modules are independently loadable. No custom wallpaper or proprietary artwork is distributed.

## Installation

### 1. Prerequisites

- Windows 11 and [Rainmeter 5.0 or newer](https://www.rainmeter.net/). Audio requires the native Rainmeter 5 Audio and Mouse measures. Older releases are not supported by this portable edition.
- Standard Windows fonts (Segoe UI and Segoe MDL2 Assets). PowerShell 5.1 is included in Windows and is used by the media and temperature readers.
- **Optional:** [MusicBee](https://getmusicbee.com/) for local music playback; [LibreHardwareMonitor](https://github.com/LibreHardwareMonitor/LibreHardwareMonitor) for CPU and compatible GPU temperatures; NVIDIA driver tools for NVIDIA temperatures; an internet connection for weather.

No API key, account subscription, browser extension, Python runtime or administrator rights are needed just to install the skins. The optional sensor app may need elevation to read hardware sensors. Install dependencies from their official sources.

### 2. Install Emberline

[Download the Emberline 1.1.0 installer](https://github.com/khanalizadeh/emberline/releases/download/v1.1.0/Emberline_1.1.0.rmskin)

1. If upgrading, back up your Emberline folder and save your current Rainmeter layout.
2. Double-click the downloaded .rmskin file and select **Install**. Leave **Load included skins** selected to open the Clock.
3. Right-click the Rainmeter tray icon, choose **Manage**, and expand **Emberline**. Load the widgets you want and drag them into place. Choose **SingleDrive.ini** for one drive or **StorageNetwork.ini** for two. Use **NowPlaying.ini** for both Windows media and MusicBee.
4. Save your arrangement in **Manage > Layouts**. See the settings below to customize weather, storage and sensors.

<details>
<summary>Manual installation from source</summary>


1. Download this repository or clone it (for GitHub: **Code > Download ZIP**).
2. Extract it. Copy the inner **`Emberline`** folder to `Documents\Rainmeter\Skins` (or your configured Rainmeter skin directory). If updating an existing install, back that folder up first. Keep your personal Settings.inc and Core/Location.inc. When upgrading from 1.0.0, use the new Theme.inc and palette files. Transfer any custom colors from your backup into the corresponding palette file.
3. In the system tray, right-click Rainmeter and choose **Refresh all**. Open **Manage** and expand Emberline.
4. Open each folder and load its `.ini` file. In StorageNetwork, select **SingleDrive.ini** for one drive or **StorageNetwork.ini** for two. In NowPlaying, load **NowPlaying.ini**. When upgrading, back up and remove the old Windows.ini and MusicBee.ini variants from this folder.
5. Drag the widgets wherever you want. Rainmeter's Manage panel lets you adjust coordinates or monitor assignment. You do not need an ultrawide or a second screen.
6. In **Manage > Layouts**, save a named layout, e.g. `Emberline`. Layouts record positions; they do not contain the actual skin files. Keep both your skin folder and saved layout backed up.

</details>

### 3. Configure your machine before loading the optional widgets

All paths below are relative to the installed `Emberline` skin folder. Edit `.inc` files with a Unicode-aware editor, preserve their encoding, and make sure `[Variables]` remains present. After changing them, select **Refresh all**.

| File | Settings |
|---|---|
| `@Resources/Settings.inc` | `Drive` (defaults to Windows' system drive), `Drive2` (set to an actual second fixed volume; only used in the two-drive variant), `SensorLogDir`, and `PreferSpotify` |
| `@Resources/Core/Location.inc` | `WeatherLocation`, `Latitude`, `Longitude`. London is an example, not automatic geolocation. Use city-level coordinates. Forecast timezone is selected by Open-Meteo from those coordinates. |
| `@Resources/Theme.inc` | Shared palette and appearance selections, saved automatically by the menu |

**Storage.** If the second drive is missing, choose `SingleDrive.ini` instead. To use the dual-drive version, set `Drive2=E:` (for example) to the desired fixed drive. Volume labels are read from Windows; they are not hardcoded. Click a drive name to open it in File Explorer. Default primary drive uses `[%SystemDrive]`.

**Global settings.** Right-click any Emberline widget. Checkmarks show your current selections. The following settings apply to all Emberline widgets, including those loaded later. Other Rainmeter suites are unaffected.

- **Palette** selects Ember, Forest or Noir.
- **Appearance** selects Light, Dark or System. System follows the Windows app color mode within about five seconds. The initial setting is Ember with Dark appearance.
- **Transparency** adjusts the fade in 10% steps from 0% to 90%. Check **Background only** at the top of this submenu to fade just the panel and its border. Text, icons and controls stay at full opacity. Uncheck it to fade the entire widget at the same percentage. Choose 0% to restore the palette's original opacity. Transparency changes take effect without reloading the widgets.

**Refresh widget** reloads only the widget you clicked. **Rainmeter** opens its original context menu. Ctrl+right-click also opens the original menu, where **Custom skin actions** provides alternate palette and appearance controls.

If the custom menu fails to open within one second, Emberline requests Rainmeter's original menu.

The popup uses a small local Windows helper, `@Resources/Core/ThemeMenu.exe`, which exits when the menu closes. Its C# source is beside it. To rebuild with the Windows .NET Framework compiler, run `./scripts/build-menu.ps1` in PowerShell from the repository root.

To customize fonts or RGBA colors, edit the palette file in `@Resources/Themes/` for dark mode or `@Resources/Themes/Light/` for light mode. Keep the menu marker and refresh the skins after manual edits.

**Now playing.** Start playback in MusicBee or a Windows media app. The upper-right label identifies the source. When both are playing, the most recently detected start wins. MusicBee wins a simultaneous start. If both are paused, the widget keeps the last player available for resume. Windows sessions are checked every three seconds.

**Windows media and Spotify.** Playing sessions take priority over paused ones. Set `PreferSpotify=1` to favor Spotify among active Windows players. Controls target the displayed app only when its session is unique. Spotify window titles can supply display-only metadata if media integration is unavailable.

**MusicBee.** Enable **Edit > Preferences > Plugins > CD Art Display** and restart MusicBee. This supplies artwork, progress and dedicated controls. When MusicBee also appears as a Windows session, the widget favors its direct connection.

**Audio.** Drag the slider or use the buttons. The current output name updates from Rainmeter's Audio measure. `Next device` cycles through available Windows playback outputs. Disable unused outputs only if desired using Windows Sound settings (do not disable an output you still use). Headphone icons are inferred from English words in device names, so generic icons can appear for differently named devices.

**Temperatures.** Download LibreHardwareMonitor, extract it to a permanent folder (for example `%ProgramFiles%\LibreHardwareMonitor`) and start it. The portable ZIP is not an installer. Use the supported build for your installed .NET runtime. In LHM, enable **Options > Log Sensors** and choose a log interval around 10-15 seconds; enable its startup/minimize options if you want continuous monitoring. Set `SensorLogDir` to the directory containing actual `LibreHardwareMonitorLog-*.csv` files, not just the executable if logs are elsewhere. Use an absolute path without surrounding quotes (avoid single quotes in the folder name; the inline PowerShell reader takes a quoted path). CPU package / AMD Tctl/Tdie readings are preferred. The NVIDIA driver tool `nvidia-smi.exe`, if present on PATH, provides GPU temperature; otherwise the widget tries compatible core temperature entries in current LHM logs. Hardware support varies; unavailable sensors display `--` rather than invented temperatures. The widget expects LHM's standard two-row CSV headers and fresh logs, as used in LHM 0.9.6. CSV logging accumulates files; occasionally check log storage and remove only old logs you no longer need.

**Weather.** Configure your desired city and coordinates, then load the widget. Open-Meteo needs internet access and receives those city-level coordinates. `Refresh` requests a new forecast; otherwise it fetches approximately every 30 minutes. Forecasts are Celsius, km/h and local to the configured city.

### 4. Check and troubleshoot

- **Blank widgets:** use Rainmeter 5.0+, ensure `@Resources` is inside the `Emberline` folder, and preserve the `[Variables]` headers and Unicode encoding. Refresh all, then check Rainmeter's log for errors.
- **No media data:** complete the MusicBee CAD setup or enable Windows media integration in the player. When both players are open, controls are session-specific; no global media-key fallback is sent. If multiple sessions have the same app identity, no command is issued rather than targeting the wrong one.
- **CPU/GPU temperature missing:** confirm that LHM is running, logs are updating, and the configured directory is correct. If your GPU is not supported by LHM or NVIDIA tools, its temperature will be unavailable. GPU activity and VRAM use Windows performance counters and may also vary by driver.
- **Storage empty/missing:** verify drive letters or switch to the one-drive variant. The widgets are metric-only; they do not delete, move or modify your files.
- **No artwork:** some players do not publish artwork through Windows media sessions. Existing metadata can still be displayed.
- **Backup:** store the installed skin folder with your personal settings privately, plus your Rainmeter layout. Never publish your own weather coordinates, logs, cached artwork, other app data, or display configuration unintentionally.

## Source and design

```
Emberline/
  @Resources/             shared colors, settings, Lua and palettes
  Audio/                  native Rainmeter 5 audio controls
  Clock/
  NowPlaying/             unified MusicBee and Windows media widget
  Performance/
  StorageNetwork/         single- and dual-drive variants
  Temperatures/
  Weather/
```

The deployed `.ini`, `.inc` and `.lua` files are intentionally **UTF-16 LE with BOM** for Rainmeter compatibility. Edit with a Unicode-aware editor; `.gitattributes` preserves bytes on checkout. A number of media and hardware data readers use local PowerShell through Rainmeter; no remote script is downloaded or run. The media reader keeps a small artwork cache in `%LOCALAPPDATA%\Emberline\Covers`. No credentials or music collection are included. The weather widget uses the [Open-Meteo API](https://open-meteo.com/).

For developers, `python scripts/validate.py` validates the source structure and config references without needing Rainmeter (Python is optional and not needed for installation). See [CHANGELOG.md](CHANGELOG.md) for changes. The source was validated statically and against a synthetic temperature fixture; they have not been tested end-to-end on every Windows hardware/player configuration.

## Roadmap

- The Curiosity Cabinet: sourced historical trivia and On This Day.
- A Steam library explorer and random game picker.
- Audio spectrum and music library statistics.

## License

MIT. See [LICENSE](LICENSE). Rainmeter, MusicBee, LibreHardwareMonitor, and Open-Meteo are separate third-party projects; their own licenses and terms apply.

Made for a desktop that feels like home. 🧡
