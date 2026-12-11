#!/usr/bin/env python3
"""Builds index.html from promos.json. Run: python3 build.py"""
import html
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
site = json.load(open(os.path.join(ROOT, "promos.json"), encoding="utf-8"))
e = lambda s: html.escape(s, quote=True)

ICONS = {
    "Instagram": '<path fill-rule="evenodd" d="M4.5 0h7A4.5 4.5 0 0116 4.5v7a4.5 4.5 0 01-4.5 4.5h-7A4.5 4.5 0 010 11.5v-7A4.5 4.5 0 014.5 0zm0 1.5a3 3 0 00-3 3v7a3 3 0 003 3h7a3 3 0 003-3v-7a3 3 0 00-3-3h-7zM8 4a4 4 0 110 8 4 4 0 010-8zm0 1.5a2.5 2.5 0 100 5 2.5 2.5 0 000-5zm4.25-2.75a1 1 0 110 2 1 1 0 010-2z"/>',
    "Twitter": '<path d="M9.332 6.928L14.544 1h-1.235L8.783 6.147 5.17 1H1l5.466 7.784L1 15h1.235l4.78-5.436L10.83 15H15L9.332 6.928zM7.64 8.852l-.554-.775L2.68 1.91h1.897l3.556 4.977.554.775 4.622 6.47h-1.897L7.64 8.852z"/>',
    "Facebook": '<path d="M16 8.049C16 3.604 12.418 0 8 0S0 3.604 0 8.049C0 12.066 2.925 15.396 6.75 16v-5.624H4.719V8.049H6.75V6.276c0-2.018 1.194-3.132 3.022-3.132.875 0 1.79.157 1.79.157v1.981h-1.008c-.994 0-1.304.62-1.304 1.257v1.51h2.219l-.355 2.327H9.25V16c3.825-.604 6.75-3.934 6.75-7.951z"/>',
    "Threads": '<path d="M7.668.304a8.87 8.87 0 00-1.324.16c-1.687.347-2.997 1.237-3.87 2.63-.065.103-.12.196-.204.347a9.517 9.517 0 00-.242.494 8.666 8.666 0 00-.569 1.853 12.46 12.46 0 00-.044 4.275c.203 1.203.579 2.212 1.137 3.06a5.637 5.637 0 002.75 2.209c.71.27 1.49.42 2.39.46.324.015.67.008 1.05-.02 1.636-.12 2.867-.65 3.893-1.675.592-.592.986-1.267 1.177-2.023.058-.228.094-.442.116-.694.012-.147.012-.51 0-.655-.075-.848-.348-1.538-.85-2.143a4.817 4.817 0 00-.475-.476 4.76 4.76 0 00-1.088-.676l-.09-.04-.008-.125c-.066-.86-.295-1.566-.693-2.124-.543-.761-1.4-1.184-2.491-1.226-.872-.035-1.638.183-2.257.64a3.134 3.134 0 00-.364.32 3.01 3.01 0 00-.365.441l-.034.05.188.129.535.367.368.25.02.014.068-.09c.372-.497.944-.757 1.663-.757.527 0 .958.12 1.275.358.344.258.568.661.684 1.232.011.054.02.104.02.11 0 .006-.015.006-.062-.002a8.818 8.818 0 00-1.989-.07c-.72.06-1.343.264-1.845.604-.249.168-.482.39-.65.621-.23.319-.367.669-.426 1.087-.02.144-.02.503.001.65.097.707.447 1.28 1.036 1.695.568.4 1.362.604 2.147.554 1.23-.079 2.12-.637 2.656-1.667a4.830 4.830 0 00.45-1.470.616.616 0 01.014-.083c.004-.007.03.006.09.045.178.116.315.226.46.372.394.395.605.857.67 1.463a3.43 3.43 0 01-.004.57c-.08.677-.375 1.264-.894 1.78-.715.711-1.562 1.106-2.667 1.243a7.504 7.504 0 01-2.462-.093c-1.946-.423-3.181-1.707-3.7-3.843-.278-1.145-.342-2.525-.177-3.808.234-1.814.91-3.162 1.994-3.975.7-.525 1.558-.837 2.597-.946a7.4 7.4 0 011.917.052c1.409.227 2.495.868 3.236 1.91.341.478.626 1.085.818 1.737a.606.606 0 00.047.132c.01 0 1.283-.34 1.29-.344.011-.007-.112-.41-.194-.637-.619-1.712-1.723-2.954-3.235-3.639C10.395.575 9.553.378 8.548.312a13.35 13.35 0 00-.88-.008zM9.243 8.27c.266.023.54.061.742.102l.08.016c.006 0-.005.13-.023.274-.066.518-.196.945-.386 1.265-.315.53-.797.791-1.518.826-.56.027-1.071-.123-1.394-.409a1.048 1.048 0 01-.058-1.526c.125-.132.25-.22.437-.31.29-.14.657-.222 1.11-.25.187-.01.835-.004 1.01.012z"/>',
}

