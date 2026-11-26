import re

with open('d:/Guster website/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Header Navigation CSS: more space from logo, smaller font size
old_nav_css = """.nav-menu {
      display: flex;
      list-style: none;
      gap: 22px;
      align-items: center;
    }
    .nav-item {
      position: relative;
    }
    .nav-item > a {
      font-size: 14.5px;
      font-weight: 700;
      color: #27272A;
      padding: 28px 4px;
      display: flex;
      align-items: center;
      gap: 5px;
      transition: color 0.15s ease;
    }"""

new_nav_css = """.logo-container {
      display: flex;
      align-items: center;
      text-decoration: none;
      margin-right: 48px; /* Extra breathing space so menu does not stick to logo */
    }
    .site-logo {
      height: 46px;
      width: auto;
      object-fit: contain;
    }
    .nav-menu {
      display: flex;
      list-style: none;
      gap: 20px; /* Refined spacing */
      align-items: center;
    }
    .nav-item {
      position: relative;
    }
    .nav-item > a {
      font-size: 13.5px; /* Smaller sleek font size */
      font-weight: 600;
      letter-spacing: 0.15px;
      color: #27272A;
      padding: 28px 4px;
      display: flex;
      align-items: center;
      gap: 4px;
      transition: color 0.15s ease;
    }"""

# Replace nav CSS
html = html.replace(old_nav_css, new_nav_css)

# 2. Update Hero Banner Image CSS: Increased height, remove buttons
old_hero_img_css = """.hero-visual-card {
      position: relative;
      background: radial-gradient(circle at center, #262626 0%, #171717 100%);
      border: 2px solid #333;
      border-radius: var(--radius-lg);
      padding: 30px;
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.8);
      width: 100%;
      text-align: center;
    }
    .hero-prod-img {
      max-height: 380px;
      width: auto;
      margin: 0 auto;
      filter: drop-shadow(0 15px 25px rgba(0,0,0,0.6));
    }"""

new_hero_img_css = """.hero-visual-card {
      position: relative;
      background: radial-gradient(circle at center, #282828 0%, #141414 100%);
      border: 1px solid #383838;
      border-radius: var(--radius-lg);
      padding: 40px 20px;
      box-shadow: 0 30px 60px -15px rgba(0, 0, 0, 0.85);
      width: 100%;
      min-height: 520px;
      display: flex;
      align-items: center;
      justify-content: center;
      text-align: center;
    }
    .hero-prod-img {
      max-height: 480px;
      height: 480px;
      width: auto;
      object-fit: contain;
      margin: 0 auto;
      filter: drop-shadow(0 25px 35px rgba(0,0,0,0.8));
      transition: transform 0.3s ease;
    }
    .hero-prod-img:hover {
      transform: scale(1.03);
    }"""

html = html.replace(old_hero_img_css, new_hero_img_css)

# Remove the hotspot badges over the hero image
old_hero_html = """      <div class="hero-visual">
        <div class="hero-visual-card">
          <!-- Real Original 60" Demo Bar Cutout from Live Site -->
          <img src="assets/60_demo_bar_live.png" alt="60-inch Gutster Flooring Demo Bar Cutout" class="hero-prod-img">
          
          <!-- Interactive Hotspot Badges -->
          <div class="hero-hotspot" style="top: 25px; left: 25px;">
            Patented Fulcrum Wheels
          </div>
          <div class="hero-hotspot" style="bottom: 30px; right: 25px;">
            Dual Nail Pullers
          </div>
        </div>
      </div>"""

new_hero_html = """      <div class="hero-visual">
        <div class="hero-visual-card">
          <!-- Real Original 60" Demo Bar Cutout - Clean, Large & Without Overlaid Buttons -->
          <img src="assets/60_demo_bar_live.png" alt="60-inch Gutster Flooring Demo Bar" class="hero-prod-img">
        </div>
      </div>"""

html = html.replace(old_hero_html, new_hero_html)

# 3. Update Video Thumbnail to high-quality rect_175 / video_thumb_hq.jpg
html = html.replace('src="assets/pp_demo_video.png"', 'src="assets/video_thumb_hq.jpg"')

# 4. Update Footer Logo to white/orange version so it is crisp and clear on dark background
html = html.replace('<img src="assets/gutster_logo_original.png" alt="Gutster Tools" class="footer-logo">',
                    '<img src="assets/gutster_logo_white.png" alt="Gutster Tools" class="footer-logo">')

# 5. Update Bottom Line text with requested links:
# "2026 [Gutster Tools](https://gutstertools.com/) - All Rights Reserved
# Scanned by [CMS Rescue Team](https://cmsrescueteam.com/), a Venture of [SNS System Inc.](https://www.snssystem.com/)"

old_footer_bar = """    <!-- Bottom Copyright Strip -->
    <div class="footer-bottom-bar">
      <div class="container">
        GUTSTER&reg; Tools &bull; Work Harder. Save Time. &bull; &copy; 2026 Gutster Tools. All Rights Reserved. &bull; Zoho Sites Compatible
      </div>
    </div>"""

new_footer_bar = """    <!-- Bottom Copyright Strip -->
    <div class="footer-bottom-bar">
      <div class="container">
        <div>2026 <a href="https://gutstertools.com/" target="_blank" rel="noopener">Gutster Tools</a> - All Rights Reserved</div>
        <div style="font-size: 12px; margin-top: 4px; opacity: 0.95;">
          Scanned by <a href="https://cmsrescueteam.com/" target="_blank" rel="noopener">CMS Rescue Team</a>, a Venture of <a href="https://www.snssystem.com/" target="_blank" rel="noopener">SNS System Inc.</a>
        </div>
      </div>
    </div>"""

html = html.replace(old_footer_bar, new_footer_bar)

# Update footer bottom bar CSS to support link underlines
old_footer_css = """.footer-bottom-bar {
      background: var(--primary);
      color: var(--white);
      padding: 16px 0;
      font-size: 13px;
      font-weight: 600;
      text-align: center;
    }"""

new_footer_css = """.footer-bottom-bar {
      background: var(--primary);
      color: var(--white);
      padding: 16px 0;
      font-size: 13px;
      font-weight: 600;
      text-align: center;
      line-height: 1.6;
    }
    .footer-bottom-bar a {
      color: var(--white);
      text-decoration: underline;
      text-underline-offset: 3px;
      transition: opacity 0.2s ease;
    }
    .footer-bottom-bar a:hover {
      opacity: 0.85;
    }"""

html = html.replace(old_footer_css, new_footer_css)

with open('d:/Guster website/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated index.html successfully!")
