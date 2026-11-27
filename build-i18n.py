#!/usr/bin/env python3
"""
OSL Consulting — static multi-language build.

Source of truth:
  * i18n.js            — all page text, EN / BM / ZH (not loaded by the browser)
  * index.html, services.html, about.html, contact.html, privacy.html
                       — English page templates (elements carry data-i18n keys)

Running `python3 build-i18n.py` rewrites the <head> of every English page and
generates ms-*.html / zh-*.html. vercel.json serves those at /ms/... and /zh/...
so every language has its own crawlable URL. Requires: pip install beautifulsoup4
"""
import json, re, os
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://www.oslconsultingsb.com'
PAGES = ['index', 'services', 'about', 'contact', 'privacy']
LANGS = ['en', 'ms', 'zh']
HTML_LANG = {'en': 'en', 'ms': 'ms', 'zh': 'zh-Hans'}
HREFLANG = {'en': 'en', 'ms': 'ms', 'zh': 'zh-Hans'}
OG_LOCALE = {'en': 'en_GB', 'ms': 'ms_MY', 'zh': 'zh_CN'}
LANG_LABEL = {'en': 'EN', 'ms': 'BM', 'zh': '中文'}
PAGE_TYPE = {'index': 'WebPage', 'services': 'WebPage', 'about': 'AboutPage',
             'contact': 'ContactPage', 'privacy': 'WebPage'}
WA_TEXT = {
    'en': 'Hi%20OSL%20Consulting%2C%20I%27d%20like%20to%20enquire%20about%20your%20services.',
    'ms': 'Hai%20OSL%20Consulting%2C%20saya%20ingin%20bertanya%20tentang%20perkhidmatan%20anda.',
    'zh': '%E6%82%A8%E5%A5%BD%20OSL%20Consulting%EF%BC%8C%E6%88%91%E6%83%B3%E5%92%A8%E8%AF%A2%E8%B4%B5%E5%85%AC%E5%8F%B8%E7%9A%84%E6%9C%8D%E5%8A%A1%E3%80%82',
}


def load_dict():
    src = open(os.path.join(ROOT, 'i18n.js'), encoding='utf-8').read()
    src = src[src.index('{'):src.rindex('}') + 1]
    return json.loads(src)


def url(page, lang):
    prefix = '' if lang == 'en' else f'/{lang}'
    if page == 'index':
        return f'{prefix}/' if prefix else '/'
    return f'{prefix}/{page}.html'


def outfile(page, lang):
    return f'{page}.html' if lang == 'en' else f'{lang}-{page}.html'


LINK_RE = re.compile(r'^/?(?:(?:ms|zh)/)?(index|services|about|contact|privacy)\.html(#.*)?$')


def rewrite_href(href, lang):
    if href in ('/', '/ms/', '/zh/'):
        return url('index', lang)
    m = LINK_RE.match(href)
    if not m:
        return None
    return url(m.group(1), lang) + (m.group(2) or '')


