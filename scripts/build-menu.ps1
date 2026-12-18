$ErrorActionPreference = 'Stop'
$core = Join-Path $PSScriptRoot '..\Emberline\@Resources\Core'
$compiler = Join-Path $env:windir 'Microsoft.NET\Framework\v4.0.30319\csc.exe'
& $compiler /nologo /optimize+ /target:exe /platform:anycpu "/out:$core\ThemeMenu.exe" "$core\ThemeMenu.cs"
if ($LASTEXITCODE) { throw 'Menu compilation failed' }
