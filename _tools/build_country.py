#!/usr/bin/env python3
"""Builds the Bangladesh consulting page in English and Bangla.
Run from the repo root:  python3 _tools/build_country.py
Pages: /pastry-consultant-bangladesh/ (bn, default) and /pastry-consultant-bangladesh/en/ (en)
Old /bn/pastry-consultant-bangladesh/ is a redirect stub to the Bangla page.
"""
import json, os, urllib.parse

SITE = "https://chefariyan.com"
WA = "966580369396"

def wa(msg):
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(msg, safe="")

PERSON = {"@type": "Person", "@id": SITE + "/#person", "name": "Anisur Rahman Ariyan", "alternateName": "Ariyan Ahmed",
          "jobTitle": "Head Chef, Pastry & Bakery", "nationality": "Bangladeshi",
          "image": SITE + "/img/chef-anisur-rahman-ariyan-2.jpg", "url": SITE + "/",
          "worksFor": {"@type": "Organization", "name": "Dessert Rebels, Indigo Beach Resort"},
          "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": n, "recognizedBy": {"@type": "Organization", "name": "ICI International Culinary Institute"}}
                            for n in ("Bakery, Pastry & Patisserie (36 hours)", "Cake Course (18 hours)", "Dessert Course (18 hours)")],
          "email": "contact" + "@" + "chefariyan.com",
          "sameAs": ["https://www.linkedin.com/in/chefariyan", "https://www.instagram.com/anisur_rahman_ariyan_"]}

CERTS = [("Course-Certificate-1.pdf", "Online · 36 hours · April 2025"), ("Course-Certificate-3.pdf", "Online · 18 hours · April 2026"), ("Course-Certificate-2.pdf", "Online · 18 hours · June 2026")]
CERTS_BN = ["অনলাইন · ৩৬ ঘণ্টা · এপ্রিল ২০২৫", "অনলাইন · ১৮ ঘণ্টা · এপ্রিল ২০২৬", "অনলাইন · ১৮ ঘণ্টা · জুন ২০২৬"]
VIDEOS = ["mango", "croissant-cut", "cloud"]
EMAIL = "contact" + "@" + "chefariyan.com"
PHONE = "+966 58 036 9396"
INSTA = ("https://www.instagram.com/anisur_rahman_ariyan_", "@anisur_rahman_ariyan_")
LINKEDIN = ("https://www.linkedin.com/in/chefariyan", "Anisur Rahman Ariyan")

