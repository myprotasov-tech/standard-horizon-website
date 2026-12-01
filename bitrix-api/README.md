# Standard Horizon — Bitrix24 dealer form API

GitHub Pages is static. The dealer form requires a separate server-side endpoint. The example in `worker.js` is a Cloudflare Worker; do not put Bitrix24 credentials in HTML, JavaScript or this repository.

## Setup
1. Create a Bitrix24 **incoming webhook** with minimum CRM lead-create permissions, ideally for a dedicated integration user. Store its full `.../crm.lead.add.json` URL only as Worker secret `BITRIX_WEBHOOK_URL`. Never send the URL/token in chat.
2. Deploy `worker.js` as a Cloudflare Worker. Set `ALLOWED_ORIGIN` to `https://myprotasov-tech.github.io`. Set `BITRIX_SOURCE_ID` to the actual CRM source identifier (not its display name); omit to use WEB.
3. Protect the endpoint with Cloudflare WAF/rate limits and bot protection before public launch. The honeypot is not sufficient by itself.
4. Put the deployed HTTPS Worker URL into `DEALER_API_ENDPOINT` in `dealer-api.js`. Until then the form clearly reports that sending is unavailable.
5. Test a lead in CRM. Verify title, source, contact, company, city, consent, and duplicate handling. `crm.lead.add` creates a new lead and does not automatically implement the CRM-form duplicate-merge setting.
6. Publish an actual privacy policy and replace the temporary consent wording before enabling submissions.

The current site form contains one combined contact-name field; it is split into first word as NAME and remainder as LAST_NAME. City is saved in COMMENTS. If separate CRM city field is needed, configure its exact Bitrix24 field ID and adjust mapping.

Security: restrict allowed origin, limit request size, use server-side validation, rate limiting, and do not log personal data or webhook URLs. CORS is not authentication.
