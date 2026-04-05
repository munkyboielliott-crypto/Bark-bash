# Bark Bash Windows Launcher
Write-Host "Bark Bash CLI Active (Windows)"

# Detect Python
if (Get-Command python3 -ErrorAction SilentlyContinue) {
    $PYTHON = "python3"
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $PYTHON = "python"
} else {
    Write-Host "Python is required!"
    exit
}

# Interactive loop
while ($true) {
    $input = Read-Host "bark"
    if ($input -eq "exit") { break }
    & $PYTHON bark.py $input
}