def jsonld(page, lang, title, desc):
    org = BASE + '/#organization'
    person = BASE + '/#founder'
    page_url = BASE + url(page, lang)
    services = ['Accounting & Bookkeeping', 'Tax Consultation & Filing', 'Transfer Pricing Documentation',
                'Audit & Internal Controls', 'Incorporation & Company Secretarial', 'Payroll & SST',
                'Business Advisory']
    graph = [
        {
            '@type': ['AccountingService', 'ProfessionalService'],
            '@id': org,
            'name': 'OSL Consulting Sdn Bhd',
            'legalName': 'OSL Consulting Sdn Bhd',
            'alternateName': 'OSL Consulting',
            'identifier': {'@type': 'PropertyValue', 'propertyID': 'SSM registration no.',
                           'value': '201501040094 (1165412-P)'},
            'url': BASE + '/',
            'logo': BASE + '/logo-512.png',
            'image': BASE + '/og-banner.png',
            'slogan': 'Elevate Your Business Potential With Us',
            'telephone': '+60197399001',
            'email': 'lingoon@oslconsultingsb.com',
            'foundingDate': '2015-11-11',
            'founder': {'@id': person},
            'numberOfEmployees': {'@type': 'QuantitativeValue', 'value': 10},
            'address': {'@type': 'PostalAddress',
                        'streetAddress': '12A Jalan Medan Ipoh 1B, Medan Ipoh Bistari',
                        'addressLocality': 'Ipoh', 'postalCode': '31400',
                        'addressRegion': 'Perak', 'addressCountry': 'MY'},
            'areaServed': [{'@type': 'City', 'name': 'Ipoh'},
                           {'@type': 'AdministrativeArea', 'name': 'Perak'},
                           {'@type': 'Country', 'name': 'Malaysia'}],
            'openingHoursSpecification': [{
                '@type': 'OpeningHoursSpecification',
                'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
                'opens': '09:00', 'closes': '17:00'}],
            'contactPoint': [
                {'@type': 'ContactPoint', 'contactType': 'customer service', 'name': 'Office',
                 'telephone': '+60197399001', 'email': 'lingoon@oslconsultingsb.com',
                 'availableLanguage': ['English', 'Malay', 'Chinese']},
                {'@type': 'ContactPoint', 'contactType': 'customer service', 'name': 'WhatsApp',
                 'telephone': '+60175499001', 'url': 'https://wa.me/60175499001',
                 'availableLanguage': ['English', 'Malay', 'Chinese']}],
            'knowsLanguage': ['en', 'ms', 'zh'],
            'priceRange': 'RM',
            'sameAs': ['https://www.linkedin.com/company/133357833/'],
            'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Services',
                                'itemListElement': [{'@type': 'Offer', 'itemOffered':
                                                     {'@type': 'Service', 'name': s}} for s in services]},
        },
        {
            '@type': 'Person', '@id': person,
            'name': 'Oon Seow Ling', 'alternateName': '温晓琳',
            'jobTitle': 'Founder',
            'worksFor': {'@id': org},
            'hasCredential': [
                {'@type': 'EducationalOccupationalCredential', 'name': 'Chartered Accountant, CA(M)',
                 'recognizedBy': {'@type': 'Organization', 'name': 'Malaysian Institute of Accountants'}},
                {'@type': 'EducationalOccupationalCredential', 'name': 'Certified Public Accountant, CPA(M)',
                 'recognizedBy': {'@type': 'Organization',
                                  'name': 'Malaysian Institute of Certified Public Accountants'}},
                {'@type': 'EducationalOccupationalCredential', 'name': 'Approved Company Auditor'},
                {'@type': 'EducationalOccupationalCredential', 'name': 'Approved Tax Agent'}],
        },
        {
            '@type': 'WebSite', '@id': BASE + '/#website', 'url': BASE + '/',
            'name': 'OSL Consulting Sdn Bhd', 'publisher': {'@id': org},
            'inLanguage': ['en', 'ms', 'zh-Hans'],
        },
        {
            '@type': PAGE_TYPE[page], '@id': page_url + '#webpage', 'url': page_url,
            'name': title, 'description': desc, 'inLanguage': HREFLANG[lang],
            'isPartOf': {'@id': BASE + '/#website'}, 'about': {'@id': org},
        },
    ]
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=1)


def head_html(page, lang, d):
    title = d[f'meta.{page}.t']
    desc = d[f'meta.{page}.d']
    canon = BASE + url(page, lang)
    alts = '\n'.join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{BASE + url(page, l)}">' for l in LANGS)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{BASE + url(page, "en")}">'
    og_alt = '\n'.join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[l]}">' for l in LANGS if l != lang)
    fonts = 'https://fonts.googleapis.com/css2?family=EB+Garamond:wght@500;600;700&family=Inter:wght@400;500;600'
    if lang == 'zh':
        fonts += '&family=Noto+Sans+SC:wght@400;500;700&display=swap'
        cjk = ''
    else:
        fonts += '&display=swap'
        # only the handful of Chinese characters used on EN/BM pages (founder name + language switch)
        cjk = ('<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@500&text='
               '%E6%B8%A9%E6%99%93%E7%90%B3%E4%B8%AD%E6%96%87&display=swap" rel="stylesheet">\n')
    esc = lambda s: s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')
    return f'''<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="OSL Consulting Sdn Bhd">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(d['meta.og.d'])}">
<meta property="og:image" content="{BASE}/og-banner.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
{og_alt}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B3A47">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/logo.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
{cjk}<link rel="stylesheet" href="/style.css">
<script type="application/ld+json">
{jsonld(page, lang, title, desc)}
</script>
<script defer src="/_vercel/insights/script.js"></script>
</head>'''


