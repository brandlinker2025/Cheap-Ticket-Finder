#!/usr/bin/env python3
"""Generate the four arrival-card guide pages (add-only).

Usage: python3 scripts/gen_arrival_card_pages.py
Reads the header/footer chrome from dhaka-to-singapore-cheap-ticket/index.html (read-only)
and writes <slug>/index.html for each guide. Existing pages are never modified.
Every rule below was re-checked against the official sources on 11 Dec 2026.
"""
import html, json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = "https://cheapticketfinder.site"
CHECKED_EN = "Checked on 11 Dec 2026"
CHECKED_BN = "যাচাইয়ের তারিখ: ১১ ডিসেম্বর ২০২৬।"

def A(url, text):
    return '<a class="text-sky-400 underline" href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (html.escape(url, quote=True), text)

def L(path, text):
    return '<a class="text-sky-400 underline" href="%s">%s</a>' % (path, text)

SG_E = "https://eservices.ica.gov.sg/sgarrivalcard/"
SG_PAGE = "https://www.ica.gov.sg/enter-transit-depart/entering-singapore/sg-arrival-card"
SG_ADV = "https://www.ica.gov.sg/about-ica/news-and-publications/public-advisories/public-advisory-on-the-submission-of-sg-arrival-card-(sgac)"
SG_VISA = "https://www.ica.gov.sg/enter-transit-depart/entering-singapore/visa_requirements"
SG_ENTRY = "https://www.ica.gov.sg/enter-transit-depart/entering-singapore/entry-requirements"
TH_SITE = "https://tdac.immigration.go.th"
TH_FAQ = "https://tdac.immigration.go.th/manual/en/faq.html"
TH_GUIDE = "https://tdac.immigration.go.th/manual/en/index.html"
MY_MAIN = "https://imigresen-online.imi.gov.my/mdac/main"
MY_REG = "https://imigresen-online.imi.gov.my/mdac/register"
MY_APP = "https://www.imi.gov.my/index.php/en/main-services/mdac/"
MY_VISA = "https://malaysiavisa.imi.gov.my/"
IN_EARR = "https://indianvisaonline.gov.in/earrival/"
IN_AIR = "https://airsuvidha.civilaviation.gov.in/"

PAGES = []

