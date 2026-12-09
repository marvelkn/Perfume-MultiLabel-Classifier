$ErrorActionPreference = 'Stop'
$source = [IO.Path]::GetFullPath('C:\Users\ACER\Documents\ChatGPT\Project Skripsi\output\simulasi_sidang_20261117')
$qa = [IO.Path]::GetFullPath('C:\Users\ACER\Documents\ChatGPT\Project Skripsi\output\simulasi_pdf_qa_20261117')
$project = [IO.Path]::GetFullPath('C:\Users\ACER\Documents\Marvel\Skripsi\Project Skripsi\Perfume-MultiLabel-Classifier')
$destination = [IO.Path]::GetFullPath((Join-Path $project 'KODE_ML\07_Simulasi_Sidang_20261117'))
$allowedOutput = [IO.Path]::GetFullPath('C:\Users\ACER\Documents\ChatGPT\Project Skripsi\output') + '\'
if (-not $source.StartsWith($allowedOutput) -or -not $qa.StartsWith($allowedOutput)) { throw 'Source outside intended output directory' }
if (-not $destination.StartsWith($project + '\')) { throw 'Destination outside intended project' }
if (Test-Path -LiteralPath $destination) { throw 'Destination already exists; refusing to overwrite' }
if (-not (Test-Path -LiteralPath (Join-Path $source 'pdf\Panduan_Sidang_Lengkap.pdf'))) { throw 'PDF missing' }
$layout = Get-Content -LiteralPath (Join-Path $qa 'layout_checks.json') -Raw | ConvertFrom-Json
foreach ($item in $layout) { if ($item.out_of_bounds_chars.Count -ne 0) { throw 'PDF layout check failed' } }
Move-Item -LiteralPath $qa -Destination (Join-Path $source 'build\pdf_conversion')
$manifest = @(Get-ChildItem -LiteralPath $source -Recurse -File | ForEach-Object {
    [PSCustomObject]@{ path = $_.FullName.Substring($source.Length + 1); bytes = $_.Length; sha256 = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash }
})
Move-Item -LiteralPath $source -Destination $destination
foreach ($entry in $manifest) {
    $target = Join-Path $destination $entry.path
    if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash -ne $entry.sha256) { throw "Hash mismatch: $target" }
}
if (Test-Path -LiteralPath $source) { throw 'Old folder still exists' }
[PSCustomObject]@{ source=$source; destination=$destination; verified_files=$manifest.Count; files=$manifest } | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $destination 'build\relocation-manifest.json') -Encoding utf8
Write-Output "Moved and verified $($manifest.Count) files: $destination"
Get-ChildItem -LiteralPath (Join-Path $destination 'pdf') | Select-Object Name,Length
