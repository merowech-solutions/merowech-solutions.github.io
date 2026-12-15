import { SITE_CONFIG, renderLogoMark } from "./config.js";

const FOOTER_I18N = {
  en: {
    tagline: "Independent Data Science, Machine Learning & Explainable AI (XAI) consulting and insights by Dr. Udo Schlegel.",
    colPractice: "Expertise",
    colCompany: "Profile & Legal",
    practiceLinks: [
      { label: "01 · Machine Learning & Data Science", href: "/en/services/machine-learning/" },
      { label: "02 · Explainable AI (XAI) & Auditing", href: "/en/services/explainable-ai/" },
      { label: "03 · AI & Data Strategy", href: "/en/services/ai-strategy/" },
      { label: "04 · LLM / GenAI & Verifiable RAG", href: "/en/services/genai-systems/" }
    ],
    companyLinks: [
      { label: "About Me", href: "/en/about/" },
      { label: "Insights", href: "/en/insights/" },
      { label: "Contact", href: "/en/contact/" },
      { label: "RSS Feed", href: "/en/insights/rss.xml" },
      { label: "Imprint (Impressum)", href: "/en/imprint/" },
      { label: "Privacy Policy", href: "/en/privacy/" }
    ],
    badge: "Zero Cookies · Self-Hosted Fonts · GDPR-Clean"
  },
  de: {
    tagline: "Freiberufliche Beratung für Data Science, Machine Learning & Explainable AI (XAI) sowie Insights von Dr. Udo Schlegel.",
    colPractice: "Schwerpunkte",
    colCompany: "Profil & Rechtliches",
    practiceLinks: [
      { label: "01 · Machine Learning & Data Science", href: "/de/leistungen/machine-learning/" },
      { label: "02 · Explainable AI (XAI) & Audits", href: "/de/leistungen/explainable-ai/" },
      { label: "03 · KI- & Datenstrategie", href: "/de/leistungen/ki-strategie/" },
      { label: "04 · LLM / GenAI & Nachvollziehbares RAG", href: "/de/leistungen/genai-systeme/" }
    ],
    companyLinks: [
      { label: "Über mich", href: "/de/ueber-mich/" },
      { label: "Insights", href: "/de/insights/" },
      { label: "Kontakt", href: "/de/kontakt/" },
      { label: "RSS-Feed", href: "/de/insights/rss.xml" },
      { label: "Impressum", href: "/de/impressum/" },
      { label: "Datenschutzerklärung", href: "/de/datenschutz/" }
    ],
    badge: "Ohne Cookies · Lokal gehostet · DSGVO-konform"
  }
};

class SiteFooter extends HTMLElement {
  connectedCallback() {
    if (this.dataset.ready) return;
    this.dataset.ready = "1";

    const lang = document.documentElement.lang === "de" ? "de" : "en";
    const t = FOOTER_I18N[lang];
    const year = new Date().getFullYear();

    this.innerHTML = `
      <footer class="site-footer">
        <div class="container">
          <div class="footer-grid">
            <div>
              <div class="footer-brand">
                ${renderLogoMark(32)}
                <div class="brand-wordmark brand-wordmark-sm">
                  <span class="brand-wordmark-top">MEROWECH</span>
                  <span class="brand-wordmark-sub">SOLUTIONS</span>
                </div>
              </div>
              <p class="footer-tagline">${t.tagline}</p>
              <div class="footer-contact">
                <a href="mailto:${SITE_CONFIG.email}" class="text-accent">${SITE_CONFIG.email}</a>
                <a href="${SITE_CONFIG.linkedinUrl}" target="_blank" rel="noopener noreferrer">${SITE_CONFIG.linkedinLabel} ↗</a>
              </div>
            </div>

            <div>
              <div class="footer-col-title">${t.colPractice}</div>
              <ul class="footer-links">
                ${t.practiceLinks.map((l) => `<li><a href="${l.href}">${l.label}</a></li>`).join("")}
              </ul>
            </div>

            <div>
              <div class="footer-col-title">${t.colCompany}</div>
              <ul class="footer-links">
                ${t.companyLinks.map((l) => `<li><a href="${l.href}">${l.label}</a></li>`).join("")}
              </ul>
            </div>
          </div>

          <div class="footer-bottom">
            <span>© ${year} ${SITE_CONFIG.brandName} · Udo Schlegel · ${SITE_CONFIG.domain}</span>
            <span class="privacy-badge">${t.badge}</span>
          </div>
        </div>
      </footer>
    `;
  }
}

if (!customElements.get("site-footer")) {
  customElements.define("site-footer", SiteFooter);
}