def build_page(page, lang, d, template):
    soup = BeautifulSoup(template, 'html.parser')
    dic = d[lang]
    soup.html['lang'] = HTML_LANG[lang]

    for el in soup.select('[data-i18n]'):
        key = el['data-i18n']
        if key not in dic:
            raise KeyError(f'{page}: missing key {key}')
        el.clear()
        el.append(BeautifulSoup(dic[key], 'html.parser'))
    for el in soup.select('[data-i18n-ph]'):
        el['placeholder'] = dic[el['data-i18n-ph']]

    # internal links -> language-specific URLs; assets -> absolute
    for a in soup.find_all('a', href=True):
        new = rewrite_href(a['href'], lang)
        if new:
            a['href'] = new
        if a['href'].startswith('https://wa.me/60175499001?text=Hi%20OSL%20Consulting'):
            a['href'] = 'https://wa.me/60175499001?text=' + WA_TEXT[lang]
    for tag, attr in (('img', 'src'), ('script', 'src')):
        for el in soup.find_all(tag, **{attr: True}):
            if not el[attr].startswith(('/', 'http')):
                el[attr] = '/' + el[attr]

    # active nav item
    for a in soup.select('.nav-links a'):
        a.attrs.pop('class', None)
        a.attrs.pop('aria-current', None)
        if a['href'] == url(page, lang):
            a['class'] = 'active'
            a['aria-current'] = 'page'

    # language switch -> real links
    sw = soup.select_one('.lang-switch')
    sw.clear()
    for l in LANGS:
        t = soup.new_tag('a', href=url(page, l), hreflang=HREFLANG[l], lang=HTML_LANG[l])
        t.string = LANG_LABEL[l]
        if l == lang:
            t['class'] = 'active'
            t['aria-current'] = 'true'
        sw.append(t)

    # contact form: language-specific thank-you redirect
    nxt = soup.find('input', attrs={'name': '_next'})
    if nxt:
        nxt['value'] = BASE + url('contact', lang) + '?sent=1'

    html = str(soup)
    html = re.sub(r'<head>.*?</head>', lambda m: head_html(page, lang, dic), html, count=1, flags=re.S)
    if not html.lstrip().lower().startswith('<!doctype'):
        html = '<!DOCTYPE html>\n' + html
    return html


def sitemap():
    rows = []
    for page in PAGES:
        for lang in LANGS:
            alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{HREFLANG[l]}" href="{BASE + url(page, l)}"/>'
                           for l in LANGS)
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE + url(page, "en")}"/>'
            pr = '1.0' if page == 'index' else ('0.3' if page == 'privacy' else '0.8')
            rows.append(f'  <url>\n    <loc>{BASE + url(page, lang)}</loc>{alts}\n    <priority>{pr}</priority>\n  </url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(rows) + '\n</urlset>\n')


def main():
    d = load_dict()
    for page in PAGES:
        template = open(os.path.join(ROOT, f'{page}.html'), encoding='utf-8').read()
        for lang in LANGS:
            out = build_page(page, lang, d, template)
            open(os.path.join(ROOT, outfile(page, lang)), 'w', encoding='utf-8').write(out)
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap())
    print('built', len(PAGES) * len(LANGS), 'pages + sitemap.xml')


if __name__ == '__main__':
    main()