# ---------------------------------------------------------------- Singapore
PAGES.append(dict(
 slug="singapore-arrival-card", short="SGAC",
 title="Singapore Arrival Card (SGAC) Guide — Free, Official Rules | সিঙ্গাপুর অ্যারাইভাল কার্ড",
 desc="Singapore Arrival Card (SGAC): who must submit, when (within 3 days before arrival), free on the official ICA site and MyICA app, not a visa. সিঙ্গাপুর অ্যারাইভাল কার্ডের নিয়ম বাংলায়।",
 crumb="Singapore Arrival Card (SGAC)",
 h1_en="Singapore Arrival Card (SGAC) Guide", h1_bn="সিঙ্গাপুর অ্যারাইভাল কার্ড (SGAC) গাইড",
 related_en=[("/dhaka-to-singapore-cheap-ticket/","Dhaka to Singapore cheap ticket guide"),("/bn/dhaka-to-singapore-cheap-ticket/","ঢাকা থেকে সিঙ্গাপুর সস্তা টিকিট (বাংলা)")],
 en=dict(
  intro="The SG Arrival Card (SGAC) is the online arrival form for Singapore. It includes an electronic health declaration. Submit it only on the official ICA channels. It is free.",
  facts=[
   ("Official channels", "SGAC e-Service (" + A(SG_E, "eservices.ica.gov.sg/sgarrivalcard") + ") or the MyICA Mobile app (free on the App Store and Google Play)."),
   ("Cost", "Free on the official channels."),
   ("When to submit", "Within 3 days before you arrive, including the day of arrival. ICA example: arriving on 30 June, you can submit from 28 June."),
   ("Visa?", "No. The SGAC is not a visa."),
  ],
  sections=[
   ("Who must submit", "<p>All travellers must submit the SGAC with the electronic health declaration before arriving in Singapore, except:</p><ul class=\"list-disc pl-5 space-y-1\"><li>travellers transiting or transferring through Singapore without clearing immigration;</li><li>residents (Singapore Citizens, Permanent Residents and Long-Term Pass holders) travelling through the Woodlands and Tuas Checkpoints.</li></ul><p>Long-Term Pass holders include holders of a Student&#x27;s Pass, Dependant&#x27;s Pass, Long-Term Visit Pass or Work Pass.</p>"),
   ("Free only on the official channels — beware of paid websites", "<p>ICA is aware of commercial websites that charge a fee to submit the SGAC. ICA does not support or endorse them, and they are not related to ICA. Submit the SGAC yourself on the SGAC e-Service or the MyICA Mobile app. See the " + A(SG_ADV, "ICA public advisory") + " (updated 30 Oct 2026).</p>"),
   ("After you submit", "<ul class=\"list-disc pl-5 space-y-1\"><li>You receive an acknowledgement email at the email address you entered.</li><li>If you will make several trips within the 3 days, one submission can cover up to 3 trips.</li><li>If your health status changes after you submit, update it with the &quot;Update SGAC&quot; feature on the SGAC e-Service.</li><li>At the immigration counter you only need to show your travel document to the ICA officer.</li></ul><p>A false declaration is an offence. ICA says people who make false declarations may be prosecuted under the Infectious Diseases Act.</p>"),
   ("Bangladeshi passport holders", "<p>The SGAC is required on top of any visa. ICA&#x27;s visa guidelines page (last updated 25 Nov 2026) lists Bangladesh among the countries whose travel-document holders need a valid Singapore entry visa. A visa does not replace the SGAC, and the SGAC does not replace a visa. Check the " + A(SG_VISA, "ICA visa guidelines") + " and " + A(SG_ENTRY, "entry requirements") + " before you book.</p>"),
  ],
  faq=[
   ("Is the Singapore Arrival Card a visa?", "No. ICA says the SGAC is not a visa. Check ICA&#x27;s visa guidelines separately."),
   ("How much does the SGAC cost?", "Nothing. ICA says submission is free on its official channels (the SGAC e-Service and the MyICA Mobile app)."),
   ("When should I submit the SGAC?", "Within 3 days before you arrive, including the day of arrival."),
   ("Do I need the SGAC if I only transit through Singapore?", "Not if you transit or transfer without clearing immigration. If you clear immigration, you must submit it."),
  ],
  sources=[(SG_PAGE,"ICA — SG Arrival Card (page last updated 25 Nov 2026)"),(SG_E,"ICA — SGAC e-Service"),(SG_ADV,"ICA — Public Advisory on SGAC submission (30 Oct 2026)"),(SG_VISA,"ICA — Visa guidelines (25 Nov 2026)")],
 ),
 bn=dict(
  intro="SG Arrival Card (SGAC) হলো সিঙ্গাপুরে ঢোকার আগে জমা দেওয়ার অনলাইন ফর্ম। এর সঙ্গে ইলেকট্রনিক হেলথ ডিক্লারেশনও দিতে হয়। শুধু আইসিএ-র (ICA) অফিসিয়াল মাধ্যমে জমা দিন। এটি বিনামূল্যে।",
  facts=[
   ("অফিসিয়াল মাধ্যম", "SGAC e-Service (" + A(SG_E, "eservices.ica.gov.sg/sgarrivalcard") + ") অথবা MyICA মোবাইল অ্যাপ (App Store ও Google Play-তে বিনামূল্যে)।"),
   ("খরচ", "অফিসিয়াল মাধ্যমে বিনামূল্যে।"),
   ("কখন জমা দেবেন", "সিঙ্গাপুরে পৌঁছানোর আগের ৩ দিনের মধ্যে, পৌঁছানোর দিনসহ। আইসিএ-র উদাহরণ: ৩০ জুন পৌঁছালে ২৮ জুন থেকে জমা দেওয়া যাবে।"),
   ("এটা কি ভিসা?", "না। SGAC ভিসা নয়।"),
  ],
  sections=[
   ("কাদের জমা দিতে হবে", "<p>সিঙ্গাপুরে পৌঁছানোর আগে সব ভ্রমণকারীকে ইলেকট্রনিক হেলথ ডিক্লারেশনসহ SGAC জমা দিতে হবে। শুধু এঁরা বাদ:</p><ul class=\"list-disc pl-5 space-y-1\"><li>যাঁরা ইমিগ্রেশন পার না হয়ে সিঙ্গাপুর হয়ে ট্রানজিট বা ট্রান্সফার করছেন;</li><li>Woodlands ও Tuas চেকপয়েন্ট দিয়ে যাতায়াতকারী সিঙ্গাপুরের নাগরিক, স্থায়ী বাসিন্দা (PR) ও লং-টার্ম পাস হোল্ডার।</li></ul><p>লং-টার্ম পাসের মধ্যে আছে স্টুডেন্টস পাস, ডিপেন্ডেন্টস পাস, লং-টার্ম ভিজিট পাস ও ওয়ার্ক পাস।</p>"),
   ("শুধু অফিসিয়াল মাধ্যমে বিনামূল্যে — টাকা চাওয়া ওয়েবসাইট থেকে সাবধান", "<p>আইসিএ জানিয়েছে, কিছু বাণিজ্যিক ওয়েবসাইট টাকার বিনিময়ে SGAC জমা দেওয়ার সেবা দিচ্ছে। আইসিএ এগুলো সমর্থন করে না এবং এদের সঙ্গে আইসিএ-র কোনো সম্পর্ক নেই। SGAC নিজে SGAC e-Service বা MyICA মোবাইল অ্যাপে জমা দিন। দেখুন " + A(SG_ADV, "আইসিএ-র সতর্কবার্তা") + " (৩০ অক্টোবর ২০২৬-এ হালনাগাদ)।</p>"),
   ("জমা দেওয়ার পর", "<ul class=\"list-disc pl-5 space-y-1\"><li>আপনার দেওয়া ইমেইল ঠিকানায় একটি নিশ্চিতকরণ (acknowledgement) ইমেইল আসবে।</li><li>৩ দিনের মধ্যে একাধিক ট্রিপ থাকলে একটি জমায় সর্বোচ্চ ৩টি ট্রিপ দেওয়া যায়।</li><li>জমা দেওয়ার পর স্বাস্থ্যের অবস্থা বদলালে SGAC e-Service-এর &quot;Update SGAC&quot; সুবিধা দিয়ে তথ্য হালনাগাদ করুন।</li><li>ইমিগ্রেশন কাউন্টারে আইসিএ কর্মকর্তাকে শুধু আপনার ট্র্যাভেল ডকুমেন্ট (পাসপোর্ট) দেখালেই হবে।</li></ul><p>মিথ্যা ঘোষণা দেওয়া অপরাধ। আইসিএ বলছে, মিথ্যা ঘোষণা দিলে সংক্রামক রোগ আইনে (Infectious Diseases Act) মামলা হতে পারে।</p>"),
   ("বাংলাদেশি পাসপোর্টধারীদের জন্য", "<p>ভিসা থাকলেও SGAC জমা দিতে হবে। আইসিএ-র ভিসা গাইডলাইন পাতা (সর্বশেষ হালনাগাদ ২৫ নভেম্বর ২০২৬) অনুযায়ী বাংলাদেশ সেই দেশগুলোর তালিকায় আছে, যাদের ট্র্যাভেল ডকুমেন্টধারীদের সিঙ্গাপুরে ঢুকতে বৈধ ভিসা লাগে। ভিসা SGAC-র বিকল্প নয়, আবার SGAC-ও ভিসার বিকল্প নয়। বুকিংয়ের আগে দেখুন " + A(SG_VISA, "আইসিএ-র ভিসা গাইডলাইন") + " ও " + A(SG_ENTRY, "প্রবেশের শর্ত") + "।</p>"),
  ],
  faq=[
   ("সিঙ্গাপুর অ্যারাইভাল কার্ড কি ভিসা?", "না। আইসিএ বলছে SGAC ভিসা নয়। ভিসার নিয়ম আলাদাভাবে আইসিএ-র ভিসা গাইডলাইনে দেখুন।"),
   ("SGAC জমা দিতে কত টাকা লাগে?", "কোনো টাকা লাগে না। আইসিএ বলছে, অফিসিয়াল মাধ্যমে (SGAC e-Service ও MyICA মোবাইল অ্যাপ) জমা দেওয়া বিনামূল্যে।"),
   ("SGAC কখন জমা দেব?", "সিঙ্গাপুরে পৌঁছানোর আগের ৩ দিনের মধ্যে, পৌঁছানোর দিনসহ।"),
   ("শুধু ট্রানজিট করলে কি SGAC লাগবে?", "ইমিগ্রেশন পার না হয়ে ট্রানজিট বা ট্রান্সফার করলে লাগবে না। ইমিগ্রেশন পার হলে জমা দিতে হবে।"),
  ],
 ),
))

