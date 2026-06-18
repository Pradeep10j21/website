# Start a simple static HTTP server for this project
# Tries Windows Python launcher first (`py`), then `python`, then `python3`.
Set-StrictMode -Version Latest
$cwd = Split-Path -Path $MyInvocation.MyCommand.Definition -Parent
Push-Location $cwd
try {
    $cmd = $null
    if (Get-Command py -ErrorAction SilentlyContinue) { $cmd = 'py -3 server.py' }
    elseif (Get-Command python -ErrorAction SilentlyContinue) { $cmd = 'python server.py' }
    elseif (Get-Command python3 -ErrorAction SilentlyContinue) { $cmd = 'python3 server.py' }

    if ($cmd) {
        Write-Host "Starting local preview server in $pwd on http://localhost:8000 - press Ctrl+C to stop"
        Invoke-Expression $cmd
    }
    else {
        Write-Host 'No Python executable found. Install Python or run an alternative static server (e.g. Node http-server).'
        exit 1
    }
}
finally {
    Pop-Location
}
