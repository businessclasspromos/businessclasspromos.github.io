# Business-Class.com link-in-bio page

This repo hosts the Business-Class.com link-in-bio page on GitHub Pages:
https://businessclasspromos.github.io/

## How it works
- `promos.json` holds the page content: `page_title` (browser tab and share preview title), header text, the CTA button, social links and the promo list (newest first).
- `build.py` turns `promos.json` into `index.html`. Never edit `index.html` by hand; edit `promos.json` and run `python3 build.py`.
- Promo images live in `assets/promos/<id>.jpg`, 1200px wide, 16:9 (1200x675), JPEG quality ~84, ideally under 250 KB.
- Pushing to `main` publishes the page automatically (GitHub Pages, deploy from branch).
- Each promo shows a "New" badge for 7 days after its `added` date (worked out in the visitor's browser), so `added` must be the real publish date.
- The "See fares" button colour is picked automatically from the promo image. If it doesn't suit the banner (e.g. it misses the airline's brand colour), set `"button_color": "#rrggbb"` and `"button_text_color": "#ffffff"` on that promo. Check the colour after every new promo.
- To schedule a promo, add it now with `"publish_at": "YYYY-MM-DDTHH:MM:SS+02:00"` (Chisinau time) and set `added` to that date. It stays hidden until then and appears on its own. Remove `publish_at` any time after it has passed.
- The button says "See fares" by default. For promos that aren't flight fares (e.g. hotels), set `"button_label"` (e.g. `"Explore hotels"`).

## Adding a promo
Add an entry at the TOP of `promos[]` in `promos.json`:

```json
{
  "id": "promo-slug-from-the-url",
  "added": "YYYY-MM-DD",
  "title": "Short headline, used as the image alt text",
  "text": "Caption shown under the image, 1-3 sentences in the brand voice: emoji opener, fare 'from $X*', 'save up to 60%', routes, and the dedicated travel advisor.",
  "url": "https://www.business-class.com/promo/<slug>?utm_source=buffer&utm_medium=social&utm_campaign=<campaign_name>",
  "image": "assets/promos/<id>.jpg"
}
```

Rules:
- URL: no spaces anywhere. UTM format is `utm_source=buffer&utm_medium=social&utm_campaign=<snake_case_campaign>`.
- Prices and discounts must match the promo landing page exactly. Never invent a fare. Keep the `*` after prices.
- Don't add a promo whose URL is already on the page.
- Image: use the image given with the promo. Otherwise use the landing page's og:image. Resize or crop to 1200x675 JPEG.
- Then run `python3 build.py`, check that `index.html` lists the new promo, and commit with a message like `Add promo: <title>`.

## Removing a promo
Delete its entry from `promos.json` and its image from `assets/promos/`, then rebuild.
