# Starke Plastics - Marketing Operating System

Web app (static HTML) plus Odoo 19 and n8n integrations.

## Structure
- `public/index.html` - the web app (this is what Render serves)
- `render.yaml` - Render Blueprint (static site, no build step)
- `integrations/odoo/starke_marketing` - Odoo 19 module (GCLID capture, Google Ads PO-won CSV feed)
- `integrations/n8n/starke-n8n-workflows.json` - n8n workflows (RFQ email to CRM lead, weekly post drafts)
- `docs/README-setup.md` - setup steps for the integrations

## Deploy on Render
Option 1 (Blueprint): Render dashboard > New > Blueprint > pick this repo > Apply.
Option 2 (manual): New > Static Site > pick this repo, then set
- Build Command: `echo "No build needed"`
- Publish Directory: `public`
No start command is needed for a static site.

Never commit API keys or tokens. Keep them in Render or n8n environment variables.
