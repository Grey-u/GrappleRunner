# =====================================================================================
#  setup_avatar_tools.ps1  -  gets the tools from the "Hyperrealistic 3D" video ready
# =====================================================================================
#  The video's list: github.com/mromidev/opus-5.6-workflow
#  WHAT EACH ONE IS FOR
#    Unreal 5.8       you have it
#    Blender          you have it; this adds the link that lets Claude work in it
#    MetaHuman        the realistic person. Free. Part of Unreal, plus one big download
#    FFmpeg           joins pictures and sound into a film
#    Poly Haven and Sketchfab   websites; Claude reaches them through the Blender link
#    Kimodo           body movement. Separate file (3_Setup_Kimodo.bat): it needs about 40 GB
#  IT ASKS BEFORE EACH DOWNLOAD, and it deletes nothing.
#  Lines starting with # are notes. A report is saved in Saved\avatar\setup.txt.
# =====================================================================================
param([switch]$Yes)          # -Yes = answer yes to every install, for when Grey has asked Claude to run it
$ErrorActionPreference = "Continue"
$proj = Split-Path -Parent $PSScriptRoot
$out = Join-Path $proj "Saved\avatar"
New-Item -ItemType Directory -Force -Path $out | Out-Null
$report = Join-Path $out "setup.txt"
"Avatar tools setup, $(Get-Date)" | Set-Content $report

function Say($text) { Write-Host $text; Add-Content -Path $report -Value $text }
function Have($name) { return [bool](Get-Command $name -ErrorAction SilentlyContinue) }
function Ask($question) { if ($Yes) { Write-Host "$question  yes"; return $true }; return ((Read-Host "$question  (y = yes, Enter = skip)") -eq "y") }
function Refresh-Path { $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User") }

# ---- 0. room on the disk
$free = [math]::Round((Get-PSDrive C).Free / 1GB, 1)
Say "Free space on C: $free GB"
if ($free -lt 25) { Say "WARNING: under 25 GB free. Make room before the MetaHuman download." }

# ---- 1. FFmpeg
if (Have "ffmpeg") { Say "[ready]   FFmpeg" }
elseif (Ask "FFmpeg is missing (about 200 MB). Install it?") {
    winget install --id Gyan.FFmpeg -e --source winget
    Refresh-Path
    if (Have "ffmpeg") { Say "[ready]   FFmpeg installed" } else { Say "[check]   FFmpeg: open a new window and run me again to confirm" }
} else { Say "[skipped] FFmpeg" }

# ---- 2. the link between Claude and Blender
if (-not (Have "uvx")) {
    if (Ask "The Blender link needs a small helper called uv (about 50 MB). Install it?") { winget install --id astral-sh.uv -e --source winget; Refresh-Path }
}
if (Have "uvx") {
    if (Get-Process blender -ErrorAction SilentlyContinue) { Say "[waiting] Blender is open. Close it and run me again to add the link" }
    elseif (Ask "Add Claude's link to your newest Blender? (close Blender first)") {
        uvx mcp-for-blender install-addon
        if ($LASTEXITCODE -eq 0) { Say "[ready]   Blender link installed. In Blender: Edit, Preferences, Add-ons, tick 'MCP for Blender'. Then press N in the 3D view, open its tab, and connect." }
        else { Say "[failed]  Blender link: the installer reported a problem (see the text above)" }
    } else { Say "[skipped] Blender link" }
} else { Say "[skipped] Blender link (no uv)" }

# ---- 3. MetaHuman
$engine = "C:\Program Files\Epic Games\UE_5.8\Engine"
$mh = Join-Path $engine "Plugins\MetaHuman\MetaHumanCharacter"
if (-not (Test-Path $mh)) { Say "[missing] MetaHuman Creator plugin was not found in Unreal 5.8" }
else {
    Say "[ready]   MetaHuman Creator plugin is in Unreal 5.8"
    # switch the plugin on for this game (a copy of the project file is kept first)
    $up = Join-Path $proj "GrappleRunner.uproject"
    $json = Get-Content $up -Raw | ConvertFrom-Json
    if ($json.Plugins | Where-Object { $_.Name -eq "MetaHumanCharacter" -and $_.Enabled }) { Say "[ready]   MetaHuman Creator is switched on for the game" }
    elseif (Get-Process UnrealEditor -ErrorAction SilentlyContinue) { Say "[waiting] Close Unreal and run me again, so I can switch MetaHuman on" }
    else {
        Copy-Item $up (Join-Path $out "GrappleRunner.uproject.before_metahuman") -Force
        $json.Plugins = @($json.Plugins) + [pscustomobject]@{ Name = "MetaHumanCharacter"; Enabled = $true }
        $text = $json | ConvertTo-Json -Depth 20
        [IO.File]::WriteAllText($up, $text)                     # plain text, no hidden marker at the start
        Say "[ready]   MetaHuman Creator switched on (the old project file is kept in Saved\avatar)"
    }
    if (Test-Path (Join-Path $mh "Content\Optional\TextureSynthesis")) { Say "[ready]   MetaHuman Creator Core Data (faces, hair, skin)" }
    else {
        Say "[MISSING] MetaHuman Creator Core Data (faces, hair, skin). Only the Epic launcher can download it:"
        Say "          1. Epic Games Launcher, Unreal Engine, Library"
        Say "          2. Under 5.8 click the small arrow beside Launch, then Options"
        Say "          3. Tick 'MetaHuman Creator Core Data'. The launcher shows its size. Click Apply"
        Say "          4. When it has finished, double-click 2_Make_Avatar.bat"
        Start-Process "com.epicgames.launcher://apps" -ErrorAction SilentlyContinue
    }
}
Say ""
Say "Finished. Tell Claude 'setup done' and it will read Saved\avatar\setup.txt."
