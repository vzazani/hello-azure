# hello-azure

A small learning project: a static web page and a Python API hosted on Azure Static Web Apps, reading its data from Azure Table Storage and deployed automatically from GitHub.

## Architecture

```mermaid
flowchart LR
  subgraph deploy["On every push to main"]
    A["GitHub repo"] --> B["GitHub Actions"] --> C["Azure Static Web Apps"]
  end
  subgraph request["When the page is opened"]
    U["Browser"] -->|"GET /api/products"| F["Azure Function (Python)"] -->|"reads"| T["Table Storage"]
  end
```

## What it does
- Serves a simple HTML page from Azure Static Web Apps (Free plan).
- The page calls `/api/products`, an HTTP-triggered Azure Function written in Python, which reads the product list from an Azure Table Storage table.
- Every push to `main` triggers a GitHub Actions workflow that deploys the page and the API (CI/CD).
- The storage connection string is kept as an application setting in Azure, not in the repository.
- Application Insights collects request data and errors from the API.

## Tools
Azure Static Web Apps, Azure Functions (Python), Azure Table Storage, Application Insights, GitHub, GitHub Actions.

## Repository structure
```
index.html                  the page
staticwebapp.config.json    API runtime setting
api/
  host.json                 Functions host configuration
  requirements.txt          Python dependencies
  products/
    function.json           trigger and bindings
    __init__.py             function code
```

## What I learned
- How Azure organizes resources (subscription, resource group, resource) and how to set a budget alert.
- How a CI/CD workflow runs from a push to a live deployment.
- How an HTTP-triggered function is wired: `function.json` defines the trigger, and the folder name becomes the route.
- How to keep secrets out of the code by using application settings.
- Troubleshooting: handling regional availability restrictions, correcting a generated workflow with an empty `api_location`, and isolating a failing deployment by returning to the last working state and re-adding changes one at a time.
- How to read requests and errors in Application Insights.

## Next steps
A containerized version with Docker, and infrastructure defined as code with Bicep.
