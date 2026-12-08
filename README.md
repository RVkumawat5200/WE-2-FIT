# WE2FIT – Luxury Gym Website

## 1. अपनी डिटेल डालें
`build.py` के ऊपर CONFIG में अपना domain, address, city, area, phone, WhatsApp, map lat/lng बदलें। फिर `python3 build.py` चलाएँ (या Render अपने-आप चलाएगा)।

## 2. Render पर deploy
1. यह फोल्डर GitHub repo में push करें।
2. Render → New → Blueprint → repo चुनें (render.yaml अपने-आप पढ़ा जाएगा).
   या New → Static Site: Build Command `python3 build.py`, Publish Directory `public`.

## 3. Google Search Console
1. Property add करें → HTML tag वाला code CONFIG के `google_verification` में डालें → redeploy → Verify.
2. Sitemaps में `sitemap.xml` submit करें.
3. URL Inspection से हर पेज की "Request Indexing" करें.

## 4. "Gym near me" ranking के लिए ज़रूरी
- Google Business Profile बनाएँ (same name, address, phone) — "near me" और Maps results इसी से आते हैं.
- Members से Google reviews लें; Instagram/Facebook/Justdial पर website link डालें.
- असली gym photos `assets/img` में डालकर build.py में IMG URLs बदलें.