LINK_ATTRS = 'target="_blank" rel="noopener"'

def accent_for(image_path):
    """Pick a vivid colour from the promo image for its button, plus readable text colour."""
    from PIL import Image
    import colorsys
    im = Image.open(os.path.join(ROOT, image_path)).convert("RGB")
    im.thumbnail((120, 68))
    q = im.quantize(colors=16, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()
    best, best_score = None, -1
    for count, idx in q.getcolors():
        if count < 15:  # ignore specks
            continue
        r, g, b = pal[idx * 3: idx * 3 + 3]
        h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        if l < 0.10 or l > 0.85 or s < 0.18:
            continue
        score = (s ** 2) * (1 - abs(l - 0.45)) * (count ** 0.3)
        if score > best_score:
            best, best_score = (r, g, b), score
    if best is None:  # greyscale banner: use its darkest strong tone
        best = min((pal[i * 3: i * 3 + 3] for c, i in q.getcolors() if c >= 15), key=lambda c: sum(c))
        best = tuple(best)
    def lum(c):
        def ch(v):
            v /= 255
            return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
        return 0.2126 * ch(c[0]) + 0.7152 * ch(c[1]) + 0.0722 * ch(c[2])
    def contrast(a, b):
        la, lb = sorted([lum(a), lum(b)], reverse=True)
        return (la + 0.05) / (lb + 0.05)
    bg = best
    for _ in range(25):
        readable = max(contrast(bg, (255, 255, 255)), contrast(bg, (35, 35, 35))) >= 4.5
        stands_out = contrast(bg, (245, 245, 245)) >= 3  # visible against the grey card
        if readable and stands_out:
            break
        bg = tuple(int(v * 0.9) for v in bg)  # darken until text is readable
    text = "#ffffff" if contrast(bg, (255, 255, 255)) >= contrast(bg, (35, 35, 35)) else "#232323"
    return "#%02x%02x%02x" % bg, text


cards = []
for i, p in enumerate(site["promos"]):
    lazy = "" if i < 2 and not p.get("publish_at") else ' loading="lazy"'
    sched = f' data-publish-at="{e(p["publish_at"])}"' if p.get("publish_at") else ""
    btn_bg, btn_fg = p.get("button_color") or accent_for(p["image"])[0], None
    if p.get("button_color"):
        btn_fg = p.get("button_text_color", "#ffffff")
    else:
        btn_bg, btn_fg = accent_for(p["image"])
    cards.append(f"""      <a class="promo" href="{e(p['url'])}" data-added="{e(p['added'])}"{sched} {LINK_ATTRS}>
        <img src="{e(p['image'])}" alt="{e(p['title'])}" width="1200" height="675"{lazy}>
        <div class="body">
          <span class="badge">New</span>
          <p>{e(p['text'])}</p>
          <span class="more" style="background:{btn_bg};color:{btn_fg}">{e(p.get('button_label', 'See fares'))} &rarr;</span>
        </div>
      </a>""")

social = "\n".join(
    f'            <a href="{e(s["url"])}" {LINK_ATTRS} aria-label="{e(s["name"])}">'
    f'<svg viewBox="0 0 16 16" aria-hidden="true">{ICONS.get(s["name"], "")}</svg></a>'
    for s in site["social"]
)

base = site["site_url"]
title, tagline = e(site["title"]), e(site["tagline"])
page_title = e(site.get("page_title", site["title"]))

page = f"""<!DOCTYPE html>
<!-- Generated by build.py from promos.json. Edit promos.json, then run: python3 build.py -->
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{page_title}</title>
  <meta name="description" content="{tagline}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{page_title}">
  <meta property="og:description" content="{tagline}">
  <meta property="og:url" content="{base}">
  <meta property="og:image" content="{base}assets/og-image.png">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Business-Class.com logo with the tagline: Making business class travel accessible to all. Save up to 60%* on flights">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{page_title}">
  <meta name="twitter:image" content="{base}assets/og-image.png">
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="assets/favicon-16x16.png">
  <link rel="icon" type="image/png" sizes="192x192" href="assets/icon-192.png">
  <link rel="apple-touch-icon" sizes="180x180" href="assets/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap" rel="stylesheet">
  <style>
    html, body {{ margin: 0; min-height: 100%; background: #fff; font-family: Roboto, sans-serif; }}
    .page {{ box-sizing: border-box; padding: 16px; display: flex; flex-direction: column; align-items: center; }}
    .page > * {{ width: 100%; max-width: 640px; }}
    .stack > * {{ margin-bottom: 16px; }}
    header {{ display: flex; flex-direction: column; }}
    .cover {{ border-radius: 8px; max-width: 100%; height: 200px; object-fit: cover; }}
    .intro {{ display: flex; flex-direction: column; align-items: center; margin-top: -50px; text-align: center; }}
    .logo {{ width: 100px; height: 100px; border-radius: 100%; object-fit: cover; border: 4px solid #fff; background: #fff; }}
    h1 {{ color: #232323; margin: 12px 0; font-size: 24px; line-height: 24px; font-weight: 700; }}
    h2 {{ color: #232323; margin: 0; font-size: 16px; line-height: 24px; font-weight: 400; }}
    .cta {{ display: flex; align-items: center; justify-content: center; box-sizing: border-box; padding: 24px;
            background: #e6b333; color: #fff; border-radius: 8px; text-decoration: none; font-size: 16px; line-height: 24px; }}
    .promo {{ position: relative; display: flex; flex-direction: column; border-radius: 8px; overflow: hidden; text-decoration: none; }}
    .promo img {{ width: 100%; height: auto; display: block; }}
    .promo .body {{ padding: 16px; background: #f5f5f5; text-align: center; }}
    .promo p {{ margin: 0; color: #3d3d3d; font-size: 16px; line-height: 1.5; }}
    .more {{ display: inline-block; margin-top: 12px; padding: 8px 18px; border-radius: 999px; background: #e6b333;
             color: #232323; font-size: 14px; font-weight: 700; }}
    .promo:hover .more {{ filter: brightness(.92); }}
    .badge {{ display: none; margin-bottom: 10px; padding: 2px 8px; border: 1.5px solid #1a7f37; border-radius: 4px;
              background: transparent; color: #1a7f37; font-size: 11px; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; }}
    .promo.is-new .badge {{ display: inline-block; }}
    .promo[data-publish-at] {{ display: none; }}
    .promo[data-publish-at].is-live {{ display: flex; }}
    .social {{ display: flex; justify-content: center; flex-wrap: wrap; margin-top: 12px; }}
    .social a {{ color: #232323; padding: 6px 12px; }}
    .social svg {{ width: 26px; height: 26px; fill: currentColor; }}
  </style>
</head>
<body>
  <div class="page">
    <main class="stack">
      <header>
        <img class="cover" src="assets/header.jpg" alt="">
        <div class="intro">
          <img class="logo" src="assets/logo.jpg" alt="Business-Class.com logo" width="100" height="100">
          <h1>{title}</h1>
          <h2>{tagline}</h2>
          <nav class="social">
{social}
          </nav>
        </div>
      </header>
      <a class="cta" href="{e(site['cta']['url'])}" {LINK_ATTRS}>{e(site['cta']['label'])}</a>
{chr(10).join(cards)}
    </main>
  </div>
  <script>
    // "New" badge on promos added in the last 7 days (checked in the visitor's browser, so it expires on its own)
    // Scheduled promos stay hidden until their publish_at time
    document.querySelectorAll(".promo[data-publish-at]").forEach(function (el) {{
      if (Date.now() >= Date.parse(el.dataset.publishAt)) el.classList.add("is-live");
    }});
    document.querySelectorAll(".promo[data-added]").forEach(function (el) {{
      var added = new Date(el.dataset.added + "T00:00:00");
      if ((Date.now() - added) / 864e5 < 7) el.classList.add("is-new");
    }});
  </script>
</body>
</html>
"""

open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)
print(f"index.html built with {len(site['promos'])} promos")
