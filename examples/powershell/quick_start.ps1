# Multilogin X — Quick environment setup (PowerShell)
# Save 50%: SAAS50 (browser) or MIN50 (minutes) — https://multilogin.com
# More scripts: https://t.me/Multilogin_Scripts_Bot

param(
    [string]$Email,
    [string]$Password,
    [string]$FolderId,
    [string]$ProfileId
)

if ($Email)     { $env:MLX_EMAIL = $Email }
if ($Password)  { $env:MLX_PASSWORD = $Password }
if ($FolderId)  { $env:MLX_FOLDER_ID = $FolderId }
if ($ProfileId) { $env:MLX_PROFILE_ID = $ProfileId }

Write-Output "MLX_EMAIL      = $(if ($env:MLX_EMAIL) { 'set' } else { 'missing' })"
Write-Output "MLX_PASSWORD   = $(if ($env:MLX_PASSWORD) { 'set' } else { 'missing' })"
Write-Output "MLX_FOLDER_ID  = $(if ($env:MLX_FOLDER_ID) { 'set' } else { 'missing' })"
Write-Output "MLX_PROFILE_ID = $(if ($env:MLX_PROFILE_ID) { 'set' } else { 'missing' })"
Write-Output ""
Write-Output "Run examples from examples/python or examples/javascript"
