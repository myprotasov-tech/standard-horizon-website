/* Progressive Directus integration: retain approved static cards if CMS is unavailable.
   Only published items are returned by the Directus Public Policy. */
(() => {
  const endpoint = 'https://cms.standardhorizon.ru/items/products?fields=model,slug,category,description,status&limit=100';
  const cards = [...document.querySelectorAll('.catalog-card')];
  const byModel = new Map(cards.map(card => [card.querySelector('h2')?.textContent.trim().toLowerCase(), card]));
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 6000);
  fetch(endpoint, { signal: controller.signal, credentials: 'omit', headers: { Accept: 'application/json' } })
    .then(response => { if (!response.ok) throw new Error('CMS HTTP ' + response.status); return response.json(); })
    .then(payload => {
      if (!Array.isArray(payload.data)) throw new Error('Invalid CMS response');
      for (const product of payload.data) {
        if (product.status !== 'published' || typeof product.model !== 'string') continue;
        const card = byModel.get(product.model.trim().toLowerCase());
        if (!card) continue;
        const description = card.querySelector('p');
        if (description && typeof product.description === 'string' && product.description.trim()) {
          description.textContent = product.description.trim();
        }
      }
      document.documentElement.dataset.cmsCatalog = 'connected';
    })
    .catch(error => {
      // Static catalog remains usable if CMS is unavailable, blocked by CORS or times out.
      console.warn('Standard Horizon catalog: static fallback active.', error);
      document.documentElement.dataset.cmsCatalog = 'fallback';
    })
    .finally(() => clearTimeout(timeout));
})();