# ---------------------------------------------------------------- Thailand
PAGES.append(dict(
 slug="thailand-arrival-card", short="TDAC",
 title="Thailand Digital Arrival Card (TDAC) Guide — Free, Official Rules | থাইল্যান্ড ডিজিটাল অ্যারাইভাল কার্ড",
 desc="Thailand Digital Arrival Card (TDAC): who must submit, when (within 3 days before arrival), free on the official Thai Immigration site. থাইল্যান্ড ডিজিটাল অ্যারাইভাল কার্ডের নিয়ম বাংলায়।",
 crumb="Thailand Digital Arrival Card (TDAC)",
 h1_en="Thailand Digital Arrival Card (TDAC) Guide", h1_bn="থাইল্যান্ড ডিজিটাল অ্যারাইভাল কার্ড (TDAC) গাইড",
 related_en=[("/dhaka-to-bangkok-cheap-ticket/","Dhaka to Bangkok cheap ticket guide"),("/bn/dhaka-to-bangkok-cheap-ticket/","ঢাকা থেকে ব্যাংকক সস্তা টিকিট (বাংলা)")],
 en=dict(
  intro="The Thailand Digital Arrival Card (TDAC) is an online form that replaces the paper arrival card for people entering Thailand. Submit it only on the official Thai Immigration Bureau website.",
  facts=[
   ("Official site", A(TH_SITE, "tdac.immigration.go.th") + " (Thai Immigration Bureau)."),
   ("Cost", "Free. The official TDAC site is titled &quot;No Fees Required&quot;."),
   ("When to submit", "Within 3 days before you arrive, including the day of arrival. It is valid for one entry only: submit a new TDAC every time you enter Thailand."),
   ("Visa?", "No. TDAC is an arrival form. The official FAQ says it can be used with all visa types, including visa-on-arrival and visa-exempt entry."),
  ],
  sections=[
   ("Who must submit", "<p>All non-Thai nationals entering Thailand must submit a TDAC before entry, by air, land or sea. Children and infants need one too.</p><ul class=\"list-disc pl-5 space-y-1\"><li>Transit: if you do not pass through immigration, you do not need a TDAC. If you leave the airport, you do.</li><li>Crew do not need to submit a TDAC.</li></ul>"),
   ("What you need to fill it in", "<p>Passport details, flight number and arrival date, address in Thailand, travel purpose, health declaration information, and an email address to receive the TDAC. The official site says it takes about 3-5 minutes per person if you have the information ready.</p>"),
   ("After you submit", "<ul class=\"list-disc pl-5 space-y-1\"><li>The QR code and details are sent to your email. You do not have to print it: save it on your phone. Keeping a printed copy is a good idea if you may not have a device.</li><li>If you did not receive the QR code, contact the immigration officer at the entry checkpoint.</li><li>A family can submit up to 10 travellers in one submission, and you may submit for someone else.</li><li>To fix a mistake, use &quot;Update Arrival Card&quot;. You cannot change full name, passport number, nationality or date of birth that way; submit a new form instead. The latest valid submission is used.</li></ul><p>Wrong information can lead to entry being refused at immigration&#x27;s discretion.</p>"),
   ("Free only on the official site — beware of paid websites", "<p>The official TDAC site says no fees are required. If a website asks you to pay for TDAC, it is not the official site: go to " + A(TH_SITE, "tdac.immigration.go.th") + " yourself. The official FAQ says travel companies may submit for their clients; that is their own service, not an official fee.</p>"),
   ("Bangladeshi passport holders", "<p>TDAC applies to all non-Thai nationals, so Bangladeshi passport holders must submit it. It does not replace your visa or visa exemption: check your visa rules separately with official Thai government sources before you book.</p>"),
  ],
  faq=[
   ("Is TDAC a visa?", "No. TDAC is an online arrival form. It works together with whatever visa or visa exemption you use."),
   ("How much does TDAC cost?", "Nothing. The official TDAC site says no fees are required."),
   ("When should I submit TDAC?", "Within 3 days before you arrive in Thailand, including the day of arrival."),
   ("Do I need a new TDAC for every trip?", "Yes. A TDAC is valid for one entry on the arrival date you give, so submit a new one each time you enter Thailand."),
  ],
  sources=[(TH_SITE,"Thai Immigration Bureau — TDAC"),(TH_FAQ,"TDAC official FAQ"),(TH_GUIDE,"TDAC official guide")],
 ),
 bn=dict(
  intro="থাইল্যান্ড ডিজিটাল অ্যারাইভাল কার্ড (TDAC) হলো থাইল্যান্ডে ঢোকার আগে জমা দেওয়ার অনলাইন ফর্ম, যা কাগজের অ্যারাইভাল কার্ডের জায়গা নিয়েছে। শুধু থাই ইমিগ্রেশন ব্যুরোর অফিসিয়াল ওয়েবসাইটে জমা দিন।",
  facts=[
   ("অফিসিয়াল সাইট", A(TH_SITE, "tdac.immigration.go.th") + " (থাই ইমিগ্রেশন ব্যুরো)।"),
   ("খরচ", "বিনামূল্যে। অফিসিয়াল TDAC সাইটের শিরোনামেই লেখা &quot;No Fees Required&quot;।"),
   ("কখন জমা দেবেন", "থাইল্যান্ডে পৌঁছানোর আগের ৩ দিনের মধ্যে, পৌঁছানোর দিনসহ। একটি TDAC শুধু একবার ঢোকার জন্য: প্রতিবার থাইল্যান্ডে ঢোকার আগে নতুন TDAC জমা দিতে হবে।"),
   ("এটা কি ভিসা?", "না। TDAC একটি অ্যারাইভাল ফর্ম। অফিসিয়াল FAQ বলছে, ভিসা-অন-অ্যারাইভাল ও ভিসা-ছাড়ের প্রবেশসহ সব ধরনের ভিসার সঙ্গেই এটি ব্যবহার করা যায়।"),
  ],
  sections=[
   ("কাদের জমা দিতে হবে", "<p>আকাশপথ, স্থলপথ বা জলপথে থাইল্যান্ডে ঢোকার আগে থাই নাগরিক নন এমন সবাইকে TDAC জমা দিতে হবে। শিশু ও ছোট বাচ্চাদেরও লাগবে।</p><ul class=\"list-disc pl-5 space-y-1\"><li>ট্রানজিট: ইমিগ্রেশন পার না হলে TDAC লাগবে না। বিমানবন্দর থেকে বের হলে লাগবে।</li><li>ক্রুদের TDAC জমা দিতে হয় না।</li></ul>"),
   ("ফর্ম পূরণে যা লাগবে", "<p>পাসপোর্টের তথ্য, ফ্লাইট নম্বর ও পৌঁছানোর তারিখ, থাইল্যান্ডে থাকার ঠিকানা, ভ্রমণের উদ্দেশ্য, স্বাস্থ্য ঘোষণার তথ্য এবং TDAC পাওয়ার জন্য একটি ইমেইল ঠিকানা। অফিসিয়াল সাইট বলছে, তথ্য হাতের কাছে থাকলে প্রতিজনের প্রায় ৩-৫ মিনিট লাগে।</p>"),
   ("জমা দেওয়ার পর", "<ul class=\"list-disc pl-5 space-y-1\"><li>QR কোড ও তথ্য আপনার ইমেইলে পাঠানো হয়। প্রিন্ট করা বাধ্যতামূলক নয়; ফোনে সংরক্ষণ করুন। ফোন সঙ্গে না থাকার সম্ভাবনা থাকলে একটি প্রিন্ট কপি রাখা ভালো।</li><li>QR কোড ইমেইলে না এলে প্রবেশের চেকপয়েন্টে ইমিগ্রেশন কর্মকর্তার সঙ্গে কথা বলুন।</li><li>পরিবারের সর্বোচ্চ ১০ জনকে একটি জমায় দেওয়া যায়, এবং অন্যের হয়েও জমা দেওয়া যায়।</li><li>ভুল শোধরাতে &quot;Update Arrival Card&quot; ব্যবহার করুন। এভাবে পুরো নাম, পাসপোর্ট নম্বর, জাতীয়তা ও জন্মতারিখ বদলানো যায় না; সেক্ষেত্রে নতুন ফর্ম জমা দিন। সর্বশেষ বৈধ জমাটিই ধরা হয়।</li></ul><p>ভুল তথ্য দিলে ইমিগ্রেশনের বিবেচনায় প্রবেশ নাকচ হতে পারে।</p>"),
   ("শুধু অফিসিয়াল সাইটে বিনামূল্যে — টাকা চাওয়া ওয়েবসাইট থেকে সাবধান", "<p>অফিসিয়াল TDAC সাইট বলছে কোনো ফি লাগে না। কোনো ওয়েবসাইট TDAC-র জন্য টাকা চাইলে সেটি অফিসিয়াল সাইট নয়: নিজে " + A(TH_SITE, "tdac.immigration.go.th") + " সাইটে যান। অফিসিয়াল FAQ বলছে, ট্র্যাভেল কোম্পানি তাদের ক্লায়েন্টের হয়ে জমা দিতে পারে; সেটি তাদের নিজস্ব সেবা, কোনো সরকারি ফি নয়।</p>"),
   ("বাংলাদেশি পাসপোর্টধারীদের জন্য", "<p>TDAC থাই নাগরিক নন এমন সবার জন্য, তাই বাংলাদেশি পাসপোর্টধারীদেরও জমা দিতে হবে। এটি আপনার ভিসা বা ভিসা-ছাড়ের বিকল্প নয়: বুকিংয়ের আগে থাইল্যান্ড সরকারের অফিসিয়াল সূত্র থেকে ভিসার নিয়ম আলাদাভাবে দেখে নিন।</p>"),
  ],
  faq=[
   ("TDAC কি ভিসা?", "না। TDAC একটি অনলাইন অ্যারাইভাল ফর্ম। আপনি যে ভিসা বা ভিসা-ছাড় ব্যবহার করছেন, তার সঙ্গেই এটি কাজ করে।"),
   ("TDAC জমা দিতে কত টাকা লাগে?", "কোনো টাকা লাগে না। অফিসিয়াল TDAC সাইট বলছে কোনো ফি লাগে না।"),
   ("TDAC কখন জমা দেব?", "থাইল্যান্ডে পৌঁছানোর আগের ৩ দিনের মধ্যে, পৌঁছানোর দিনসহ।"),
   ("প্রতিবার ভ্রমণে কি নতুন TDAC লাগবে?", "হ্যাঁ। একটি TDAC আপনার দেওয়া পৌঁছানোর তারিখে একবার ঢোকার জন্য বৈধ, তাই প্রতিবার থাইল্যান্ডে ঢোকার আগে নতুন TDAC জমা দিন।"),
  ],
 ),
))

