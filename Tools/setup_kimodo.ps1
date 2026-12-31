# =====================================================================================
#  setup_kimodo.ps1  -  installs NVIDIA Kimodo (movement from a sentence)
# =====================================================================================
#  BEFORE YOU RUN ME, two things only you can do (both free):
#    1. Make an account on huggingface.co and ask for access to Meta-Llama-3-8B-Instruct.
#       Kimodo uses it to understand your sentences.
#    2. Have about 40 GB free.
#  Your graphics card has 12 GB, so the sentence reader runs on the processor instead.
#  Kimodo was made on Linux. NVIDIA says Windows "should work"; this has not been tried here.
#  Lines starting with # are notes.
# =====================================================================================
$ErrorActionPreference = "Stop"
$free = [math]::Round((Get-PSDrive C).Free / 1GB, 1)
Write-Host "Free space on C: $free GB"
if ($free -lt 40) { Write-Host "Not enough room: Kimodo needs about 40 GB. Free some space, then run me again."; exit 1 }
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) { Write-Host "Run 1_Setup_Avatar_Tools.bat first (it installs uv)."; exit 1 }
if (-not (Get-Command git -ErrorAction SilentlyContinue)) { Write-Host "Git is missing. Install it with:  winget install --id Git.Git -e"; exit 1 }
if ((Read-Host "Install Kimodo to C:\Kimodo?  (y = yes, Enter = stop)") -ne "y") { exit 0 }
New-Item -ItemType Directory -Force -Path "C:\Kimodo" | Out-Null
Set-Location "C:\Kimodo"
$ErrorActionPreference = "Continue"                              # uv prints progress as "errors"; its exit code is checked instead
function Step($what) { if ($LASTEXITCODE -ne 0) { Write-Host "FAILED at: $what. Copy the text above to Claude."; exit 1 } }
uv venv --python 3.10 env; Step "making the Python folder"
uv pip install --python env\Scripts\python.exe torch --index-url https://download.pytorch.org/whl/cu126; Step "PyTorch"
uv pip install --python env\Scripts\python.exe "kimodo @ git+https://github.com/nv-tlabs/kimodo.git"; Step "Kimodo"
[Environment]::SetEnvironmentVariable("TEXT_ENCODER_DEVICE", "cpu", "User")
$env:TEXT_ENCODER_DEVICE = "cpu"
Write-Host ""
Write-Host "Installed. Now sign in to Hugging Face yourself (never send the token to Claude):"
Write-Host "   C:\Kimodo\env\Scripts\hf.exe auth login"
Write-Host "Then try one movement. The first run downloads about 16 GB:"
Write-Host '   C:\Kimodo\env\Scripts\kimodo_gen.exe "A person sprints and leaps off a ledge." --duration 4 --bvh --output C:\Kimodo\leap'