EN = dict(
    lang="en", path="pastry-consultant-bangladesh/en/", alt_path="pastry-consultant-bangladesh/", alt_label="বাংলা", alt_lang="bn",
    title="Pastry & Bakery Consultant in Bangladesh | Chef Ariyan",
    desc="Pastry & bakery consultant in Bangladesh: pre-opening setup, croissants, modern desserts, recipes and team training for cafés, bakeries and hotels.",
    og_title="Pastry & Bakery Consultant in Bangladesh | Chef Anisur Rahman Ariyan",
    og_desc="European-style cakes, croissants and modern desserts for restaurants, cafés and bakeries in Bangladesh. Recipes, team training and pre-opening support.",
    back="← Full portfolio", eyebrow="Consulting · Dhaka & across Bangladesh",
    h1="Pastry & Bakery Consultant in Bangladesh",
    sub="Specialist in French viennoiserie & modern European pastry",
    lead="I am Chef Anisur Rahman Ariyan (Ariyan Ahmed), a Bangladeshi Head Chef – Pastry & Bakery at Dessert Rebels, Indigo Beach Resort in Jeddah, trained by Dutch pastry chefs. I can help restaurants, cafés, bakeries and hotels in Bangladesh create French viennoiserie, modern European desserts and premium café cakes, with recipes and training their own team can follow every day.",
    cta="Discuss your project on WhatsApp", cta_msg="Hello Chef Ariyan, I would like to discuss a pastry/bakery consulting project in Bangladesh.",
    portrait_alt="Chef Anisur Rahman Ariyan (Ariyan Ahmed), pastry and bakery consultant for Bangladesh",
    stats=[("~10", "years in pastry & bakery"), ("12", "chefs in my team"), ("5", "languages I work in"), ("3", "ICI certificates")],
    why_eb="Why work with me", why_h="International standards, local understanding",
    why=[("Started in Dhaka", "My career began at Noor Bakery Pastry and Boutique Cafe in Dhaka, so I know local kitchens, ingredients and customers."),
         ("Head Chef in Saudi Arabia", "I lead a team of 12 chefs across pastry, bakery and breakfast at a resort in Jeddah."),
         ("Trained by Dutch pastry chefs", "Hands-on training in viennoiserie and modern desserts with Peter Remmelzwaal and Roel Wagenaar."),
         ("Built for business", "Food costing, menu calorie calculations, recipe standards and SOPs, not just beautiful products.")],
    sp_eb="My specialty", sp_h="French & European pastry, made for Bangladesh",
    sp_lead="This is what I am trained in and what can set your menu apart: classic French techniques and modern European pastry, adapted to local ingredients and customers.",
    sp=[("k003", "French viennoiserie", "Butter croissants, pain au chocolat, bi-colour croissants, Danish and brioche from properly laminated dough."),
        ("p085", "Modern French patisserie", "Entremets, mirror glazes, mousse cakes, tarts, mille-feuille and velvet-finished desserts."),
        ("p089", "Showpiece & trompe-l’œil desserts", "Sculpted and trompe-l’œil fruit desserts for premium menus and events."),
        ("c002", "European café cakes & bread", "San Sebastian (Basque) cheesecake, babka, travel cakes and artisan sourdough.")],
    also_h="I also cover", also="celebration and layer cakes · cookies · hotel breakfast items · popular local café items",
    tr_eb="Professional training", tr_h="Trained by European pastry chefs",
    tr_p="At Dessert Rebels I trained hands-on in viennoiserie and modern desserts with two Dutch pastry chefs. The same methods, from laminated croissant dough to glazed entremets, are what I bring to your kitchen.",
    mentors=[("Netherlands", "Chef Roel Wagenaar", "Viennoiserie expert · international masterclasses · owner of Holy Sweets"),
             ("Netherlands", "Chef Peter Remmelzwaal", "Sweet chef at Veliche Gourmet · member of the Dutch Pastry Team")],
    tr_alt1="Chef Ariyan with Chef Peter Remmelzwaal and Chef Roel Wagenaar at Dessert Rebels", tr_cap1="With Chef Peter Remmelzwaal (left) and Chef Roel Wagenaar (right) at Dessert Rebels, Jeddah.",
    tr_alt2="Chef Ariyan with the visiting Dutch pastry chefs beside the showpiece desserts they made together", tr_cap2="With the visiting chefs, beside the showpiece desserts we made together.",
    pk_eb="Consulting packages", pk_h="Choose what your business needs",
    pk_lead="Every package is tailored to your kitchen. Scope, timeline and fee are agreed after a first conversation.",
    best="Best for", ask="Ask on WhatsApp",
    pk=[("01", "On-site · 2–7 days", "Recipe & team training", "Bakeries and cafés that want to add croissants or European-style cakes",
         ["New signature products for your menu", "Hands-on training for your team", "Written recipes in grams, step by step"], "Recipe & team training"),
        ("02", "Online or on-site", "Menu development", "Cafés and restaurants planning a new pastry, bakery or dessert menu",
         ["Product ideas that suit your customers", "Recipe testing and tasting", "Food costing & calories per item"], "Menu development"),
        ("03", "Project-based", "Pre-opening support", "New cafés, bakeries and hotel outlets before opening",
         ["Kitchen workflow & equipment guidance", "Full menu, recipes & standards", "Team training & support at opening"], "Pre-opening support"),
        ("04", "Online · video call", "Remote consulting", "Owners who need fast expert help without a visit",
         ["Menu & recipe review", "Recipe troubleshooting", "Costing & SOP guidance"], "Remote consulting")],
    po=dict(eb="Pre-opening", h="From empty kitchen to opening day",
        lead="For new cafés, bakeries, restaurants and hotel outlets in Bangladesh. I set up your pastry and bakery section step by step, so your team opens with tested recipes, clear standards and a daily routine that works. Best started 6–8 weeks before opening.",
        steps=[("Concept & menu", "A product list that fits your concept, customers and price point."),
               ("Kitchen & equipment", "Workflow advice, an equipment and small-tools list, and an ingredient and supplier list."),
               ("Recipes & costing", "Standard recipes in grams, food cost and portion sizes, and recipe cards."),
               ("Team & training", "Who to hire for each role, hands-on training and a daily production plan."),
               ("Trials & opening", "Trial runs and tastings, then on-site support in the opening week (subject to availability).")],
        why_b="Why me:", why="I run a 12-chef pastry, bakery and breakfast kitchen every day. A new kitchen needs the same systems from day one: recipes in grams, production plans, costing, hygiene and training.",
        cta="Plan your opening on WhatsApp", msg="Hello Chef Ariyan, I am opening a new business in Bangladesh and would like to ask about Pre-opening Setup."),
    pk_msg="Hello Chef Ariyan, I would like to ask about the {} package for my business in Bangladesh.",
    swipe="Swipe to see more →",
    dl_eb="What you receive", dl_h="Clear results, written down",
    dl=[("Recipe book", "Every product in grams, with steps and finishing notes."), ("Costing & calorie sheet", "Food cost and calories for each menu item."),
        ("Hands-on training", "Your team practises each product until it is consistent."), ("Production plan & SOPs", "Daily production, storage and quality checks."),
        ("Follow-up support", "Answers to your questions after the project, as agreed in your plan.")],
    vid_eb="Behind the work", vid_h="Craft in motion",
    vids=["Mango trompe-l’œil — glaze, spray, finish", "Croissant — the honeycomb inside", "Cloud cake — pour, dust, cut"],
    ph_eb="My work", ph_h="Products I can teach your team",
    photos=[("k003", "Red bi-colour croissants", "Bi-colour croissants"), ("p085", "Violet glazed entremet", "Glazed entremets"),
            ("c002", "San Sebastian cheesecakes", "San Sebastian cheesecakes"), ("p087", "Caramel mille-feuille", "Mille-feuille"),
            ("p089", "Mango entremet, cross-section", "Modern desserts"), ("k002", "Croissant honeycomb crumb", "Laminated dough")],
    all_photos="See all 215 photos",
    ce_eb="Certificates", ce_h="Online professional courses from ICI",
    certs=["Bakery, Pastry & Patisserie", "Cake Course", "Dessert Course"], cert_meta=[m for _, m in CERTS],
    ce_org="ICI International Culinary Institute", ce_view="View certificate →",
    ca_eb="Career", ca_h="From Dhaka to Jeddah",
    career=[("2017 – 2022", "Dhaka, Bangladesh", "Bakery trainer at Noor Bakery Pastry, then Pastry & Bakery Commis at Boutique Cafe"),
            ("2022 – 2024", "Madinah & Riyadh", "Mövenpick Hotel Anwar Al Madinah, then BK Boutique, Riyadh"),
            ("2024 – 2025", "Riyadh", "Pastry & Bakery CDP, Mia’s Kitchen"),
            ("2025 – now", "Jeddah", "Senior CDP, then Head Chef at Dessert Rebels, Indigo Beach Resort")],
    st_eb="How it works", st_h="Simple, clear steps",
    steps=[("Message me", "Tell me your business, city and what you need."), ("First call", "We discuss goals, products and your kitchen."),
           ("Plan & fee", "You get a clear scope, timeline and price."), ("Work together", "Online, or on-site in Bangladesh subject to availability.")],
    fq_eb="Questions", fq_h="Frequently asked",
    faq=[("Do you take consulting projects in Bangladesh?", "Yes. I take on projects with restaurants, cafés, bakeries and hotels in Dhaka and across Bangladesh, online and on-site subject to availability."),
         ("Can you help online if you are in Saudi Arabia?", "Yes. Menu reviews, recipe development, costing and troubleshooting can be done online by video call and WhatsApp. Hands-on training is best done on-site."),
         ("Can you train my team to make croissants and European-style cakes?", "Yes. I train teams on laminated doughs (croissant, pain au chocolat, Danish), entremets and mousse cakes, glazes, cheesecakes, travel cakes and breakfast items, with written recipes in grams."),
         ("What kind of businesses can you help?", "New and existing restaurants, cafés, bakeries, cloud kitchens and hotels that want consistent, premium pastry and bakery products."),
         ("Can you set up a new bakery or café before it opens?", "Yes. I can plan the menu, write recipes in grams with costing, prepare equipment, ingredient and supplier lists, train your team and run trial days, then support you on-site in the opening week, subject to availability. It works best if we start 6–8 weeks before opening."),
         ("How do we start?", "Send a WhatsApp message with your business, city and what you need. We agree scope, timeline and fee after a first call.")],
    rv_eb="Client reviews", rv_h="What clients say", reviews=[],
    end_h="Let’s talk about your project", end_p="Tell me what you are opening or improving. I reply personally on WhatsApp.",
    ct=("Phone / WhatsApp", "Email", "Instagram", "LinkedIn"),
    foot="Head Chef – Pastry & Bakery", bar_portfolio="Portfolio",
    svc_name="Chef Ariyan – Pastry & Bakery Consulting, Bangladesh",
)