# ---------------------------------------------------------------- Malaysia
PAGES.append(dict(
 slug="malaysia-arrival-card", short="MDAC",
 title="Malaysia Digital Arrival Card (MDAC) Guide — Free, Official Rules | মালয়েশিয়া ডিজিটাল অ্যারাইভাল কার্ড",
 desc="Malaysia Digital Arrival Card (MDAC): who must submit, who is exempt, when (within 3 days before arrival), free on the official Immigration Department portal. মালয়েশিয়া MDAC-র নিয়ম বাংলায়।",
 crumb="Malaysia Digital Arrival Card (MDAC)",
 h1_en="Malaysia Digital Arrival Card (MDAC) Guide", h1_bn="মালয়েশিয়া ডিজিটাল অ্যারাইভাল কার্ড (MDAC) গাইড",
 related_en=[("/dhaka-to-kuala-lumpur-cheap-ticket/","Dhaka to Kuala Lumpur cheap ticket guide"),("/bn/dhaka-to-kuala-lumpur-cheap-ticket/","ঢাকা থেকে কুয়ালালামপুর সস্তা টিকিট (বাংলা)")],
 en=dict(
  intro="The Malaysia Digital Arrival Card (MDAC) is the online arrival form of the Immigration Department of Malaysia. Submit it only on the official portal.",
  facts=[
   ("Official portal", A(MY_MAIN, "imigresen-online.imi.gov.my/mdac/main") + " (Immigration Department of Malaysia)."),
   ("Cost", "Free. The Immigration Department of Malaysia has said MDAC submission is free of charge."),
   ("When to submit", "Within 3 days before you arrive in Malaysia. The official registration form says the trip must be within 3 days, including the date of submission."),
   ("Visa?", "No. MDAC is an arrival card, not a visa. Visa applications are separate."),
  ],
  sections=[
   ("Who must submit", "<p>The official infographic says all foreign citizens travelling to Malaysia must complete the MDAC, except:</p><ul class=\"list-disc pl-5 space-y-1\"><li>Malaysian permanent residents</li><li>Diplomatic and official passport holders</li><li>Long-term pass holders</li><li>Citizens of Singapore</li><li>General Certificate of Identity (GCI) holders of Brunei Darussalam</li><li>Brunei Malaysia Frequent Traveller Facility holders</li><li>Thailand Border Pass holders</li><li>Indonesia Cross-Border Travel Document (PLB) holders</li></ul>"),
   ("At the airport", "<p>Step 1: complete and submit the MDAC within 3 days before you arrive in Malaysia. Step 2: when you arrive, show your MDAC registration and verify your passport at the immigration counter.</p><p>The Immigration Department&#x27;s website also has a notice headed &quot;MDAC can now be filled directly through the MyNIISe app&quot;. See the " + A(MY_APP, "official notice") + ".</p>"),
   ("Free only on the official portal — beware of paid websites", "<p>The Immigration Department of Malaysia has warned about fraudulent websites and misleading links that may charge fees or misuse your personal information, and gives the official MDAC portal as " + A(MY_MAIN, "imigresen-online.imi.gov.my/mdac/main") + ". Check the web address before you enter any details. Source: the Immigration Department of Malaysia&#x27;s official X account (@imigresenmy).</p>"),
   ("Cash reminder from the official page", "<p>The official MDAC page reminds travellers that carrying cash or bearer negotiable instruments of more than USD 10,000 (equivalent) must be declared to customs. Carrying more than USD 10,000 (equivalent) in Malaysian Ringgit needs permission from Bank Negara Malaysia.</p>"),
   ("Bangladeshi passport holders", "<p>Bangladesh is not on the official exemption list above, so Bangladeshi passport holders must submit the MDAC before arriving. The MDAC does not replace a visa. Malaysia&#x27;s official eVISA site is " + A(MY_VISA, "malaysiavisa.imi.gov.my") + "; check the visa rules for your passport there before you book.</p>"),
  ],
  faq=[
   ("Is the MDAC a visa?", "No. It is a digital arrival card. Visa applications are separate and are made on the official visa channels."),
   ("How much does the MDAC cost?", "Nothing. The Immigration Department of Malaysia has said MDAC submission is free of charge."),
   ("When should I submit the MDAC?", "Within 3 days before you arrive in Malaysia."),
   ("Who does not need to submit the MDAC?", "The official exemption list includes Malaysian permanent residents, diplomatic and official passport holders, long-term pass holders and citizens of Singapore. See the full list above."),
  ],
  sources=[(MY_MAIN,"Immigration Department of Malaysia — MDAC portal and infographics"),(MY_REG,"MDAC registration form (3-day rule)"),(MY_APP,"Immigration Department — MyNIISe app notice")],
 ),
 bn=dict(
  intro="মালয়েশিয়া ডিজিটাল অ্যারাইভাল কার্ড (MDAC) হলো মালয়েশিয়ার ইমিগ্রেশন বিভাগের অনলাইন অ্যারাইভাল ফর্ম। শুধু অফিসিয়াল পোর্টালে জমা দিন।",
  facts=[
   ("অফিসিয়াল পোর্টাল", A(MY_MAIN, "imigresen-online.imi.gov.my/mdac/main") + " (মালয়েশিয়ার ইমিগ্রেশন বিভাগ)।"),
   ("খরচ", "বিনামূল্যে। মালয়েশিয়ার ইমিগ্রেশন বিভাগ জানিয়েছে, MDAC জমা দেওয়া বিনামূল্যে।"),
   ("কখন জমা দেবেন", "মালয়েশিয়ায় পৌঁছানোর আগের ৩ দিনের মধ্যে। অফিসিয়াল রেজিস্ট্রেশন ফর্মে লেখা আছে, ভ্রমণ জমা দেওয়ার তারিখসহ ৩ দিনের মধ্যে হতে হবে।"),
   ("এটা কি ভিসা?", "না। MDAC একটি অ্যারাইভাল কার্ড, ভিসা নয়। ভিসার আবেদন আলাদা।"),
  ],
  sections=[
   ("কাদের জমা দিতে হবে", "<p>অফিসিয়াল ইনফোগ্রাফিক অনুযায়ী মালয়েশিয়াগামী সব বিদেশি নাগরিককে MDAC পূরণ করতে হবে। শুধু এঁরা বাদ:</p><ul class=\"list-disc pl-5 space-y-1\"><li>মালয়েশিয়ার স্থায়ী বাসিন্দা</li><li>কূটনৈতিক ও অফিসিয়াল পাসপোর্টধারী</li><li>লং-টার্ম পাসধারী</li><li>সিঙ্গাপুরের নাগরিক</li><li>ব্রুনাই দারুসসালামের জেনারেল সার্টিফিকেট অব আইডেন্টিটি (GCI) ধারী</li><li>ব্রুনাই-মালয়েশিয়া ফ্রিকোয়েন্ট ট্র্যাভেলার ফ্যাসিলিটি ধারী</li><li>থাইল্যান্ড বর্ডার পাসধারী</li><li>ইন্দোনেশিয়া ক্রস-বর্ডার ট্র্যাভেল ডকুমেন্ট (PLB) ধারী</li></ul>"),
   ("বিমানবন্দরে", "<p>ধাপ ১: মালয়েশিয়ায় পৌঁছানোর আগের ৩ দিনের মধ্যে MDAC পূরণ করে জমা দিন। ধাপ ২: পৌঁছে ইমিগ্রেশন কাউন্টারে MDAC রেজিস্ট্রেশন দেখান এবং পাসপোর্ট যাচাই করান।</p><p>ইমিগ্রেশন বিভাগের ওয়েবসাইটে &quot;MDAC can now be filled directly through the MyNIISe app&quot; শিরোনামের একটি নোটিশও আছে। দেখুন " + A(MY_APP, "অফিসিয়াল নোটিশ") + "।</p>"),
   ("শুধু অফিসিয়াল পোর্টালে বিনামূল্যে — টাকা চাওয়া ওয়েবসাইট থেকে সাবধান", "<p>মালয়েশিয়ার ইমিগ্রেশন বিভাগ সতর্ক করেছে, প্রতারণামূলক ওয়েবসাইট ও বিভ্রান্তিকর লিংক ফি নিতে বা আপনার ব্যক্তিগত তথ্যের অপব্যবহার করতে পারে। অফিসিয়াল MDAC পোর্টাল হলো " + A(MY_MAIN, "imigresen-online.imi.gov.my/mdac/main") + "। কোনো তথ্য দেওয়ার আগে ওয়েব ঠিকানা মিলিয়ে নিন। সূত্র: মালয়েশিয়ার ইমিগ্রেশন বিভাগের অফিসিয়াল X অ্যাকাউন্ট (@imigresenmy)।</p>"),
   ("নগদ টাকা নিয়ে অফিসিয়াল সতর্কতা", "<p>অফিসিয়াল MDAC পাতায় মনে করিয়ে দেওয়া হয়েছে: ১০,০০০ মার্কিন ডলারের সমমানের বেশি নগদ টাকা বা বিয়ারার নেগোশিয়েবল ইন্সট্রুমেন্ট সঙ্গে থাকলে কাস্টমসে ঘোষণা দিতে হবে। ১০,০০০ মার্কিন ডলারের সমমানের বেশি মালয়েশিয়ান রিঙ্গিত বহন করতে ব্যাংক নেগারা মালয়েশিয়ার অনুমতি লাগে।</p>"),
   ("বাংলাদেশি পাসপোর্টধারীদের জন্য", "<p>উপরের অফিসিয়াল ছাড়ের তালিকায় বাংলাদেশ নেই, তাই বাংলাদেশি পাসপোর্টধারীদের পৌঁছানোর আগে MDAC জমা দিতে হবে। MDAC ভিসার বিকল্প নয়। মালয়েশিয়ার অফিসিয়াল eVISA সাইট হলো " + A(MY_VISA, "malaysiavisa.imi.gov.my") + "; বুকিংয়ের আগে সেখানে আপনার পাসপোর্টের ভিসার নিয়ম দেখে নিন।</p>"),
  ],
  faq=[
   ("MDAC কি ভিসা?", "না। এটি একটি ডিজিটাল অ্যারাইভাল কার্ড। ভিসার আবেদন আলাদা এবং অফিসিয়াল ভিসা মাধ্যমে করতে হয়।"),
   ("MDAC জমা দিতে কত টাকা লাগে?", "কোনো টাকা লাগে না। মালয়েশিয়ার ইমিগ্রেশন বিভাগ জানিয়েছে, MDAC জমা দেওয়া বিনামূল্যে।"),
   ("MDAC কখন জমা দেব?", "মালয়েশিয়ায় পৌঁছানোর আগের ৩ দিনের মধ্যে।"),
   ("কাদের MDAC জমা দিতে হয় না?", "অফিসিয়াল ছাড়ের তালিকায় আছেন মালয়েশিয়ার স্থায়ী বাসিন্দা, কূটনৈতিক ও অফিসিয়াল পাসপোর্টধারী, লং-টার্ম পাসধারী এবং সিঙ্গাপুরের নাগরিক। পূর্ণ তালিকা উপরে দেখুন।"),
  ],
 ),
))

