# CardLev Azure deployment plan

Status: Validated

## Application

- Existing static HTML site in the repository root
- No build step, API, database, authentication, or application secrets

## Target architecture

- Azure Static Web Apps resource supplied by the release owner
- Azure DNS zone for `cardlev.com`, managed by the user
- Managed HTTPS configured after the generated Azure hostname is verified

## Azure context

- No subscription, resource group, or region is required by the build pipeline
- This repository will not provision or modify Azure resources
- The user will configure the Azure Static Web App, Release pipeline, and Azure DNS

## Build and release

- Build system: Azure DevOps YAML pipeline
- Static site source: repository root
- Production branch: `main`
- Application build: none
- Validation: check all rendered local asset references and parse `staticwebapp.config.json`
- Artifact: publish `drop/site` as the deployable directory, including `models/CardLev-H2D-111726.3mf`
- Portable package: publish `drop/cardlev-site.zip` and its SHA-256 checksum
- Release: user-managed Azure DevOps Release pipeline using `AzureStaticWebApp@0`
- Secret: Static Web Apps deployment token stored only as a secret Release variable

## Validation

- Run the repository validator in the build
- Reproduce package generation locally
- Confirm the artifact contains only deployable site files
- Release owner verifies the generated Azure hostname before changing DNS
- Release owner verifies `https://cardlev.com`, media playback, navigation, and TLS after DNS validation

## Safety and rollback

- The pipeline does not access Azure credentials or DNS
- Preserve any existing DNS records not owned by CardLev
- Store the deployment token as a masked Release secret, never in the artifact
- Roll back an application release by redeploying the previous immutable build artifact
- Roll back DNS by restoring the previous apex and `www` records

## Approved scope

- Create the Azure DevOps build pipeline and deployable static package
- Do not provision Azure infrastructure
- Do not change DNS
- Hand the artifact to a user-managed Release pipeline

## Validation proof

- `python3 scripts/validate_static_site.py` — passed; rendered page references, local assets, and Static Web Apps configuration validated
- JSON parse of `staticwebapp.config.json` — passed
- YAML parse and structural assertions for `azure-pipelines.yml` — passed
- `git diff --check` — passed
- Local reproduction of the pipeline's staging, ZIP, checksum, and archive-integrity steps — passed
- Package-content assertions — passed; deployable files included and repository/process files excluded
- `AzureStaticWebApp@0` release inputs checked against current Microsoft Learn task documentation
- Static RBAC review — not applicable; this pipeline provisions no Azure resources and assigns no roles
- Secret review — passed; the deployment token is referenced only as the secret Release variable `AZURE_STATIC_WEB_APPS_API_TOKEN`