BN = dict(
    lang="bn", path="pastry-consultant-bangladesh/", alt_path="pastry-consultant-bangladesh/en/", alt_label="English", alt_lang="en",
    title="বাংলাদেশে পেস্ট্রি ও বেকারি কনসালট্যান্ট | শেফ আরিয়ান",
    desc="বাংলাদেশে পেস্ট্রি ও বেকারি কনসালট্যান্ট: নতুন ক্যাফে, বেকারি ও হোটেলের প্রি-ওপেনিং সেটআপ, ক্রোসাঁ, আধুনিক ডেজার্ট, রেসিপি ও টিম ট্রেনিং।",
    og_title="বাংলাদেশে পেস্ট্রি ও বেকারি কনসালট্যান্ট | শেফ আনিসুর রহমান আরিয়ান",
    og_desc="বাংলাদেশের রেস্টুরেন্ট, ক্যাফে ও বেকারির জন্য ইউরোপিয়ান স্টাইলের কেক, ক্রোসাঁ ও আধুনিক ডেজার্ট। রেসিপি, টিম ট্রেনিং ও ওপেনিংয়ের আগের সাপোর্ট।",
    back="← পুরো পোর্টফোলিও", eyebrow="কনসালটিং · ঢাকা ও সারা বাংলাদেশ",
    h1="বাংলাদেশে পেস্ট্রি ও বেকারি কনসালট্যান্ট",
    sub="ফ্রেঞ্চ ভিয়েনোয়াজরি ও আধুনিক ইউরোপিয়ান পেস্ট্রিতে বিশেষজ্ঞ",
    lead="আমি শেফ আনিসুর রহমান আরিয়ান (আরিয়ান আহমেদ), সৌদি আরবের জেদ্দায় Dessert Rebels, Indigo Beach Resort-এ কর্মরত বাংলাদেশি হেড শেফ (পেস্ট্রি ও বেকারি)। ডাচ পেস্ট্রি শেফদের কাছে প্রশিক্ষণ নিয়েছি। বাংলাদেশের রেস্টুরেন্ট, ক্যাফে, বেকারি ও হোটেলকে ফ্রেঞ্চ ভিয়েনোয়াজরি, আধুনিক ইউরোপিয়ান ডেজার্ট ও প্রিমিয়াম ক্যাফে কেক তৈরিতে সাহায্য করতে পারি — এমন রেসিপি ও ট্রেনিং দিয়ে, যা তাদের টিম প্রতিদিন নিজেরাই অনুসরণ করতে পারবে।",
    cta="WhatsApp-এ প্রজেক্ট নিয়ে কথা বলুন", cta_msg="হ্যালো শেফ আরিয়ান, আমি বাংলাদেশে একটি পেস্ট্রি/বেকারি কনসালটিং প্রজেক্ট নিয়ে কথা বলতে চাই।",
    portrait_alt="শেফ আনিসুর রহমান আরিয়ান (আরিয়ান আহমেদ), বাংলাদেশের জন্য পেস্ট্রি ও বেকারি কনসালট্যান্ট",
    stats=[("~১০", "বছর পেস্ট্রি ও বেকারিতে"), ("১২", "শেফের টিম"), ("৫", "ভাষায় কাজ করি"), ("৩", "ICI সার্টিফিকেট")],
    why_eb="কেন আমার সাথে কাজ করবেন", why_h="আন্তর্জাতিক মান, দেশের বাজারের জ্ঞান",
    why=[("ক্যারিয়ার শুরু ঢাকায়", "ঢাকার Noor Bakery Pastry আর Boutique Cafe-তে কাজ শুরু করেছি, তাই দেশের কিচেন, উপকরণ ও ক্রেতাদের চাহিদা ভালো করে জানি।"),
         ("সৌদি আরবে হেড শেফ", "জেদ্দার একটি রিসোর্টে পেস্ট্রি, বেকারি ও ব্রেকফাস্ট মিলিয়ে ১২ জন শেফের টিম পরিচালনা করি।"),
         ("ডাচ পেস্ট্রি শেফদের কাছে প্রশিক্ষণ", "Peter Remmelzwaal ও Roel Wagenaar-এর কাছে ভিয়েনোয়াজরি আর আধুনিক ডেজার্টে হাতে-কলমে প্রশিক্ষণ।"),
         ("ব্যবসার কথা মাথায় রেখে কাজ", "ফুড কস্টিং, মেনুর ক্যালরি হিসাব, রেসিপির মান আর SOP, শুধু সুন্দর প্রোডাক্ট নয়।")],
    sp_eb="আমার বিশেষত্ব", sp_h="ফ্রেঞ্চ ও ইউরোপিয়ান পেস্ট্রি, বাংলাদেশের জন্য তৈরি",
    sp_lead="এ বিষয়েই আমার প্রশিক্ষণ, আর এটাই আপনার মেনুকে আলাদা করতে পারে: ক্লাসিক ফ্রেঞ্চ টেকনিক ও আধুনিক ইউরোপিয়ান পেস্ট্রি, দেশের উপকরণ ও ক্রেতাদের রুচি অনুযায়ী সাজানো।",
    sp=[("k003", "ফ্রেঞ্চ ভিয়েনোয়াজরি", "সঠিকভাবে ল্যামিনেট করা ডো দিয়ে বাটার ক্রোসাঁ, পাঁ-ও-শোকোলা, বাই-কালার ক্রোসাঁ, ড্যানিশ আর ব্রিওশ।"),
        ("p085", "আধুনিক ফ্রেঞ্চ প্যাটিসেরি", "আঁত্রেমে, মিরর গ্লেজ, মুস কেক, টার্ট, মিল-ফেই আর ভেলভেট ফিনিশের ডেজার্ট।"),
        ("p089", "শোপিস ও ট্রম্প-লয় ডেজার্ট", "প্রিমিয়াম মেনু আর অনুষ্ঠানের জন্য ভাস্কর্যের মতো ডেজার্ট, আর এমন ডেজার্ট যা দেখতে হুবহু আসল ফলের মতো।"),
        ("c002", "ইউরোপিয়ান ক্যাফে কেক ও ব্রেড", "সান সেবাস্তিয়ান (বাস্ক) চিজকেক, বাবকা, ট্রাভেল কেক আর আর্টিজান সাওয়ারডো।")],
    also_h="এছাড়াও যা শেখাই", also="সেলিব্রেশন ও লেয়ার কেক · কুকিজ · হোটেল ব্রেকফাস্ট আইটেম · জনপ্রিয় লোকাল ক্যাফে আইটেম",
    tr_eb="প্রফেশনাল প্রশিক্ষণ", tr_h="ইউরোপিয়ান পেস্ট্রি শেফদের কাছে প্রশিক্ষণ",
    tr_p="Dessert Rebels-এ দুজন ডাচ পেস্ট্রি শেফের কাছে ভিয়েনোয়াজরি (ক্রোসাঁ-জাতীয় পেস্ট্রি) আর আধুনিক ডেজার্টে হাতে-কলমে প্রশিক্ষণ নিয়েছি। ল্যামিনেটেড ক্রোসাঁ ডো থেকে গ্লেজড আঁত্রেমে পর্যন্ত, সেই একই পদ্ধতি আমি আপনার কিচেনে নিয়ে আসি।",
    mentors=[("নেদারল্যান্ডস", "শেফ Roel Wagenaar", "ভিয়েনোয়াজরি বিশেষজ্ঞ · আন্তর্জাতিক মাস্টারক্লাস · Holy Sweets-এর মালিক"),
             ("নেদারল্যান্ডস", "শেফ Peter Remmelzwaal", "Veliche Gourmet-এর সুইট শেফ · ডাচ পেস্ট্রি টিমের সদস্য")],
    tr_alt1="Dessert Rebels-এ শেফ Peter Remmelzwaal ও শেফ Roel Wagenaar-এর সাথে শেফ আরিয়ান", tr_cap1="জেদ্দার Dessert Rebels-এ শেফ Peter Remmelzwaal (বাঁয়ে) ও শেফ Roel Wagenaar-এর (ডানে) সাথে।",
    tr_alt2="অতিথি ডাচ পেস্ট্রি শেফদের সাথে, একসাথে বানানো শোপিস ডেজার্টের পাশে শেফ আরিয়ান", tr_cap2="অতিথি শেফদের সাথে, একসাথে বানানো শোপিস ডেজার্টের পাশে।",
    pk_eb="কনসালটিং প্যাকেজ", pk_h="আপনার ব্যবসার যা দরকার, বেছে নিন",
    pk_lead="প্রতিটি প্যাকেজ আপনার কিচেন অনুযায়ী সাজানো হয়। প্রথম আলোচনার পর কাজের পরিধি, সময়সীমা আর ফি ঠিক করা হয়।",
    best="কাদের জন্য", ask="WhatsApp-এ জিজ্ঞেস করুন",
    pk=[("০১", "অন-সাইট · ২–৭ দিন", "রেসিপি ও টিম ট্রেনিং", "যেসব বেকারি ও ক্যাফে ক্রোসাঁ বা ইউরোপিয়ান স্টাইলের কেক যোগ করতে চায়",
         ["মেনুর জন্য নতুন সিগনেচার প্রোডাক্ট", "আপনার টিমকে হাতে-কলমে ট্রেনিং", "গ্রাম (g) হিসেবে মাপা ওজনসহ লিখিত রেসিপি, ধাপে ধাপে"], "রেসিপি ও টিম ট্রেনিং"),
        ("০২", "অনলাইন বা সরাসরি", "মেনু ডেভেলপমেন্ট", "যেসব ক্যাফে ও রেস্টুরেন্ট নতুন পেস্ট্রি, বেকারি বা ডেজার্ট মেনু করতে চায়",
         ["আপনার ক্রেতাদের পছন্দমতো প্রোডাক্টের আইডিয়া", "রেসিপি পরীক্ষা ও স্বাদ যাচাই", "প্রতিটি আইটেমের খরচ ও ক্যালরি হিসাব"], "মেনু ডেভেলপমেন্ট"),
        ("০৩", "প্রজেক্ট অনুযায়ী", "ওপেনিংয়ের আগের সাপোর্ট", "চালু হওয়ার আগে নতুন ক্যাফে, বেকারি ও হোটেল আউটলেট",
         ["কিচেনের ওয়ার্কফ্লো ও যন্ত্রপাতি নিয়ে পরামর্শ", "পুরো মেনু, রেসিপি ও মান নির্ধারণ", "টিম ট্রেনিং ও ওপেনিংয়ের সময় সাপোর্ট"], "ওপেনিংয়ের আগের সাপোর্ট"),
        ("০৪", "অনলাইন · ভিডিও কল", "অনলাইন কনসালটিং", "যেসব মালিক ভিজিট ছাড়াই দ্রুত বিশেষজ্ঞের সাহায্য চান",
         ["মেনু ও রেসিপি রিভিউ", "রেসিপির সমস্যার সমাধান", "কস্টিং ও SOP নিয়ে গাইডেন্স"], "অনলাইন কনসালটিং")],
    po=dict(eb="ওপেনিংয়ের আগে", h="খালি কিচেন থেকে ওপেনিংয়ের দিন পর্যন্ত",
        lead="বাংলাদেশে নতুন ক্যাফে, বেকারি, রেস্টুরেন্ট ও হোটেল আউটলেটের জন্য। আপনার পেস্ট্রি ও বেকারি সেকশন ধাপে ধাপে সাজিয়ে দিই, যাতে আপনার টিম পরীক্ষিত রেসিপি, পরিষ্কার মান ও কার্যকর দৈনিক রুটিন নিয়ে ওপেন করতে পারে। ওপেনিংয়ের ৬–৮ সপ্তাহ আগে শুরু করা সবচেয়ে ভালো।",
        steps=[("কনসেপ্ট ও মেনু", "আপনার কনসেপ্ট, ক্রেতা ও দামের সাথে মানানসই প্রোডাক্ট লিস্ট।"),
               ("কিচেন ও যন্ত্রপাতি", "কাজের ফ্লো নিয়ে পরামর্শ, যন্ত্রপাতি ও ছোট টুলসের লিস্ট, উপকরণ ও সাপ্লায়ারের লিস্ট।"),
               ("রেসিপি ও কস্টিং", "গ্রামে মাপা স্ট্যান্ডার্ড রেসিপি, ফুড কস্ট ও পোর্শন সাইজ, রেসিপি কার্ড।"),
               ("টিম ও ট্রেনিং", "কোন পদে কেমন লোক নেবেন, হাতে-কলমে ট্রেনিং ও দৈনিক প্রোডাকশন প্ল্যান।"),
               ("ট্রায়াল ও ওপেনিং", "ট্রায়াল রান ও টেস্টিং, তারপর ওপেনিংয়ের সপ্তাহে সরাসরি সাপোর্ট (আমার সময় মিললে)।")],
        why_b="কেন আমি:", why="আমি প্রতিদিন ১২ জন শেফের পেস্ট্রি, বেকারি ও ব্রেকফাস্ট কিচেন চালাই। নতুন কিচেনেরও প্রথম দিন থেকে এই একই সিস্টেম দরকার: গ্রামে মাপা রেসিপি, প্রোডাকশন প্ল্যান, কস্টিং, হাইজিন ও ট্রেনিং।",
        cta="WhatsApp-এ ওপেনিংয়ের প্ল্যান করুন", msg="হ্যালো শেফ আরিয়ান, আমি বাংলাদেশে নতুন একটা ব্যবসা শুরু করছি, ওপেনিংয়ের আগের সেটআপ নিয়ে জানতে চাই।"),
    pk_msg="হ্যালো শেফ আরিয়ান, বাংলাদেশে আমার ব্যবসার জন্য \"{}\" প্যাকেজ নিয়ে জানতে চাই।",
    swipe="আরও দেখতে সোয়াইপ করুন →",
    dl_eb="আপনি যা পাবেন", dl_h="পরিষ্কার ফলাফল, লিখিতভাবে",
    dl=[("রেসিপি বুক", "প্রতিটি প্রোডাক্টের রেসিপি গ্রাম (g) হিসেবে মাপা ওজনসহ, ধাপ আর ফিনিশিংয়ের নোট দিয়ে।"), ("কস্টিং ও ক্যালরি শিট", "মেনুর প্রতিটি আইটেমের খরচ ও ক্যালরি।"),
        ("হাতে-কলমে ট্রেনিং", "প্রতিটি প্রোডাক্ট একই মানে না হওয়া পর্যন্ত আপনার টিম অনুশীলন করে।"), ("প্রোডাকশন প্ল্যান ও SOP", "প্রতিদিনের প্রোডাকশন, সংরক্ষণ আর মান যাচাই।"),
        ("পরবর্তী সাপোর্ট", "প্রজেক্টের পরেও আপনার প্রশ্নের উত্তর, প্ল্যান অনুযায়ী।")],
    vid_eb="কাজের পেছনের গল্প", vid_h="ভিডিওতে আমার কাজ",
    vids=["ম্যাঙ্গো ট্রম্প-লয় — গ্লেজ, স্প্রে, ফিনিশিং", "ক্রোসাঁ — ভেতরের মৌচাকের মতো গঠন", "ক্লাউড কেক — ঢালা, ডাস্টিং, কাটা"],
    ph_eb="আমার কাজ", ph_h="যে প্রোডাক্টগুলো আপনার টিমকে শেখাতে পারি",
    photos=[("k003", "লাল বাই-কালার ক্রোসাঁ", "বাই-কালার ক্রোসাঁ"), ("p085", "বেগুনি গ্লেজড আঁত্রেমে", "গ্লেজড আঁত্রেমে"),
            ("c002", "সান সেবাস্তিয়ান চিজকেক", "সান সেবাস্তিয়ান চিজকেক"), ("p087", "ক্যারামেল মিল-ফেই", "মিল-ফেই"),
            ("p089", "ম্যাঙ্গো আঁত্রেমে, ভেতরের অংশ", "আধুনিক ডেজার্ট"), ("k002", "ক্রোসাঁর ভেতরের মৌচাকের মতো গঠন", "ল্যামিনেটেড ডো")],
    all_photos="সব ২১৫টি ছবি দেখুন",
    ce_eb="সার্টিফিকেট", ce_h="ICI থেকে অনলাইন প্রফেশনাল কোর্স",
    certs=["বেকারি, পেস্ট্রি ও প্যাটিসেরি", "কেক কোর্স", "ডেজার্ট কোর্স"], cert_meta=CERTS_BN,
    ce_org="ICI International Culinary Institute", ce_view="সার্টিফিকেট দেখুন →",
    ca_eb="ক্যারিয়ার", ca_h="ঢাকা থেকে জেদ্দা",
    career=[("২০১৭ – ২০২২", "ঢাকা, বাংলাদেশ", "Noor Bakery Pastry-তে বেকারি ট্রেনার, তারপর Boutique Cafe-তে পেস্ট্রি ও বেকারি কমি"),
            ("২০২২ – ২০২৪", "মদিনা ও রিয়াদ", "Mövenpick Hotel Anwar Al Madinah, তারপর রিয়াদের BK Boutique"),
            ("২০২৪ – ২০২৫", "রিয়াদ", "Mia’s Kitchen-এ পেস্ট্রি ও বেকারি CDP"),
            ("২০২৫ – বর্তমান", "জেদ্দা", "Dessert Rebels, Indigo Beach Resort-এ সিনিয়র CDP, তারপর হেড শেফ")],
    st_eb="কীভাবে কাজ হয়", st_h="সহজ ও পরিষ্কার ধাপ",
    steps=[("মেসেজ দিন", "আপনার ব্যবসা, শহর আর কী দরকার জানান।"), ("প্রথম কল", "লক্ষ্য, প্রোডাক্ট আর আপনার কিচেন নিয়ে কথা বলি।"),
           ("প্ল্যান ও ফি", "কাজের পরিধি, সময়সীমা আর খরচ পরিষ্কার জানিয়ে দিই।"), ("একসাথে কাজ", "অনলাইনে, অথবা আমার সময় মিললে বাংলাদেশে সরাসরি এসে।")],
    fq_eb="প্রশ্ন", fq_h="সাধারণ প্রশ্ন",
    faq=[("আপনি কি বাংলাদেশে কনসালটিং প্রজেক্ট নেন?", "হ্যাঁ। ঢাকা ও সারা বাংলাদেশের রেস্টুরেন্ট, ক্যাফে, বেকারি ও হোটেলের প্রজেক্ট নিই, অনলাইনে, আর আমার সময় মিললে সরাসরি এসেও।"),
         ("সৌদি আরবে থেকেও কি অনলাইনে সাহায্য করতে পারবেন?", "হ্যাঁ। মেনু রিভিউ, রেসিপি তৈরি, কস্টিং আর সমস্যার সমাধান ভিডিও কল ও WhatsApp-এ করা যায়। হাতে-কলমে ট্রেনিং সরাসরি করাই সবচেয়ে ভালো।"),
         ("আমার টিমকে কি ক্রোসাঁ আর ইউরোপিয়ান স্টাইলের কেক বানানো শেখাতে পারবেন?", "হ্যাঁ। ল্যামিনেটেড ডো (ক্রোসাঁ, পাঁ-ও-শোকোলা, ড্যানিশ), আঁত্রেমে ও মুস কেক, গ্লেজ, চিজকেক, ট্রাভেল কেক আর ব্রেকফাস্ট আইটেম শেখাই, সাথে গ্রাম (g) হিসেবে মাপা ওজনসহ লিখিত রেসিপি।"),
         ("কোন ধরনের ব্যবসাকে সাহায্য করতে পারেন?", "নতুন ও চালু রেস্টুরেন্ট, ক্যাফে, বেকারি, ক্লাউড কিচেন আর হোটেল, যারা নিয়মিত একই মানের প্রিমিয়াম পেস্ট্রি ও বেকারি প্রোডাক্ট চায়।"),
         ("নতুন বেকারি বা ক্যাফে ওপেনিংয়ের আগে কি পুরো পেস্ট্রি সেকশন সাজিয়ে দিতে পারেন?", "হ্যাঁ। মেনু প্ল্যান, কস্টিংসহ গ্রামে মাপা রেসিপি, যন্ত্রপাতি, উপকরণ ও সাপ্লায়ারের লিস্ট, টিম ট্রেনিং ও ট্রায়াল রান করে দিতে পারি, তারপর ওপেনিংয়ের সপ্তাহে সরাসরি সাপোর্ট দিই (আমার সময় মিললে)। ওপেনিংয়ের ৬–৮ সপ্তাহ আগে শুরু করলে সবচেয়ে ভালো হয়।"),
         ("কীভাবে শুরু করব?", "WhatsApp-এ আপনার ব্যবসা, শহর আর কী দরকার লিখে মেসেজ দিন। প্রথম কলের পর কাজের পরিধি, সময়সীমা আর ফি আমরা ঠিক করে নেব।")],
    rv_eb="ক্লায়েন্টদের রিভিউ", rv_h="ক্লায়েন্টরা যা বলছেন", reviews=[],
    ct=("ফোন / WhatsApp", "ইমেইল", "Instagram", "LinkedIn"),
    end_h="চলুন, আপনার প্রজেক্ট নিয়ে কথা বলি", end_p="নতুন কী চালু করছেন বা কী আরও ভালো করতে চান, জানান। WhatsApp-এ আমি নিজেই উত্তর দিই।",
    foot="হেড শেফ – পেস্ট্রি ও বেকারি", copy="© ২০২৬ শেফ আনিসুর রহমান আরিয়ান", chef="শেফ আরিয়ান", bar_portfolio="পোর্টফোলিও",
    svc_name="শেফ আরিয়ান – পেস্ট্রি ও বেকারি কনসালটিং, বাংলাদেশ",
)

