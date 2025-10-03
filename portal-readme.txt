How to update download links for the public portal (no code changes required)

1) Open assets/cert-links.json
   - Replace each "url": "#" with your real sharing link (Google Drive, OneDrive, Dropbox, direct URL, etc.)
   - Keep the JSON commas and quotes intact.

2) Google Drive sharing quick steps
   - Right-click a file in Drive → Get link → Set to "Anyone with the link" (or Restricted if you manage per-user elsewhere) → Copy link.
   - Paste that link into the JSON in the correct "url" field.

3) Add more products/rows
   - Duplicate an item object in the "items" array and change label/url.
   - Or add a new column object under "columns" with its own name and items.

4) Add more units
   - Duplicate a unit object in the "units" array and edit name/address/gst/docs.

5) View the portal
   - Open portal.html in your browser (or deploy to your server). The page fetches assets/cert-links.json and renders the links automatically.

If the page appears cached, hard-refresh (Ctrl+F5). The fetch uses no-store caching to pull latest JSON.
