# hello-azure

A small learning project: a static web page hosted on Azure Static Web Apps
and deployed automatically from GitHub.

## What it does
- Serves a simple HTML page from Azure Static Web Apps (Free plan).
- Every push to `main` triggers a GitHub Actions workflow that deploys
  the site automatically (CI/CD).

## Tools
Azure Static Web Apps, GitHub, GitHub Actions.

## What I did
1. Set up an Azure subscription, a budget alert for cost control,
   and a resource group.
2. Created this repository with an `index.html` page.
3. Created a Static Web App connected to the repository; Azure added
   the deployment workflow.
4. Tested the pipeline: changed the page, pushed the change, and
   confirmed the site updated automatically.

## What I learned
- How Azure organizes resources (subscription, resource group, resource).
- How a CI/CD workflow runs from a push to a live deployment.
- How to handle a regional availability restriction when creating
  a resource.
