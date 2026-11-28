[CmdletBinding()]
param(
    [string]$BaseUrl = "http://127.0.0.1:8088",
    [string]$Database = "esix_smart_business",
    [string]$DatabaseUser = "esix_app"
)

$ErrorActionPreference = "Stop"

docker compose up -d --wait

$health = Invoke-RestMethod -Uri "$BaseUrl/api/v1/health/"
$ready = Invoke-RestMethod -Uri "$BaseUrl/api/v1/ready/"
$frontend = Invoke-WebRequest -UseBasicParsing -Uri "$BaseUrl/"
$marker = [guid]::NewGuid().ToString()
$createSql = "CREATE TABLE IF NOT EXISTS foundation_persistence_probe (marker uuid PRIMARY KEY, created_at timestamptz NOT NULL DEFAULT now()); INSERT INTO foundation_persistence_probe (marker) VALUES ('$marker');"
docker compose exec -T postgres psql -v ON_ERROR_STOP=1 -U $DatabaseUser -d $Database -c $createSql
if ($LASTEXITCODE -ne 0) { throw "Unable to write the PostgreSQL persistence marker." }

docker compose restart postgres
docker compose up -d --wait

$persistedMarker = (docker compose exec -T postgres psql -v ON_ERROR_STOP=1 -U $DatabaseUser -d $Database -tAc "SELECT marker::text FROM foundation_persistence_probe WHERE marker = '$marker'").Trim()

if ($health.status -ne "ok") { throw "Health endpoint failed." }
if ($ready.status -ne "ready") { throw "Readiness endpoint failed." }
if ($frontend.StatusCode -ne 200) { throw "Frontend request failed." }
if ($persistedMarker -ne $marker) { throw "PostgreSQL persistence check failed." }

docker compose exec -T postgres psql -v ON_ERROR_STOP=1 -U $DatabaseUser -d $Database -c "DROP TABLE foundation_persistence_probe;"
if ($LASTEXITCODE -ne 0) { throw "Unable to clean up the PostgreSQL persistence probe." }

[pscustomobject]@{
    health = $health.status
    readiness = $ready.status
    frontend = $frontend.StatusCode
    marker_written = $marker
    marker_read_after_restart = $persistedMarker
    persistence = "ok"
} | ConvertTo-Json