FONTS = {"en": "family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Inter:wght@400;500;600",
         "bn": "family=Hind+Siliguri:wght@400;500;600&family=Cormorant+Garamond:wght@600&family=Inter:wght@400;600"}

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def page(d):
    L = d["lang"]; bn = L == "bn"
    url = SITE + "/" + d["path"]
    en_url = SITE + "/" + EN["path"]
    depth = d["path"].count("/"); root = "../" * depth
    img = root + "img/"; vid = root + "vid/"; home = root; swap = root + d["alt_path"]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#service", "name": d["svc_name"], "url": url, "inLanguage": L,
         "image": SITE + "/img/chef-anisur-rahman-ariyan-2.jpg",
         "areaServed": [{"@type": "Country", "name": "Bangladesh"}, {"@type": "City", "name": "Dhaka"}],
         "serviceType": ["Pastry consulting", "Bakery consulting", "Menu development", "Recipe development", "Kitchen team training", "Pre-opening support"],
         "provider": {"@id": SITE + "/#person"}},
        PERSON,
        {"@type": "FAQPage", "inLanguage": L, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}]}
    W = wa(d["cta_msg"])
    sp = "\n".join(f'    <article class="spc"><img src="{img}t/{i}.webp" alt="{esc(h)} – {d.get("chef","Chef Ariyan")}" loading="lazy" width="480" height="600"><div><h3>{esc(h)}</h3><p>{esc(t)}</p></div></article>' for i, h, t in d["sp"])
    reviews = ""
    if d["reviews"]:
        rv = "\n".join(f'    <figure class="rvc"><blockquote>“{esc(q)}”</blockquote><figcaption><b>{esc(n)}</b><span>{esc(b)}</span></figcaption></figure>' for q, n, b in d["reviews"])
        reviews = f'<section class="band paper"><div class="wrap">\n  <span class="eyebrow">{esc(d["rv_eb"])}</span>\n  <h2>{esc(d["rv_h"])}</h2>\n  <div class="rvs">\n{rv}\n  </div>\n</div></section>'
    ctl = d["ct"]
    contact = (f'<a class="c" href="{W}" target="_blank" rel="noopener"><small>{esc(ctl[0])}</small><b dir="ltr">{PHONE}</b></a>'
               f'<a class="c" href="mailto:{EMAIL}"><small>{esc(ctl[1])}</small><b>{EMAIL}</b></a>'
               f'<a class="c" href="{INSTA[0]}" target="_blank" rel="noopener"><small>{esc(ctl[2])}</small><b>{INSTA[1]}</b></a>'
               f'<a class="c" href="{LINKEDIN[0]}" target="_blank" rel="noopener"><small>{esc(ctl[3])}</small><b>{LINKEDIN[1]}</b></a>')
    stats = "".join(f'<div><b>{esc(n)}</b><span>{esc(t)}</span></div>' for n, t in d["stats"])
    why = "\n".join(f"    <li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in d["why"])
    mentors = "".join(f'<div class="m"><small>{esc(c)}</small><b>{esc(n)}</b><span>{esc(r)}</span></div>' for c, n, r in d["mentors"])
    P = d["po"]
    po = (f'<div class="po" id="pre-opening">\n    <span class="eyebrow">{esc(P["eb"])}</span>\n    <h3>{esc(P["h"])}</h3>\n    <p>{esc(P["lead"])}</p>\n    <ol>\n'
          + "\n".join(f'      <li><b>{esc(a)}</b><span>{esc(b)}</span></li>' for a, b in P["steps"])
          + f'\n    </ol>\n    <p class="why"><b>{esc(P["why_b"])}</b> {esc(P["why"])}</p>\n    <a class="btn gold" href="{wa(P["msg"])}" target="_blank" rel="noopener">{esc(P["cta"])}</a>\n  </div>')
    pk = "\n".join(
        f'    <article class="pkc"><div class="pkh"><span class="no">{esc(no)}</span><span class="tag">{esc(tag)}</span></div><h3>{esc(h)}</h3>'
        f'<p class="bf"><small>{esc(d["best"])}</small>{esc(best)}</p><ul>{"".join(f"<li>{esc(x)}</li>" for x in items)}</ul>'
        f'<a class="btn line2" href="{wa(d["pk_msg"].format(name))}" target="_blank" rel="noopener">{esc(d["ask"])}</a></article>'
        for no, tag, h, best, items, name in d["pk"])
    dl = "\n".join(f"    <li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in d["dl"])
    vids = "\n".join(f'    <figure class="kv"><img class="kp" src="{vid}{v}.webp" alt="" loading="lazy" width="720" height="900"><video poster="{vid}{v}.webp" muted loop playsinline preload="none" disablepictureinpicture aria-label="{esc(c)}"></video><figcaption>{esc(c)}</figcaption></figure>' for v, c in zip(VIDEOS, d["vids"]))
    ph = "\n".join(f'    <figure><img src="{img}t/{i}.webp" alt="{esc(a)} – {d.get("chef","Chef Ariyan")}" loading="lazy" width="480" height="600"><figcaption>{esc(c)}</figcaption></figure>' for i, a, c in d["photos"])
    certs = "\n".join(f'    <a class="cert" href="{root}{f}" target="_blank" rel="noopener"><small>{esc(meta)}</small><b>{esc(t)}</b><span>{esc(d["ce_org"])}</span><em>{esc(d["ce_view"])}</em></a>'
                      for (f, _), meta, t in zip(CERTS, d["cert_meta"], d["certs"]))
    career = "\n".join(f'    <li><span class="yr">{esc(y)}</span><b>{esc(p)}</b><span>{esc(t)}</span></li>' for y, p, t in d["career"])
    st = "\n".join(f"    <li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in d["steps"])
    fq = "\n".join(f"  <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in d["faq"])
    body_font = "'Hind Siliguri',Inter,sans-serif" if bn else "Inter,system-ui,sans-serif"
    head_font = "'Hind Siliguri',sans-serif" if bn else "'Cormorant Garamond',Georgia,serif"
    hreflang = (f'<link rel="alternate" hreflang="en" href="{en_url}">\n<link rel="alternate" hreflang="bn" href="{SITE}/{BN["path"]}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{SITE}/{BN["path"]}">')
    sw = esc(d["swipe"])
    return f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(d["title"])}</title>
<meta name="description" content="{esc(d["desc"])}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0a0a0a">
<link rel="canonical" href="{url}">
{hreflang}
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Chef Ariyan">
<meta property="og:title" content="{esc(d["og_title"])}">
<meta property="og:description" content="{esc(d["og_desc"])}">
<meta property="og:image" content="{SITE}/img/{"og-bangladesh-bn.jpg" if bn else "og-bangladesh-1.jpg"}">
<meta property="og:image:width" content="2400">
<meta property="og:image:height" content="1260">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/img/{"og-bangladesh-bn.jpg" if bn else "og-bangladesh-1.jpg"}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{FONTS[L]}&display=swap" rel="stylesheet">
<style>
:root{{--bg:#ffffff;--paper:#f4f4f2;--line:#e3e3e0;--ink:#111111;--mute:#4a4a4a;--acc:#7a5f35;--choc:#0a0a0a;--choc2:#000000;--cream:#f5f5f3;--car:#c8a66b;--dmute:#c4c4c1;--dline:rgba(255,255,255,.16)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
body{{font-family:{body_font};background:var(--bg);color:var(--ink);font-size:17px;line-height:{"1.8" if bn else "1.65"};-webkit-font-smoothing:antialiased}}
a{{color:inherit}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 max(5vw,18px)}}
h1,h2,h3{{font-family:{head_font};font-weight:600;line-height:{"1.35" if bn else "1.1"}}}
h1{{font-size:clamp({"32px,4.8vw,52px" if bn else "40px,6vw,64px"})}}h2{{font-size:clamp({"26px,3.2vw,36px" if bn else "32px,4vw,44px"});margin-bottom:14px}}h3{{font-size:{"20px" if bn else "25px"};margin-bottom:6px}}
.eyebrow{{display:block;font-size:13px;letter-spacing:{"0" if bn else ".2em"};text-transform:uppercase;font-weight:600;color:var(--acc);margin-bottom:12px}}
.nav{{background:var(--choc);color:var(--cream);position:sticky;top:0;z-index:5;border-bottom:1px solid var(--dline)}}
.nav .wrap{{display:flex;align-items:center;justify-content:space-between;height:64px;gap:14px}}
.brand{{text-decoration:none;font-family:'Cormorant Garamond',Georgia,serif;font-size:26px;font-weight:600}}
.nav .r{{display:flex;align-items:center;gap:16px}}
.nav a.back{{font-size:14px;color:var(--dmute);text-decoration:none}}
.lang{{border:1px solid rgba(255,255,255,.35);padding:6px 14px;font-size:14.5px;text-decoration:none;color:var(--cream)}}
.lang:hover{{border-color:var(--car);color:var(--car)}}
.hero{{background:var(--choc);color:var(--cream);padding:clamp(44px,7vw,88px) 0 0}}
.hero .wrap:first-child{{display:grid;grid-template-columns:1.25fr .75fr;gap:48px;align-items:center}}
.hero .eyebrow{{color:var(--car)}}
.hero p.sub{{color:var(--dmute);font-family:{head_font};font-style:{"normal" if bn else "italic"};font-size:{"20px" if bn else "26px"};margin-top:10px}}
.hero p.lead{{color:#cfcfcc;font-size:18px;margin:16px 0 28px;max-width:60ch}}
.hero img{{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:50% 20%;border:1px solid var(--dline);display:block}}
.stats{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:clamp(40px,5vw,64px);border-top:1px solid var(--dline)}}
.stats div{{padding:22px 16px 26px 0}}.stats div+div{{padding-left:22px;border-left:1px solid var(--dline)}}
.stats b{{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:44px;font-weight:600;line-height:1;color:var(--cream)}}
.stats span{{color:var(--dmute);font-size:14.5px}}
.btns{{display:flex;flex-wrap:wrap;gap:12px}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 24px;font-weight:600;font-size:15.5px;text-decoration:none;border:1px solid transparent;transition:background .2s,color .2s}}
.btn.gold{{background:var(--car);color:var(--ink)}}.btn.gold:hover{{background:#d9bb85}}
.btn.line{{border-color:rgba(255,255,255,.4);color:var(--cream)}}.btn.dark{{background:var(--ink);color:var(--cream)}}
.btn.line2{{border-color:var(--ink);color:var(--ink);width:100%;font-size:15px;padding:0 14px}}.btn.line2:hover{{background:var(--ink);color:var(--cream)}}
.band{{padding:clamp(48px,6vw,80px) 0}}.band.paper{{background:var(--paper)}}.band.dark{{background:var(--choc);color:var(--cream)}}
.band.dark .eyebrow{{color:var(--car)}}
.lead2{{color:var(--mute);max-width:64ch;margin-bottom:28px}}
.why,.dl{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 40px}}
.why li,.dl li{{list-style:none;padding:18px 0;border-top:1px solid var(--line)}}
.why b,.dl b{{display:block;font-size:17.5px;margin-bottom:2px}}.why span,.dl span{{color:var(--mute);font-size:15.5px}}
.tr{{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,56px);align-items:start}}
.tr figure img{{width:100%;height:auto;display:block}}.tr figcaption{{font-size:14px;color:var(--mute);padding:8px 0 0}}
.tr .p2{{margin-top:22px}}
.tr p.txt{{color:var(--mute);margin-bottom:18px}}
.m{{border-top:1px solid var(--line);padding:14px 0}}.m small{{display:block;font-size:12.5px;letter-spacing:{"0" if bn else ".16em"};text-transform:uppercase;color:var(--acc);font-weight:600}}
.m b{{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:26px;font-weight:600;line-height:1.2}}.m span{{color:var(--mute);font-size:15px}}
.pks{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}}
.pkc{{background:var(--bg);border:1px solid var(--line);padding:24px 22px;display:flex;flex-direction:column;gap:6px;transition:border-color .2s,transform .2s}}
.pkc:hover{{border-color:var(--ink);transform:translateY(-2px)}}
.pkh{{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px}}
.pkh .no{{font-family:'Cormorant Garamond',Georgia,serif;font-size:30px;font-weight:600;color:var(--acc);line-height:1}}
.pkh .tag{{font-size:12.5px;color:var(--mute);border:1px solid var(--line);padding:3px 9px;white-space:nowrap}}
.bf{{font-size:14.5px;color:var(--mute);margin:2px 0 6px}}.bf small{{display:block;font-weight:600;color:var(--ink);font-size:12.5px;letter-spacing:.04em;text-transform:uppercase}}
.pkc ul{{list-style:none;font-size:15px;flex:1;margin-bottom:14px}}.pkc li{{padding:7px 0;border-top:1px solid var(--line)}}
.sps{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}}
.spc{{display:grid;grid-template-columns:150px 1fr;gap:20px;align-items:center;background:var(--paper);border:1px solid var(--line);padding:14px}}
.spc img{{width:150px;height:150px;object-fit:cover;display:block}}.spc h3{{font-size:{"21px" if bn else "27px"}}}.spc p{{color:var(--mute);font-size:15.5px}}
.also{{margin-top:22px;color:var(--mute);font-size:15.5px;border-top:1px solid var(--line);padding-top:16px}}.also b{{color:var(--ink)}}
.rvs{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}}.rvc{{background:var(--bg);border:1px solid var(--line);padding:24px}}.rvc blockquote{{font-size:17px}}.rvc figcaption{{margin-top:12px;color:var(--mute);font-size:14.5px}}.rvc b{{display:block;color:var(--ink)}}
.cl{{display:grid;grid-template-columns:1fr 1.45fr 1.15fr 1fr;gap:0;margin-top:40px;border-top:1px solid var(--dline);text-align:start}}
.cl .c{{text-decoration:none;padding:18px 14px 6px 0}}.cl small{{display:block;font-size:12.5px;color:var(--dmute)}}.cl b{{font-size:14.5px;color:var(--cream);overflow-wrap:anywhere}}
.vg{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}}
.kv{{position:relative;margin:0}}.kv video,.kv .kp{{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;display:block;background:var(--choc2);pointer-events:none}}
.kv .kp{{position:absolute;top:0;left:0;z-index:1;transition:opacity .35s}}.kv.live .kp{{opacity:0}}
.kv figcaption{{color:var(--dmute);font-size:13.5px;padding-top:8px}}
.ph{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:8px}}
.ph img{{width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;display:block}}
.ph figcaption{{font-size:13.5px;color:var(--mute);padding-top:6px}}
.certs{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}}
.cert{{background:var(--bg);border:1px solid var(--line);padding:22px 24px;text-decoration:none;display:flex;flex-direction:column;gap:4px;transition:border-color .2s}}
.cert:hover{{border-color:var(--ink)}}.cert small{{color:var(--acc);font-size:13px}}.cert b{{font-size:{"19px" if bn else "22px"};font-family:{head_font};line-height:1.25}}
.cert span{{color:var(--mute);font-size:14.5px}}.cert em{{font-style:normal;font-weight:600;font-size:14.5px;margin-top:6px}}
.career{{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}}
.career li{{border-top:2px solid var(--ink);padding-top:14px}}
.career .yr{{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:22px;font-weight:600;color:var(--acc)}}
.career b{{display:block;margin:2px 0}}.career li>span:last-child{{color:var(--mute);font-size:15px}}
.steps{{counter-reset:s;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}}
.steps li{{list-style:none;border-top:2px solid var(--ink);padding-top:14px}}
.steps li::before{{counter-increment:s;content:"0" counter(s);font-family:'Cormorant Garamond',Georgia,serif;font-size:30px;font-weight:600;color:var(--acc);display:block}}
.steps b{{display:block;margin:4px 0 2px}}.steps span{{color:var(--mute);font-size:15px}}
details{{border-top:1px solid var(--line);padding:16px 0}}details:last-of-type{{border-bottom:1px solid var(--line)}}
summary{{cursor:pointer;font-weight:600;font-size:17px;list-style:none;display:flex;justify-content:space-between;gap:16px}}summary::-webkit-details-marker{{display:none}}
summary::after{{content:"+";color:var(--acc);font-size:22px;line-height:1}}details[open] summary::after{{content:"–"}}
details p{{color:var(--mute);margin-top:8px;font-size:16px}}
.end{{text-align:center}}.end p{{color:#cfcfcc;margin:8px auto 24px;max-width:52ch}}
footer{{background:var(--choc2);color:var(--dmute);font-size:14px;padding:26px 0 30px}}
footer a{{color:var(--cream)}}
.bar{{position:fixed;left:0;right:0;bottom:0;display:none;gap:10px;padding:10px 14px;background:rgba(10,10,10,.97);z-index:6}}
.bar a{{flex:1}}
.bar{{transition:transform .3s ease,visibility .3s}}.bar.hid{{transform:translateY(110%);visibility:hidden}}
.swipe{{display:none;font-size:13px;color:var(--mute);margin:-4px 0 10px}}.band.dark .swipe{{color:var(--dmute)}}
.js .rv{{opacity:0;transform:translateY(20px);transition:opacity .7s ease,transform .7s cubic-bezier(.2,.7,.2,1)}}.js .rv.in{{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){{.js .rv{{opacity:1;transform:none;transition:none}}}}
@media(max-width:960px){{.pks{{grid-template-columns:repeat(2,minmax(0,1fr))}}.career{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:800px){{.hero .wrap:first-child,.tr{{grid-template-columns:1fr}}.hero .wrap:first-child{{gap:28px}}.hero img{{aspect-ratio:1/1;order:-1}}
 .why,.dl,.certs,.sps,.rvs{{grid-template-columns:1fr}}.cl{{grid-template-columns:1fr 1fr}}.spc{{grid-template-columns:110px 1fr;gap:14px;padding:10px}}.spc img{{width:110px;height:110px}}.stats{{grid-template-columns:repeat(2,minmax(0,1fr))}}.stats div:nth-child(3){{border-left:0;padding-left:0}}.stats div:nth-child(n+3){{border-top:1px solid var(--dline)}}
 .steps{{grid-template-columns:repeat(2,minmax(0,1fr))}}.bar{{display:flex}}footer{{padding-bottom:96px}}.nav a.back{{display:none}}
 .pks,.vg{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;scrollbar-width:none;margin-inline:calc(-1*max(5vw,18px));padding-inline:max(5vw,18px);scroll-padding-inline:max(5vw,18px)}}
 .pks::-webkit-scrollbar,.vg::-webkit-scrollbar{{display:none}}.pkc{{flex:0 0 84%;scroll-snap-align:start}}.vg .kv{{flex:0 0 64%;scroll-snap-align:start}}
 .swipe{{display:block}}.stats b{{font-size:38px}}}}
{".stats b,.pkh .no,.career .yr{font-family:'Hind Siliguri',sans-serif}.steps li::before{content:'০' counter(s,bengali)}" if bn else ""}
@media(max-width:480px){{.ph{{gap:6px}}.ph figcaption{{display:none}}.career{{grid-template-columns:1fr}}}}
{BDLUX}
</style>
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<header class="nav"><div class="wrap"><a class="brand" href="{home}">Chef Ariyan</a><div class="r"><a class="back" href="{home}">{esc(d["back"])}</a><a class="lang" href="{swap}" hreflang="{d["alt_lang"]}" lang="{d["alt_lang"]}">{d["alt_label"]}</a></div></div></header>
<main>
<section class="hero"><div class="wrap">
  <div>
    <span class="eyebrow">{esc(d["eyebrow"])}</span>
    <h1>{esc(d["h1"])}</h1>
    <p class="sub">{esc(d["sub"])}</p>
    <p class="lead">{esc(d["lead"])}</p>
    <div class="btns">
      <a class="btn gold" href="{W}" target="_blank" rel="noopener">{esc(d["cta"])}</a>
      <a class="btn line" href="#packages">{esc(d["pk_eb"])}</a>
    </div>
  </div>
  <img src="{img}chef-ariyan-portrait.webp" alt="{esc(d["portrait_alt"])}" width="1000" height="1000" fetchpriority="high">
</div>
<div class="wrap"><div class="stats">{stats}</div></div>
</section>
<section class="band sp"><div class="wrap">
  <span class="eyebrow">{esc(d["sp_eb"])}</span>
  <h2>{esc(d["sp_h"])}</h2>
  <p class="lead2">{esc(d["sp_lead"])}</p>
  <div class="sps">
{sp}
  </div>
  <p class="also"><b>{esc(d["also_h"])}:</b> {esc(d["also"])}</p>
</div></section>
<section class="band paper"><div class="wrap">
  <span class="eyebrow">{esc(d["why_eb"])}</span>
  <h2>{esc(d["why_h"])}</h2>
  <ul class="why">
{why}
  </ul>
</div></section>
<section class="band"><div class="wrap tr">
  <figure><img src="{img}train-chefs-1.webp" alt="{esc(d["tr_alt1"])}" loading="lazy" width="1600" height="1600"><figcaption>{esc(d["tr_cap1"])}</figcaption></figure>
  <div>
    <span class="eyebrow">{esc(d["tr_eb"])}</span>
    <h2>{esc(d["tr_h"])}</h2>
    <p class="txt">{esc(d["tr_p"])}</p>
    {mentors}
    <figure class="p2"><img src="{img}train-chefs-2.webp" alt="{esc(d["tr_alt2"])}" loading="lazy" width="1800" height="986"><figcaption>{esc(d["tr_cap2"])}</figcaption></figure>
  </div>
</div></section>
<section class="band" id="packages"><div class="wrap">
  <span class="eyebrow">{esc(d["pk_eb"])}</span>
  <h2>{esc(d["pk_h"])}</h2>
  <p class="lead2">{esc(d["pk_lead"])}</p>
  <p class="swipe" aria-hidden="true">{sw}</p>
  <div class="pks">
{pk}
  </div>
  {po}
</div></section>
<section class="band paper"><div class="wrap">
  <span class="eyebrow">{esc(d["dl_eb"])}</span>
  <h2>{esc(d["dl_h"])}</h2>
  <ul class="dl">
{dl}
  </ul>
</div></section>
<section class="band dark"><div class="wrap">
  <span class="eyebrow">{esc(d["vid_eb"])}</span>
  <h2>{esc(d["vid_h"])}</h2>
  <p class="swipe" aria-hidden="true">{sw}</p>
  <div class="vg">
{vids}
  </div>
</div></section>
<section class="band"><div class="wrap">
  <span class="eyebrow">{esc(d["ph_eb"])}</span>
  <h2>{esc(d["ph_h"])}</h2>
  <div class="ph">
{ph}
  </div>
  <p style="margin-top:20px;display:flex;flex-wrap:wrap;gap:10px"><a class="btn dark" href="{home}#work">{esc(d["all_photos"])}</a></p>
</div></section>
<section class="band paper"><div class="wrap">
  <span class="eyebrow">{esc(d["ce_eb"])}</span>
  <h2>{esc(d["ce_h"])}</h2>
  <div class="certs">
{certs}
  </div>
</div></section>
<section class="band"><div class="wrap">
  <span class="eyebrow">{esc(d["ca_eb"])}</span>
  <h2>{esc(d["ca_h"])}</h2>
  <ol class="career">
{career}
  </ol>
</div></section>
<section class="band paper"><div class="wrap">
  <span class="eyebrow">{esc(d["st_eb"])}</span>
  <h2>{esc(d["st_h"])}</h2>
  <ol class="steps">
{st}
  </ol>
</div></section>
<section class="band"><div class="wrap">
  <span class="eyebrow">{esc(d["fq_eb"])}</span>
  <h2>{esc(d["fq_h"])}</h2>
{fq}
</div></section>
{reviews}
<section class="band dark end" id="contact"><div class="wrap">
  <h2>{esc(d["end_h"])}</h2>
  <p>{esc(d["end_p"])}</p>
  <a class="btn gold" href="{W}" target="_blank" rel="noopener">{esc(d["cta"])}</a>
  <div class="cl">{contact}</div>
</div></section>
</main>
<footer><div class="wrap">{d.get("copy","© 2026 Chef Anisur Rahman Ariyan")} · {esc(d["foot"])} · <a href="{home}">chefariyan.com</a></div></footer>
<div class="bar"><a class="btn gold" href="{W}" target="_blank" rel="noopener">WhatsApp</a><a class="btn line" href="{home}">{esc(d["bar_portfolio"])}</a></div>
<script>
(()=>{{const bar=document.querySelector('.bar');if(!bar||!('IntersectionObserver' in window))return;
const seen=new Set();const io=new IntersectionObserver(es=>{{es.forEach(e=>e.isIntersecting?seen.add(e.target):seen.delete(e.target));bar.classList.toggle('hid',seen.size>0)}});
document.querySelectorAll('.hero .btns,#contact .btn').forEach(x=>io.observe(x))}})();
(()=>{{const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
if('IntersectionObserver' in window&&!rm){{const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{rootMargin:'0px 0px -8% 0px',threshold:.06}});
document.querySelectorAll('main .band .wrap > *').forEach(e=>{{if(e.getBoundingClientRect().top<innerHeight)return;e.classList.add('rv');io.observe(e)}})}}
const vs=[...document.querySelectorAll('.kv video')];const c=navigator.connection||{{}};
if(!vs.length||!('IntersectionObserver' in window)||rm||c.saveData)return;
const small=innerWidth<=760;
const load=v=>{{if(v.dataset.on)return;v.dataset.on=1;v.muted=true;v.src=v.getAttribute('poster').replace(/\\.webp$/,small?'-m.mp4':'.mp4');v.preload='auto';v.load()}};
const io2=new IntersectionObserver(es=>es.forEach(e=>{{const v=e.target;if(e.isIntersecting){{load(v);const p=v.play();p&&p.catch(()=>{{}})}}else if(!v.paused)v.pause()}}),{{threshold:.2}});
vs.forEach(v=>{{v.addEventListener('playing',()=>v.parentNode.classList.add('live'),{{once:true}});io2.observe(v)}})}})();
</script>
</body>
</html>
'''

BDLUX = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bd_lux.css")).read()

if __name__ == "__main__":
    for d in (EN, BN):
        os.makedirs(d["path"], exist_ok=True)
        html = page(d)
        # a space between label and value, so AI/search engines read "Phone +966…", not "Phone+966…"
        for x, y in [('</small><b', '</small> <b'), ('</b><span', '</b> <span'), ('</span><em', '</span> <em'), ('</small><h3', '</small> <h3')]:
            html = html.replace(x, y)
        with open(d["path"] + "index.html", "w") as f:
            f.write(html)
        print("wrote", d["path"] + "index.html")
    os.makedirs("bn/pastry-consultant-bangladesh", exist_ok=True)
    with open("bn/pastry-consultant-bangladesh/index.html", "w") as f:
        f.write(f'''<!DOCTYPE html><html lang="bn"><head><meta charset="UTF-8"><title>Chef Ariyan</title>
<link rel="canonical" href="{SITE}/{BN["path"]}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=/{BN["path"]}"><script>location.replace("/{BN["path"]}"+location.hash)</script>
</head><body><a href="/{BN["path"]}">{SITE}/{BN["path"]}</a></body></html>
''')
    print("wrote redirect stub")
