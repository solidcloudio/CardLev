# Azure DevOps Release configuration

The build defined in `azure-pipelines.yml` publishes one build artifact named `drop`:

- `site/` — the ready-to-deploy directory for Azure Static Web Apps
- `cardlev-site.zip` — the same content as a portable ZIP package
- `cardlev-site.zip.sha256` — checksum for the ZIP

Azure Static Web Apps deploys a directory, not a ZIP. Point the Release task at the downloaded `drop/site` directory. The ZIP is provided for storage, inspection, or a release system that extracts packages before deployment.

## Classic Release pipeline

1. Add the CardLev build pipeline as the artifact source.
2. Use a Linux agent; `AzureStaticWebApp@0` only runs on Linux.
3. Add a secret Release variable named `AZURE_STATIC_WEB_APPS_API_TOKEN` containing the deployment token from the target Static Web App.
4. Add the **Deploy Azure Static Web App** task with:

   | Input | Value |
   | --- | --- |
   | Working directory | The downloaded `drop/site` directory |
   | App location | `/` |
   | Output location | *(empty)* |
   | Skip app build | `true` |
   | Skip API build | `true` |
   | API token | `$(AZURE_STATIC_WEB_APPS_API_TOKEN)` |

The downloaded artifact path includes the artifact-source alias chosen by the Release pipeline. Browse to `drop/site` in the task picker instead of hard-coding an alias from this document.

## Equivalent YAML release step

```yaml
- task: AzureStaticWebApp@0
  displayName: Deploy CardLev
  inputs:
    workingDirectory: '$(Pipeline.Workspace)/drop/site'
    app_location: '/'
    output_location: ''
    skip_app_build: true
    skip_api_build: true
    azure_static_web_apps_api_token: '$(AZURE_STATIC_WEB_APPS_API_TOKEN)'
```

Keep the token secret and scoped to the Release pipeline. Do not place it in source control or in the build artifact.

## DNS after deployment

Add the custom domain in Azure Static Web Apps first and follow the validation records shown by Azure. Apply those records in the `cardlev.com` Azure DNS zone only after the generated `*.azurestaticapps.net` hostname serves the site correctly. Preserve unrelated DNS records.