# ---------------------------------------------------------------- India
PAGES.append(dict(
 slug="india-e-arrival", short="e-Arrival",
 title="India e-Arrival Card (Free) and Air Suvidha Guide — Official Rules | ভারত e-Arrival কার্ড",
 desc="India e-Arrival Card: free on the official Indian Immigration site, mandatory for foreign passport holders, submit within 72 hours before arrival, not a visa. Air Suvidha explained. ভারতের e-Arrival কার্ডের নিয়ম বাংলায়।",
 crumb="India e-Arrival Card",
 h1_en="India e-Arrival Card and Air Suvidha Guide", h1_bn="ভারত e-Arrival কার্ড ও Air Suvidha গাইড",
 related_en=[("/dhaka-to-kolkata-cheap-ticket/","Dhaka to Kolkata cheap ticket guide"),("/dhaka-to-delhi-cheap-ticket/","Dhaka to Delhi cheap ticket guide"),("/bn/dhaka-to-kolkata-cheap-ticket/","ঢাকা থেকে কলকাতা সস্তা টিকিট (বাংলা)")],
 en=dict(
  intro="Before you arrive in India there are two separate official online forms: the e-Arrival Card from the Bureau of Immigration and the Air Suvidha self-declaration form. Use only the official portals below.",
  facts=[
   ("e-Arrival Card", A(IN_EARR, "indianvisaonline.gov.in/earrival") + " (Indian Immigration)."),
   ("Cost", "The e-Arrival Card is free. The official page says &quot;It is free of cost service of Indian Immigration&quot;."),
   ("When to submit", "Within 72 hours before you arrive in India."),
   ("Visa?", "No. The official form says &quot;This is for arrival information, not a visa&quot;."),
  ],
  sections=[
   ("e-Arrival Card: who must submit", "<p>The Bureau of Immigration, India, has said the e-Arrival Card is mandatory for all foreign passport holders entering India, and should be filled online within 72 hours before arrival. With it you do not need to fill a physical disembarkation card on arrival. Source for the 72-hour rule and who must submit: the Bureau of Immigration, India (official announcement on its X account, @BOIndiaOfficial).</p>"),
   ("Air Suvidha Self Declaration Form", "<p>This is a separate form on the " + A(IN_AIR, "official Air Suvidha portal") + ". The portal says it is to be mandatorily filled by all international arriving passengers to India, on behalf of the Ministry of Health &amp; Family Welfare. You can fill it up to 72 hours before arriving, and you can correct a mistake until your arrival date and time. The portal also advises passengers to check the latest guidelines from the state APHOs or the airline before travelling.</p>"),
   ("Free only on the official portals — beware of look-alike websites", "<p>The Bureau of Immigration says to apply only on the official portal for the e-Arrival Card, and the official page says it is free. If a website asks for payment for the e-Arrival Card, it is not the official portal. Type " + A(IN_EARR, "indianvisaonline.gov.in/earrival") + " and " + A(IN_AIR, "airsuvidha.civilaviation.gov.in") + " yourself.</p>"),
   ("Bangladeshi passport holders", "<p>The e-Arrival Card is for all foreign passport holders, so it applies to Bangladeshi passport holders as well. It is not a visa. Get your visa separately from official Indian government sources before you book.</p>"),
  ],
  faq=[
   ("Is the India e-Arrival Card a visa?", "No. The official form says it is for arrival information, not a visa."),
   ("How much does the e-Arrival Card cost?", "Nothing. The official page says it is a free of cost service of Indian Immigration."),
   ("When should I fill in the e-Arrival Card?", "Within 72 hours before you arrive in India."),
   ("Is Air Suvidha the same as the e-Arrival Card?", "No. They are two separate official forms with separate portals. The e-Arrival Card is from the Bureau of Immigration; Air Suvidha is the self-declaration form for international arriving passengers."),
  ],
  sources=[(IN_EARR,"Indian Immigration — e-Arrival Card portal"),(IN_AIR,"Air Suvidha — official portal")],
 ),
 bn=dict(
  intro="ভারতে পৌঁছানোর আগে দুটি আলাদা অফিসিয়াল অনলাইন ফর্ম আছে: ব্যুরো অব ইমিগ্রেশনের e-Arrival Card এবং Air Suvidha সেলফ-ডিক্লারেশন ফর্ম। শুধু নিচের অফিসিয়াল পোর্টাল ব্যবহার করুন।",
  facts=[
   ("e-Arrival Card", A(IN_EARR, "indianvisaonline.gov.in/earrival") + " (ভারতীয় ইমিগ্রেশন)।"),
   ("খরচ", "e-Arrival Card বিনামূল্যে। অফিসিয়াল পাতায় লেখা &quot;It is free of cost service of Indian Immigration&quot;।"),
   ("কখন জমা দেবেন", "ভারতে পৌঁছানোর আগের ৭২ ঘণ্টার মধ্যে।"),
   ("এটা কি ভিসা?", "না। অফিসিয়াল ফর্মে লেখা &quot;This is for arrival information, not a visa&quot;।"),
  ],
  sections=[
   ("e-Arrival Card: কাদের জমা দিতে হবে", "<p>ভারতের ব্যুরো অব ইমিগ্রেশন জানিয়েছে, ভারতে ঢোকা সব বিদেশি পাসপোর্টধারীর জন্য e-Arrival Card বাধ্যতামূলক এবং পৌঁছানোর আগের ৭২ ঘণ্টার মধ্যে অনলাইনে পূরণ করতে হবে। এটি পূরণ করলে পৌঁছে আলাদা কাগজের কার্ড (disembarkation card) পূরণ করতে হয় না। ৭২ ঘণ্টার নিয়ম ও কাদের জমা দিতে হবে, তার সূত্র: ব্যুরো অব ইমিগ্রেশন, ভারত (তাদের X অ্যাকাউন্ট @BOIndiaOfficial-এর অফিসিয়াল ঘোষণা)।</p>"),
   ("Air Suvidha সেলফ-ডিক্লারেশন ফর্ম", "<p>এটি একটি আলাদা ফর্ম, " + A(IN_AIR, "অফিসিয়াল Air Suvidha পোর্টালে") + " পূরণ করতে হয়। পোর্টালে লেখা আছে, ভারতে আসা সব আন্তর্জাতিক যাত্রীকে এটি অবশ্যই পূরণ করতে হবে; এটি স্বাস্থ্য ও পরিবার কল্যাণ মন্ত্রণালয়ের পক্ষে নেওয়া হচ্ছে। পৌঁছানোর ৭২ ঘণ্টা আগে থেকে পূরণ করা যায়, আর ভুল হলে পৌঁছানোর তারিখ ও সময় পর্যন্ত ঠিক করা যায়। যাত্রার আগে রাজ্যের APHO বা এয়ারলাইনের সর্বশেষ নির্দেশনা দেখে নিতেও পোর্টাল পরামর্শ দিয়েছে।</p>"),
   ("শুধু অফিসিয়াল পোর্টালে বিনামূল্যে — নকল ওয়েবসাইট থেকে সাবধান", "<p>ব্যুরো অব ইমিগ্রেশন বলছে, e-Arrival Card শুধু অফিসিয়াল পোর্টালে আবেদন করতে হবে, আর অফিসিয়াল পাতায় লেখা এটি বিনামূল্যে। কোনো ওয়েবসাইট e-Arrival Card-এর জন্য টাকা চাইলে সেটি অফিসিয়াল পোর্টাল নয়। " + A(IN_EARR, "indianvisaonline.gov.in/earrival") + " ও " + A(IN_AIR, "airsuvidha.civilaviation.gov.in") + " ঠিকানা নিজে টাইপ করে খুলুন।</p>"),
   ("বাংলাদেশি পাসপোর্টধারীদের জন্য", "<p>e-Arrival Card সব বিদেশি পাসপোর্টধারীর জন্য, তাই বাংলাদেশি পাসপোর্টধারীদের জন্যও প্রযোজ্য। এটি ভিসা নয়। বুকিংয়ের আগে ভারত সরকারের অফিসিয়াল সূত্র থেকে ভিসা আলাদাভাবে নিন।</p>"),
  ],
  faq=[
   ("ভারতের e-Arrival Card কি ভিসা?", "না। অফিসিয়াল ফর্মে লেখা আছে এটি অ্যারাইভাল তথ্যের জন্য, ভিসা নয়।"),
   ("e-Arrival Card-এর খরচ কত?", "কোনো খরচ নেই। অফিসিয়াল পাতায় লেখা এটি ভারতীয় ইমিগ্রেশনের বিনামূল্যের সেবা।"),
   ("e-Arrival Card কখন পূরণ করব?", "ভারতে পৌঁছানোর আগের ৭২ ঘণ্টার মধ্যে।"),
   ("Air Suvidha কি e-Arrival Card-এর মতোই?", "না। এ দুটি আলাদা অফিসিয়াল ফর্ম, পোর্টালও আলাদা। e-Arrival Card ব্যুরো অব ইমিগ্রেশনের; Air Suvidha আন্তর্জাতিক যাত্রীদের সেলফ-ডিক্লারেশন ফর্ম।"),
  ],
 ),
))

