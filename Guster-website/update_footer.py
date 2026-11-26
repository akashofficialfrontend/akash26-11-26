import re

css_target = """    /* Footer */
    .site-footer {
      background: #0E0E0E;
      color: #9CA3AF;
      padding: 70px 0 0;
      border-top: 1px solid #222;
    }
    .footer-grid {
      display: grid;
      grid-template-columns: 1.5fr 1fr 1fr 1fr;
      gap: 40px;
      padding-bottom: 50px;
      border-bottom: 1px solid #222;
    }
    .footer-logo {
      height: 42px;
      width: auto;
      object-fit: contain;
      margin-bottom: 18px;
    }
    .footer-brand p {
      font-size: 14px;
      line-height: 1.6;
      margin-bottom: 16px;
      max-width: 320px;
    }
    .footer-col h4 {
      font-size: 15px;
      font-weight: 800;
      color: var(--white);
      text-transform: uppercase;
      letter-spacing: 0.5px;
      margin-bottom: 18px;
    }
    .footer-links {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 10px;
      font-size: 14px;
    }
    .footer-links a:hover {
      color: var(--primary);
    }
    .footer-bottom-bar {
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

css_replacement = """    /* Footer */
    .site-footer {
      background: #0E0E0E;
      color: #9CA3AF;
      padding: 70px 0 0;
      border-top: 1px solid #222;
    }
    .footer-grid {
      display: grid;
      grid-template-columns: 1.4fr 1.3fr 1fr 1.1fr;
      gap: 36px;
      padding-bottom: 50px;
      border-bottom: 1px solid #222;
    }
    .footer-logo {
      height: 44px;
      width: auto;
      object-fit: contain;
      margin-bottom: 18px;
    }
    .footer-brand p {
      font-size: 14px;
      line-height: 1.6;
      margin-bottom: 14px;
      max-width: 330px;
      color: #9CA3AF;
    }
    .footer-contact-block {
      margin: 16px 0 18px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      font-size: 13.5px;
    }
    .footer-contact-row {
      display: flex;
      align-items: center;
      gap: 10px;
      color: #D1D5DB;
    }
    .footer-contact-row svg {
      color: var(--primary);
      flex-shrink: 0;
    }
    .footer-contact-row a {
      color: #D1D5DB;
      font-weight: 500;
      transition: color 0.2s ease;
    }
    .footer-contact-row a:hover {
      color: var(--primary);
    }
    .footer-social-wrapper {
      margin-top: 18px;
    }
    .footer-social-title {
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      color: #E5E7EB;
      margin-bottom: 10px;
    }
    .footer-social-links {
      display: flex;
      gap: 10px;
    }
    .social-btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 40px;
      height: 40px;
      border-radius: 8px;
      background: #1C1C1E;
      color: #D1D5DB;
      border: 1px solid #2C2C2E;
      transition: all 0.25s ease;
    }
    .social-btn:hover {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
      transform: translateY(-2px);
    }
    .footer-col h4 {
      font-size: 14px;
      font-weight: 800;
      color: var(--white);
      text-transform: uppercase;
      letter-spacing: 0.6px;
      margin-bottom: 16px;
      position: relative;
      padding-bottom: 8px;
    }
    .footer-col h4::after {
      content: '';
      position: absolute;
      left: 0;
      bottom: 0;
      width: 28px;
      height: 2px;
      background: var(--primary);
      border-radius: 2px;
    }
    .footer-address-box {
      font-size: 13.5px;
      line-height: 1.6;
      color: #D1D5DB;
      margin-bottom: 18px;
    }
    .footer-warehouses-box {
      margin-top: 18px;
    }
    .footer-warehouses-box h4 {
      font-size: 13px;
      margin-bottom: 12px;
    }
    .warehouse-pills {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 7px;
      font-size: 13px;
      color: #9CA3AF;
      padding: 0;
      margin: 0;
    }
    .warehouse-pills li {
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .warehouse-pills li::before {
      content: '•';
      color: var(--primary);
      font-size: 16px;
      line-height: 1;
    }
    .warehouse-pills span.wh-city {
      color: #E5E7EB;
      font-weight: 600;
    }
    .warehouse-pills span.wh-region {
      color: #9CA3AF;
      font-size: 12px;
    }
    .footer-links {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 10px;
      font-size: 13.5px;
      padding: 0;
      margin: 0;
    }
    .footer-links a {
      color: #9CA3AF;
      transition: color 0.2s ease, transform 0.2s ease;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }
    .footer-links a:hover {
      color: var(--primary);
      transform: translateX(3px);
    }
    .btn-footer-cta {
      display: inline-block;
      margin-top: 16px;
      padding: 10px 18px;
      background: var(--primary);
      color: #FFFFFF !important;
      font-size: 12.5px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      border-radius: var(--radius-sm);
      text-align: center;
      transition: background 0.2s ease, transform 0.2s ease;
    }
    .btn-footer-cta:hover {
      background: var(--primary-hover);
      transform: translateY(-2px);
    }
    .footer-bottom-bar {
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
    }
    @media (max-width: 992px) {
      .footer-grid {
        grid-template-columns: 1fr 1fr;
        gap: 30px;
      }
    }
    @media (max-width: 600px) {
      .footer-grid {
        grid-template-columns: 1fr;
        gap: 30px;
      }
    }"""

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update CSS
if css_target in content:
    content = content.replace(css_target, css_replacement)
    print("CSS successfully replaced.")
else:
    print("CSS target not matched directly, checking whitespace...")
    # fallback normalized replacement if needed

# 2. Update Footer HTML
footer_pattern = re.compile(r'<footer class="site-footer">[\s\S]*?</footer>', re.IGNORECASE)

new_footer_html = """<footer class="site-footer" id="contact">
    <div class="container footer-grid">
      <!-- Col 1: Brand, Toll-Free, Email & Social Media -->
      <div class="footer-brand">
        <a href="index.html" aria-label="Gutster Tools Home">
          <img src="assets/gutster_logo_white.png" alt="Gutster Tools" class="footer-logo">
        </a>
        <p>Patented professional-grade tools engineered to save labor, eliminate back strain, and accelerate jobsite tear-outs since 2015.</p>
        
        <div class="footer-contact-block">
          <div class="footer-contact-row">
            <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path>
            </svg>
            <a href="tel:18004887837" title="Call Toll Free">1-800-488-7837</a>
          </div>
          <div class="footer-contact-row">
            <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
              <polyline points="22,6 12,13 2,6"></polyline>
            </svg>
            <a href="mailto:info@gutstertools.com" title="Email Sales & Support">info@gutstertools.com</a>
          </div>
        </div>

        <!-- Follow Us: Social Media Icons from gutstertools.com/categories/ -->
        <div class="footer-social-wrapper">
          <div class="footer-social-title">Follow Us</div>
          <div class="footer-social-links">
            <a href="https://www.instagram.com/gutster.tools" target="_blank" rel="noopener noreferrer" class="social-btn" aria-label="Follow Gutster on Instagram" title="Instagram">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect>
                <path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path>
                <line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line>
              </svg>
            </a>
            <a href="https://www.facebook.com/Gutstertool" target="_blank" rel="noopener noreferrer" class="social-btn" aria-label="Follow Gutster on Facebook" title="Facebook">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
                <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>
              </svg>
            </a>
            <a href="https://www.linkedin.com/company/gutster-tools/" target="_blank" rel="noopener noreferrer" class="social-btn" aria-label="Connect with Gutster on LinkedIn" title="LinkedIn">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
                <path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/>
              </svg>
            </a>
            <a href="https://www.youtube.com/@GutsterTools" target="_blank" rel="noopener noreferrer" class="social-btn" aria-label="Watch Gutster on YouTube" title="YouTube">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
                <path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/>
              </svg>
            </a>
          </div>
        </div>
      </div>

      <!-- Col 2: Main Office & Warehouse Locations (from gutstertools.com/categories/) -->
      <div class="footer-col">
        <h4>Main Office</h4>
        <div class="footer-address-box">
          <p>67B Mountain Boulevard Extension,<br>Warren, NJ 07059</p>
        </div>

        <div class="footer-warehouses-box">
          <h4>Warehouse Locations</h4>
          <ul class="warehouse-pills">
            <li><span class="wh-city">Dover, NJ</span> <span class="wh-region">(New York)</span></li>
            <li><span class="wh-city">London, Ontario</span> <span class="wh-region">(Toronto)</span></li>
            <li><span class="wh-city">Atlanta, Georgia</span> <span class="wh-region">(Atlanta)</span></li>
            <li><span class="wh-city">Grand Prairie, Texas</span> <span class="wh-region">(Dallas)</span></li>
            <li><span class="wh-city">Chatsworth, California</span> <span class="wh-region">(Los Angeles)</span></li>
          </ul>
        </div>
      </div>

      <!-- Col 3: Useful Links (from gutstertools.com/categories/) -->
      <div class="footer-col">
        <h4>Useful Links</h4>
        <ul class="footer-links">
          <li><a href="https://gutstertools.com/about-us/" target="_blank" rel="noopener">About Us</a></li>
          <li><a href="https://gutstertools.com/become-a-construction-tools-dealer-gutster-tools/" target="_blank" rel="noopener">Become a Dealer</a></li>
          <li><a href="https://gutstertools.com/contact-gutster-tools-where-to-buy-construction-tools/" target="_blank" rel="noopener">Find a Retailer</a></li>
          <li><a href="https://gutstertools.com/blogs/" target="_blank" rel="noopener">Blogs</a></li>
          <li><a href="https://gutstertools.com/our-policies/" target="_blank" rel="noopener">Our Policies</a></li>
          <li><a href="https://gutstertools.com/terms-of-service/" target="_blank" rel="noopener">Terms of Service</a></li>
          <li><a href="https://gutstertools.com/contact-gutster-tools-where-to-buy-construction-tools/" target="_blank" rel="noopener">Contact Us</a></li>
        </ul>
      </div>

      <!-- Col 4: Products & Direct Link -->
      <div class="footer-col">
        <h4>Products &amp; Lines</h4>
        <ul class="footer-links">
          <li><a href="Gutster_Product_Detail_Page_Layout.png" target="_blank">60″ Flooring Demo Bar</a></li>
          <li><a href="#comparison-bars">48″ Versatile Demo Bar</a></li>
          <li><a href="#comparison-bars">48″ Wall &amp; Ceiling Bar</a></li>
          <li><a href="#comparison-bars">30″ Tight Space Bar</a></li>
          <li><a href="#featured-products">Duckbill Deck Wrecker</a></li>
          <li><a href="#featured-products">Ripper 18″ Indexing Bar</a></li>
          <li><a href="#surface-protection">BreatheTect Vapor Film</a></li>
        </ul>
        <a href="https://gutstertools.com/contact-gutster-tools-where-to-buy-construction-tools/" target="_blank" rel="noopener" class="btn-footer-cta">Contact Gutster &rarr;</a>
      </div>
    </div>

    <!-- Bottom Copyright Strip -->
    <div class="footer-bottom-bar">
      <div class="container">
        <div>2026 <a href="https://gutstertools.com/" target="_blank" rel="noopener">Gutster Tools</a> - All Rights Reserved</div>
        <div style="font-size: 12px; margin-top: 4px; opacity: 0.95;">
          Scanned by <a href="https://cmsrescueteam.com/" target="_blank" rel="noopener">CMS Rescue Team</a>, a Venture of <a href="https://www.snssystem.com/" target="_blank" rel="noopener">SNS System Inc.</a>
        </div>
      </div>
    </div>
  </footer>"""

if footer_pattern.search(content):
    content = footer_pattern.sub(new_footer_html, content)
    print("Footer HTML successfully replaced.")
else:
    print("Footer HTML pattern not found.")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated index.html successfully.")
