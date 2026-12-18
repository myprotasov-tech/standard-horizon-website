// Build the existing static catalog from editor-managed data.
// This intentionally does not run in a visitor's browser: SEO content stays in HTML.
import { readFile, writeFile } from 'node:fs/promises';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const dataPath = resolve(root, 'cms/catalog.json');
const htmlPath = resolve(root, 'catalog/index.html');
const items = JSON.parse(await readFile(dataPath, 'utf8'));

if (!Array.isArray(items) || items.length === 0) {
  throw new Error('Catalog must contain at least one product');
}

const seenSlugs = new Set();
const imagePattern = /^\.\.\/assets\/products\/[A-Za-z0-9._-]+\.(png|jpg|jpeg|webp)$/;
const pagePattern = /^\.\.\/products\/[A-Za-z0-9._-]+\.html$/;
const present = (v) => typeof v === 'string' && v.trim().length > 0;
const escapeHtml = (v) => String(v).replace(/[&<>"']/g, (c) =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]
);

function validate(product, index) {
  if (!product || typeof product !== 'object') {
    throw new Error('Invalid catalog entry at index ' + index);
  }
  if (!present(product.slug) || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(product.slug)) {
    throw new Error('Invalid product slug at index ' + index);
  }
  if (seenSlugs.has(product.slug)) {
    throw new Error('Duplicate product slug: ' + product.slug);
  }
  seenSlugs.add(product.slug);
  if (!present(product.model) || !present(product.description)) {
    throw new Error('Missing product model or description: ' + product.slug);
  }
  if (!['handheld', 'fixed'].includes(product.category)) {
    throw new Error('Invalid category: ' + product.slug);
  }
  if (!imagePattern.test(product.image)) {
    throw new Error('Invalid product image path: ' + product.slug);
  }
  if (product.detailPage !== null && product.detailPage !== undefined &&
      !pagePattern.test(product.detailPage)) {
    throw new Error('Invalid detail page path: ' + product.slug);
  }
}

function render(product, index) {
  const name = escapeHtml(product.model);
  const description = escapeHtml(product.description);
  const image = escapeHtml(product.image);
  const alt = 'Standard Horizon ' + name;
  const hasPage = Boolean(product.detailPage);
  const attrs = hasPage ?
    ' role="link" tabindex="0" data-href="' + escapeHtml(product.detailPage) + '"' : '';
  const label = product.category === 'fixed' ? 'СТАЦИОНАРНАЯ' : 'ПОРТАТИВНАЯ';
  let photo;
  if (product.category === 'fixed') {
    photo = '<div class="fixed-photo-frame"><img alt="' + alt +
      '" loading="lazy" src="' + image + '" decoding="async"/></div>';
  } else if (index === 0) {
    photo = '<img alt="' + alt + '" class="product-photo" loading="eager" ' +
      'fetchpriority="high" decoding="async" src="' + image + '"/>';
  } else {
    photo = '<img alt="' + alt + '" class="product-photo" loading="lazy" src="' +
      image + '" decoding="async"/>';
  }
  return '<article class="catalog-card" data-type="' + product.category + '"' + attrs +
    '><div class="product-category">' + label + '</div>' + photo +
    '<h2>' + name + '</h2><p>' + description +
    '</p><span class="more">Подробнее о модели  →</span></article>';
}

items.forEach(validate);
const html = await readFile(htmlPath, 'utf8');
const start = '<!-- CMS:CATALOG_START -->';
const end = '<!-- CMS:CATALOG_END -->';
const a = html.indexOf(start);
const b = html.indexOf(end);
if (a === -1 || b <= a || html.indexOf(start, a + 1) !== -1 ||
    html.indexOf(end, b + 1) !== -1) {
  throw new Error('Catalog markers are missing, misplaced, or duplicated');
}
const next = html.slice(0, a + start.length) + items.map(render).join('') + html.slice(b);
if (process.argv.includes('--check')) {
  if (next !== html) {
    console.error('Catalog HTML is out of sync. Run node cms/build-catalog.mjs');
    process.exitCode = 1;
  } else {
    console.log('Catalog HTML matches ' + items.length + ' records');
  }
} else if (next !== html) {
  await writeFile(htmlPath, next, 'utf8');
  console.log('Updated catalog HTML from ' + items.length + ' records');
} else {
  console.log('No catalog changes; ' + items.length + ' records validated');
}