NOTE_EN = "Rules can change. Check the official site again before you travel. Cheap Ticket Finder is not a government body and does not submit arrival cards for you."
NOTE_BN = "নিয়ম বদলাতে পারে। যাত্রার আগে অফিসিয়াল সাইটে আবার দেখে নিন। Cheap Ticket Finder কোনো সরকারি সংস্থা নয় এবং আপনার হয়ে অ্যারাইভাল কার্ড জমা দেয় না।"
OTHERS = {
 "singapore-arrival-card": ("Singapore Arrival Card", "সিঙ্গাপুর SGAC"),
 "thailand-arrival-card": ("Thailand TDAC", "থাইল্যান্ড TDAC"),
 "malaysia-arrival-card": ("Malaysia MDAC", "মালয়েশিয়া MDAC"),
 "india-e-arrival": ("India e-Arrival", "ভারত e-Arrival"),
}

def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))

def block(lang, d, p):
    bn = lang == "bn"
    t = d
    out = []
    out.append('<section id="%s" lang="%s" class="space-y-4" aria-labelledby="h-%s">' % ("bangla" if bn else "english", lang, lang))
    out.append('<h2 id="h-%s" class="text-lg font-black text-sky-400">%s</h2>' % (lang, p["h1_bn"] if bn else p["h1_en"]))
    out.append("<p>%s</p>" % t["intro"])
    out.append('<div class="qf" role="note"><h3 class="font-bold text-white">%s</h3><dl>' % ("এক নজরে" if bn else "Quick facts"))
    for k, v in t["facts"]:
        out.append("<dt>%s</dt><dd>%s</dd>" % (k, v))
    out.append("</dl></div>")
    for h, body in t["sections"]:
        out.append('<h2 class="text-base font-bold text-sky-400">%s</h2>' % h)
        out.append(body)
    out.append('<h2 class="text-base font-bold text-sky-400">%s</h2>' % ("সাধারণ প্রশ্ন (FAQ)" if bn else "FAQ"))
    for q, a in t["faq"]:
        out.append('<h3 class="font-bold text-white">%s</h3><p>%s</p>' % (q, a))
    out.append("<p><strong>%s</strong> %s</p>" % (CHECKED_BN if bn else CHECKED_EN + ".", NOTE_BN if bn else NOTE_EN))
    out.append("</section>")
    return "\n            ".join(out)

