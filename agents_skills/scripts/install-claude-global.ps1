#Requires -Version 5.1
[CmdletBinding()]
param([switch]$DryRun)

$ErrorActionPreference = 'Stop'
$installer = Join-Path -Path $PSScriptRoot -ChildPath 'install.py'
$arguments = @('-I', $installer, '--agent', 'claude')
if ($DryRun) { $arguments += '--dry-run' }

if (Get-Command -Name py -CommandType Application -ErrorAction SilentlyContinue) {
    & py -3 @arguments
} elseif (Get-Command -Name python -CommandType Application -ErrorAction SilentlyContinue) {
    & python @arguments
} else {
    throw 'Python 3.10+ required.'
}
if ($LASTEXITCODE -ne 0) { throw "Installer stopped (exit $LASTEXITCODE)." }
