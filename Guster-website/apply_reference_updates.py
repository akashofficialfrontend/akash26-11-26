import re

with open('d:/Guster website/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update CSS for Hero Visual to use the new action photo container & tag bar
old_hero_visual_css = """.hero-visual {
      position: relative;
      display: flex;
      justify-content: center;
      align-items: center;
    }
    .hero-visual-card {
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

new_hero_visual_css = """.hero-visual {
      position: relative;
      display: flex;
      justify-content: center;
      align-items: center;
    }
    .hero-action-container {
      position: relative;
      width: 100%;
      border-radius: var(--radius-lg);
      overflow: hidden;
      box-shadow: 0 25px 50px -10px rgba(0, 0, 0, 0.85);
      border: 2px solid #333;
      background: #1A1A1A;
    }
    .hero-action-photo {
      width: 100%;
      height: 460px;
      object-fit: cover;
      display: block;
      transition: transform 0.4s ease;
    }
    .hero-action-container:hover .hero-action-photo {
      transform: scale(1.03);
    }
    .hero-photo-tag-bar {
      position: absolute;
      bottom: 0;
      left: 0;
      right: 0;
      background: linear-gradient(transparent, rgba(14, 14, 14, 0.95) 45%);
      padding: 30px 22px 16px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      color: var(--white);
      font-size: 14px;
      font-weight: 700;
    }
    .hero-photo-tag-bar span {
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .hero-photo-tag-bar span::before {
      content: '';
      width: 8px;
      height: 8px;
      background: var(--primary);
      border-radius: 50%;
    }
    .hero-photo-link {
      color: var(--primary);
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-size: 13px;
      font-weight: 700;
      transition: transform 0.2s;
    }
    .hero-photo-link:hover {
      transform: translateX(4px);
    }"""

html = html.replace(old_hero_visual_css, new_hero_visual_css)

# Update the HTML for the Hero visual
old_hero_visual_html = """      <div class="hero-visual">
        <div class="hero-visual-card">
          <!-- Real Original 60" Demo Bar Cutout - Clean, Large & Without Overlaid Buttons -->
          <img src="assets/60_demo_bar_live.png" alt="60-inch Gutster Flooring Demo Bar" class="hero-prod-img">
        </div>
      </div>"""

new_hero_visual_html = """      <div class="hero-visual">
        <div class="hero-action-container">
          <!-- Real High-Impact Jobsite Photo from Live Site Matching Reference -->
          <img src="assets/hero_banner_action.jpg" alt="Contractor using 60-inch Gutster Flooring Demo Bar on Jobsite" class="hero-action-photo">
          <div class="hero-photo-tag-bar">
            <span>60″ Gutster Flooring Demo Bar</span>
            <a href="Gutster_Product_Detail_Page_Layout.png" target="_blank" class="hero-photo-link">View Tool Specs &rarr;</a>
          </div>
        </div>
      </div>"""

html = html.replace(old_hero_visual_html, new_hero_visual_html)

# 2. Update CSS for "What Are You Trying to Do?" section to match the 3-column x 2-row White Card design from the reference image
old_what_doing_css = """/* 2. "What Are You Trying to Do?" Section (Checklist Item 2: All 6 Categories) */
    .what-doing-grid {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 18px;
    }
    .project-card {
      background: var(--white);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      overflow: hidden;
      display: flex;
      flex-direction: column;
      transition: all 0.25s ease;
      text-decoration: none;
    }
    .project-card:hover {
      transform: translateY(-5px);
      box-shadow: var(--shadow-lg);
      border-color: var(--primary);
    }
    .project-card-img-box {
      width: 100%;
      height: 150px;
      background: #1A1A1A;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 12px;
      overflow: hidden;
    }
    .project-card-img-box img {
      max-height: 100%;
      object-fit: cover;
      transition: transform 0.3s ease;
    }
    .project-card:hover .project-card-img-box img {
      transform: scale(1.08);
    }
    .project-card-body {
      padding: 16px 12px;
      background: #181818;
      color: var(--white);
      text-align: center;
      flex-grow: 1;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }
    .project-card-title {
      font-size: 15px;
      font-weight: 700;
      color: var(--white);
      margin-bottom: 4px;
    }
    .project-card-sub {
      font-size: 11.5px;
      color: #9CA3AF;
      margin-bottom: 12px;
    }
    .project-card-link {
      font-size: 12px;
      font-weight: 700;
      color: var(--primary);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 4px;
    }"""

new_what_doing_css = """/* 2. "What Are You Trying to Do?" Section (3 Columns x 2 Rows Matching Reference) */
    .what-doing-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 26px;
    }
    .task-card {
      background: var(--white);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      overflow: hidden;
      display: flex;
      flex-direction: column;
      transition: all 0.25s ease;
      text-decoration: none;
      box-shadow: var(--shadow-sm);
    }
    .task-card:hover {
      transform: translateY(-4px);
      box-shadow: 0 12px 28px rgba(0,0,0,0.1);
      border-color: var(--primary);
    }
    .task-card-img-box {
      width: 100%;
      height: 180px;
      background: #F3F4F6;
      overflow: hidden;
      position: relative;
    }
    .task-card-img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
      transition: transform 0.35s ease;
    }
    .task-card:hover .task-card-img {
      transform: scale(1.05);
    }
    .task-card-body {
      padding: 20px 22px;
      background: var(--white);
      display: flex;
      flex-direction: column;
      flex-grow: 1;
    }
    .task-card-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 6px;
    }
    .task-card-title {
      font-size: 17.5px;
      font-weight: 800;
      color: var(--text-dark);
      transition: color 0.15s ease;
    }
    .task-card:hover .task-card-title {
      color: var(--primary);
    }
    .task-card-arrow {
      font-size: 18px;
      font-weight: 700;
      color: #9CA3AF;
      transition: all 0.2s ease;
    }
    .task-card:hover .task-card-arrow {
      color: var(--primary);
      transform: translateX(4px);
    }
    .task-card-desc {
      font-size: 13.5px;
      color: var(--text-muted);
      line-height: 1.5;
    }"""

html = html.replace(old_what_doing_css, new_what_doing_css)

# Update HTML for "What Are You Trying to Do?" section
old_what_doing_html = """  <!-- 2. "What Are You Trying to Do?" (Checklist Item 2: All 6 Categories with Real Live Site Images) -->
  <section class="section section-light" id="what-doing">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Application-Based Categories</span>
        <h2 class="section-title">What Are You Trying to Do?</h2>
        <p class="section-desc">Select your tear-out project to discover the specific Gutster tool engineered to save you hours of physical labor.</p>
      </div>

      <div class="what-doing-grid">
        <!-- 1: Remove Flooring -->
        <a href="#featured-products" class="project-card">
          <div class="project-card-img-box">
            <img src="assets/60_demo_bar_live.png" alt="Remove Flooring">
          </div>
          <div class="project-card-body">
            <div>
              <h3 class="project-card-title">Remove Flooring</h3>
              <p class="project-card-sub">Hardwood, tile, glued subfloor</p>
            </div>
            <span class="project-card-link">View 60" &amp; 48" Bars &rarr;</span>
          </div>
        </a>

        <!-- 2: Remove Decking -->
        <a href="#featured-products" class="project-card">
          <div class="project-card-img-box">
            <img src="assets/duckbill_live.jpg" alt="Remove Decking">
          </div>
          <div class="project-card-body">
            <div>
              <h3 class="project-card-title">Remove Decking</h3>
              <p class="project-card-sub">Deck planks, cedar, composite</p>
            </div>
            <span class="project-card-link">View Duckbill &rarr;</span>
          </div>
        </a>

        <!-- 3: Remove Drywall / Ceilings -->
        <a href="#comparison-bars" class="project-card">
          <div class="project-card-img-box">
            <img src="assets/48_wall_ceiling_live.jpg" alt="Remove Drywall & Ceilings">
          </div>
          <div class="project-card-body">
            <div>
              <h3 class="project-card-title">Remove Drywall</h3>
              <p class="project-card-sub">Wallboard, lathe, ceilings</p>
            </div>
            <span class="project-card-link">View 48" Wall Bar &rarr;</span>
          </div>
        </a>

        <!-- 4: Remove Staples & Nails -->
        <a href="#featured-products" class="project-card">
          <div class="project-card-img-box">
            <img src="assets/trex_15_live.jpg" alt="Remove Staples & Nails">
          </div>
          <div class="project-card-body">
            <div>
              <h3 class="project-card-title">Remove Staples</h3>
              <p class="project-card-sub">Subfloor staples &amp; ring-shank nails</p>
            </div>
            <span class="project-card-link">View T-Rex Ripper &rarr;</span>
          </div>
        </a>

        <!-- 5: Protect Surfaces -->
        <a href="#surface-protection" class="project-card">
          <div class="project-card-img-box">
            <img src="assets/breathetect_live.jpg" alt="Protect Surfaces">
          </div>
          <div class="project-card-body">
            <div>
              <h3 class="project-card-title">Protect Floors</h3>
              <p class="project-card-sub">Hardwood, tile, stairs, carpets</p>
            </div>
            <span class="project-card-link">View BreatheTect &rarr;</span>
          </div>
        </a>

        <!-- 6: Protect Concrete -->
        <a href="#surface-protection" class="project-card">
          <div class="project-card-img-box">
            <img src="assets/bengal_board_live.jpg" alt="Protect Concrete">
          </div>
          <div class="project-card-body">
            <div>
              <h3 class="project-card-title">Protect Concrete</h3>
              <p class="project-card-sub">Green &amp; cured concrete surfaces</p>
            </div>
            <span class="project-card-link">View Bengal Board &rarr;</span>
          </div>
        </a>
      </div>
    </div>
  </section>"""

new_what_doing_html = """  <!-- 2. "What are you trying to do?" Section (3 Columns x 2 Rows Matching Reference Image) -->
  <section class="section section-light" id="what-doing">
    <div class="container">
      <div class="section-header">
        <span class="section-tag">Start With Your Task</span>
        <h2 class="section-title">What are you trying to do?</h2>
        <p class="section-desc">Choose a task to see which Gutster tools get it done fastest and with the least effort.</p>
      </div>

      <div class="what-doing-grid">
        <!-- Card 1: Remove Flooring -->
        <a href="#featured-products" class="task-card">
          <div class="task-card-img-box">
            <img src="assets/card_flooring.jpg" alt="Remove Flooring with Gutster Demo Bar" class="task-card-img">
          </div>
          <div class="task-card-body">
            <div class="task-card-header">
              <h3 class="task-card-title">Remove Flooring</h3>
              <span class="task-card-arrow">&rarr;</span>
            </div>
            <p class="task-card-desc">Lift hardwood, tile, and glued subfloor with upright rolling leverage.</p>
          </div>
        </a>

        <!-- Card 2: Remove Decking -->
        <a href="#featured-products" class="task-card">
          <div class="task-card-img-box">
            <img src="assets/card_decking.jpg" alt="Remove Decking with Duckbill Deck Wrecker" class="task-card-img">
          </div>
          <div class="task-card-body">
            <div class="task-card-header">
              <h3 class="task-card-title">Remove Decking</h3>
              <span class="task-card-arrow">&rarr;</span>
            </div>
            <p class="task-card-desc">Strip wood &amp; composite deck planks in seconds with zero joist damage.</p>
          </div>
        </a>

        <!-- Card 3: Remove Drywall & Ceilings -->
        <a href="#comparison-bars" class="task-card">
          <div class="task-card-img-box">
            <img src="assets/card_drywall.jpg" alt="Remove Drywall & Ceilings with Gutster Wall Bar" class="task-card-img">
          </div>
          <div class="task-card-body">
            <div class="task-card-header">
              <h3 class="task-card-title">Remove Drywall &amp; Ceilings</h3>
              <span class="task-card-arrow">&rarr;</span>
            </div>
            <p class="task-card-desc">Tear down wallboard, lathe and plaster, and ceilings from the floor.</p>
          </div>
        </a>

        <!-- Card 4: Remove Staples & Nails -->
        <a href="#featured-products" class="task-card">
          <div class="task-card-img-box">
            <img src="assets/card_staples.jpg" alt="Remove Staples and Nails with T-Rex Ripper" class="task-card-img">
          </div>
          <div class="task-card-body">
            <div class="task-card-header">
              <h3 class="task-card-title">Remove Staples &amp; Nails</h3>
              <span class="task-card-arrow">&rarr;</span>
            </div>
            <p class="task-card-desc">Dig out buried ring-shank nails and stubborn floor staples cleanly.</p>
          </div>
        </a>

        <!-- Card 5: Protect Floors -->
        <a href="#surface-protection" class="task-card">
          <div class="task-card-img-box">
            <img src="assets/card_protect_floors.jpg" alt="Protect Floors with BreatheTect" class="task-card-img">
          </div>
          <div class="task-card-body">
            <div class="task-card-header">
              <h3 class="task-card-title">Protect Floors</h3>
              <span class="task-card-arrow">&rarr;</span>
            </div>
            <p class="task-card-desc">Vapor-permeable curing protection for newly finished wood &amp; tile.</p>
          </div>
        </a>

        <!-- Card 6: Protect Concrete -->
        <a href="#surface-protection" class="task-card">
          <div class="task-card-img-box">
            <img src="assets/card_protect_concrete.jpg" alt="Protect Concrete with Bengal Board" class="task-card-img">
          </div>
          <div class="task-card-body">
            <div class="task-card-header">
              <h3 class="task-card-title">Protect Concrete</h3>
              <span class="task-card-arrow">&rarr;</span>
            </div>
            <p class="task-card-desc">Heavy-duty spill barrier for cured concrete, stone, and commercial jobsites.</p>
          </div>
        </a>
      </div>
    </div>
  </section>"""

html = html.replace(old_what_doing_html, new_what_doing_html)

# Also update responsive CSS for what-doing-grid:
old_resp_css = """@media (max-width: 1024px) {
      .hero-grid { grid-template-columns: 1fr; }
      .what-doing-grid { grid-template-columns: repeat(3, 1fr); }"""

new_resp_css = """@media (max-width: 1024px) {
      .hero-grid { grid-template-columns: 1fr; }
      .what-doing-grid { grid-template-columns: repeat(2, 1fr); }"""

html = html.replace(old_resp_css, new_resp_css)

old_mobile_css = """@media (max-width: 768px) {
      .top-bar-inner { flex-direction: column; gap: 6px; text-align: center; }
      .nav-menu { display: none; }
      .mobile-menu-btn { display: block; }
      .hero-title { font-size: 40px; }
      .value-grid { grid-template-columns: 1fr; }
      .what-doing-grid { grid-template-columns: repeat(2, 1fr); }"""

new_mobile_css = """@media (max-width: 768px) {
      .top-bar-inner { flex-direction: column; gap: 6px; text-align: center; }
      .nav-menu { display: none; }
      .mobile-menu-btn { display: block; }
      .hero-title { font-size: 38px; }
      .hero-action-photo { height: 320px; }
      .value-grid { grid-template-columns: 1fr; }
      .what-doing-grid { grid-template-columns: 1fr; }"""

html = html.replace(old_mobile_css, new_mobile_css)

with open('d:/Guster website/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("index.html updated with reference layout and new banner image!")