def main():
    src = open(os.path.join(ROOT, "dhaka-to-singapore-cheap-ticket", "index.html"), encoding="utf-8").read()
    head_start = src.index('    <link rel="stylesheet" href="https://cdnjs.cloudflare.com')
    head_end = src.index("</head>")
    shared_head = src[head_start:head_end]
    header_start = src.index('<header class="text-center mb-6">')
    logo = re.search(r'<a href="/" aria-label="Cheap Ticket Finder home".*?</a>', src[header_start:], re.S).group(0)
    footer = src[src.index("<footer"):]
    for p in PAGES:
        url = "%s/%s/" % (SITE, p["slug"])
        faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": []}
        for lang in ("en", "bn"):
            for q, a in p[lang]["faq"]:
                faq_ld["mainEntity"].append({"@type": "Question", "name": strip_tags(q), "inLanguage": lang, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}})
        bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["crumb"], "item": url}]}
        title = html.escape(p["title"], quote=True)
        desc = html.escape(p["desc"], quote=True)
        others = " · ".join(L("/%s/" % s, "%s / %s" % (e, b)) for s, (e, b) in OTHERS.items() if s != p["slug"])
        related = " · ".join(L(u, t) for u, t in p["related_en"])
        srcs = "".join('<li>%s</li>' % A(u, html.escape(t)) for u, t in p["en"].get("sources", []))
        if not srcs:
            srcs = ""
        meta = (
            '<!DOCTYPE html>\n<html lang="en">\n<head>\n    <meta charset="UTF-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
            '    <title>%s</title>\n    <meta name="description" content="%s">\n    <meta name="robots" content="index, follow">\n'
            '    <link rel="canonical" href="%s">\n'
            '    <meta property="og:type" content="article">\n    <meta property="og:site_name" content="Cheap Ticket Finder">\n    <meta property="og:url" content="%s">\n'
            '    <meta property="og:title" content="%s">\n    <meta property="og:description" content="%s">\n'
            '    <meta property="og:image" content="%s/assets/og-image.png">\n    <meta property="og:image:width" content="1200">\n    <meta property="og:image:height" content="630">\n    <meta property="og:image:type" content="image/png">\n    <meta property="og:image:alt" content="Cheap Ticket Finder">\n'
            '    <meta name="twitter:card" content="summary_large_image">\n    <meta name="twitter:image" content="%s/assets/og-image.png">\n    <meta name="twitter:title" content="%s">\n    <meta name="twitter:description" content="%s">\n'
            '    <script type="application/ld+json">%s</script>\n    <script type="application/ld+json">%s</script>\n'
        ) % (title, desc, url, url, title, desc, SITE, SITE, title, desc,
             json.dumps(faq_ld, ensure_ascii=False), json.dumps(bc, ensure_ascii=False))
        style = ('    <style>\n        .qf{background:rgba(255,255,255,.62);border:1px solid rgba(201,162,75,.45);border-radius:14px;padding:12px 14px}\n'
                 '        .qf dl{margin:8px 0 0}.qf dt{font-weight:800;color:#0c4a6e;margin-top:8px}.qf dd{margin:2px 0 0}\n'
                 '        .guide-jump{display:inline-flex;border:1px solid rgba(201,162,75,.6);border-radius:999px;overflow:hidden;background:rgba(255,255,255,.75);font-size:13px;font-weight:700}\n'
                 '        .guide-jump a{padding:6px 14px;color:#0c4a6e;text-decoration:none}.guide-jump a+a{border-left:1px solid rgba(201,162,75,.45)}\n'
                 '        .guide-checked{display:inline-block;margin-top:8px;padding:3px 10px;border-radius:999px;background:rgba(255,255,255,.7);color:#0c4a6e;font-weight:700;font-size:12px}\n'
                 '        @media (max-width:420px){.qf{padding:10px 11px}}\n    </style>\n')
        body = (
            '</head>\n<body class="bg-amber-50 text-slate-800 min-h-screen pb-16 antialiased hero-glow">\n'
            '    <div class="max-w-3xl mx-auto px-3 sm:px-6 py-5 sm:py-8">\n'
            '        <header class="text-center mb-6">\n            %s\n'
            '            <h1 class="text-3xl sm:text-4xl font-black text-white tracking-tight">%s</h1>\n'
            '            <p class="text-slate-400 text-base sm:text-lg mt-1 font-bold" lang="bn">%s</p>\n'
            '            <p><span class="guide-checked">%s · %s</span></p>\n'
            '            <p class="mt-3"><span class="guide-jump" aria-label="Language"><a href="#english" lang="en">English</a><a href="#bangla" lang="bn">বাংলা</a></span></p>\n'
            '        </header>\n'
            '        <main class="glass-card p-4 sm:p-6 rounded-2xl mb-6 text-sm leading-6 text-slate-300 space-y-4">\n'
            '            %s\n            <hr style="border-color:rgba(201,162,75,.45)">\n            %s\n'
            '            <h2 class="text-base font-bold text-sky-400">Official sources / অফিসিয়াল সূত্র</h2>\n            <ul class="list-disc pl-5 space-y-1">%s</ul>\n'
            '            <p>Related / সংশ্লিষ্ট: %s</p>\n            <p>Other arrival cards / অন্যান্য অ্যারাইভাল কার্ড: %s</p>\n'
            '        </main>\n        '
        ) % (logo, p["h1_en"], p["h1_bn"], CHECKED_EN, "১১ ডিসেম্বর ২০২৬ (Asia/Dhaka)", block("en", p["en"], p), block("bn", p["bn"], p), srcs, related, others)
        page = meta + shared_head.split('<link rel="stylesheet" href="/assets/tailwind.css?v=t107">')[0].rstrip() + "\n" + style
        # keep the rest of the shared head (tailwind, icons, manifest, ads loader, theme) in original order
        rest = '<link rel="stylesheet" href="/assets/tailwind.css?v=t107">' + shared_head.split('<link rel="stylesheet" href="/assets/tailwind.css?v=t107">')[1]
        page += "    " + rest.rstrip() + "\n" + body + footer
        out_dir = os.path.join(ROOT, p["slug"])
        os.makedirs(out_dir, exist_ok=True)
        open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(page)
        print("wrote", p["slug"], len(page))

if __name__ == "__main__":
    main()
