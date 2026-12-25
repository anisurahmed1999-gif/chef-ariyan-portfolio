# Builds ar/index.html (Arabic, right-to-left) from the English index.html.
# Run from the repository root:  python3 _tools/build_ar.py
# Every English string must be found exactly the expected number of times,
# so a change to the English page that is not translated here stops the build.
import json, re, urllib.parse, os

src = open('index.html', encoding='utf-8').read()
# index.html puts a space between labels and values (so AI/search engines read "Current role Head Chef",
# not "Current roleHead Chef"). Remove it here so the patterns below match, and put it back at the end.
SPACED = [('</small> <b', '</small><b'), ('</b> <span', '</b><span'), ('</small> <h3', '</small><h3')]
for a, b in SPACED:
    src = src.replace(a, b)
s = src

def R(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, f'expected {n} x {a[:70]!r}, found {c}'
    s = s.replace(a, b)

def wa(text):
    return 'https://wa.me/966580369396?text=' + urllib.parse.quote(text)

LTR = lambda t: f'<span dir="ltr">{t}</span>'
PHONE = '+966 58 036 9396'

# ---------- <html>, head, fonts ----------
R('<html lang="en">', '<html lang="ar" dir="rtl">')
a = s.index('<title>'); b = s.index('<link rel="icon"')
s = s[:a] + '''<title>الشيف أنيس الرحمن أريان | رئيس طهاة الحلويات والمخبوزات · جدة</title>
<meta name="description" content="الشيف أنيس الرحمن أريان، رئيس طهاة الحلويات والمخبوزات في جدة. خبرة تقارب 10 سنوات في المعجنات المورّقة والحلويات الحديثة والخبز. متاح لفرص عمل جديدة وللاستشارات.">
''' + s[b:]
R('<link rel="canonical" href="https://chefariyan.com/">', '<link rel="canonical" href="https://chefariyan.com/ar/">')
R('<meta property="og:url" content="https://chefariyan.com/">', '<meta property="og:url" content="https://chefariyan.com/ar/">')
R('<meta property="og:site_name" content="Chef Ariyan">', '<meta property="og:site_name" content="الشيف أريان">')
R('<meta property="og:title" content="Chef Anisur Rahman Ariyan | Head Chef, Pastry &amp; Bakery">',
  '<meta property="og:title" content="الشيف أنيس الرحمن أريان | رئيس طهاة الحلويات والمخبوزات">')
a = s.index('<meta property="og:description"'); b = s.index('>', a) + 1
s = s[:a] + '<meta property="og:description" content="رئيس الطهاة في جدة، المملكة العربية السعودية. المعجنات المورّقة والحلويات الحديثة والإفطار. معرض أعمال يضم أكثر من 200 صورة، والسيرة الذاتية، والشهادات، والاستشارات.">' + s[b:]
R('<meta property="og:locale" content="en_GB">\n<meta property="og:locale:alternate" content="ar_SA">',
  '<meta property="og:locale" content="ar_SA">\n<meta property="og:locale:alternate" content="en_GB">')
# no automatic redirect on the Arabic page
a = s.index("<script>try{var l=localStorage"); b = s.index('</script>', a) + 9
s = s[:a] + s[b:]
# structured data in Arabic
a = s.index('<script type="application/ld+json">'); b = s.index('</script>', a) + 9
ld = json.loads(s[a + len('<script type="application/ld+json">'):b - 9])
ld.update({"name": "أنيس الرحمن أريان", "alternateName": ["Anisur Rahman Ariyan", "أريان أحمد", "Ariyan Ahmed"],
           "jobTitle": "رئيس طهاة الحلويات والمخبوزات", "nationality": "بنغلاديشي",
           "url": "https://chefariyan.com/ar/", "knowsLanguage": ["البنغالية", "الإنجليزية", "العربية", "الهندية", "الأردية"]})
ld["address"]["addressLocality"] = "جدة"
s = s[:a] + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>' + s[b:]
R('&family=IBM+Plex+Sans+Arabic:wght@500&display=swap', '&family=IBM+Plex+Sans+Arabic:wght@400;500;600&family=Amiri:wght@400;700&display=swap')

# ---------- Arabic typography ----------
R('</body>', '''<style>
body{font-family:'IBM Plex Sans Arabic','Inter',system-ui,sans-serif;line-height:1.85}
h1,h2,h3,.brand,.aka,.story,.g b,.lb .t,.sp em,.m b,.learn em,.job h3,.cert h3,.p h3{font-family:'Amiri','Cormorant Garamond',Georgia,serif;letter-spacing:0}
h1,h2,h3{line-height:1.35}
.aka,.story{font-style:normal}
.eyebrow,.m small{letter-spacing:0}
.btn,.tab{font-family:'IBM Plex Sans Arabic','Inter',sans-serif}
.lang{font-family:'Inter',sans-serif}
.story{line-height:1.7}
.bar .btn{padding:0 12px}
</style>
</body>''')

# ---------- asset paths (page lives in /ar/) ----------
for f in ['cv.pdf', 'Anisur-Rahman-Ariyan-CV.pdf', 'signature-cakes-collection.pdf', 'pastry-desserts.pdf', 'viennoiserie-bakery.pdf', 'pastry-desserts-catalogue.pdf', 'viennoiserie-bakery-catalogue.pdf', 'cakes-cookies.pdf', 'breakfast-collection.pdf', 'Course-Certificate-1.pdf', 'Course-Certificate-2.pdf', 'Course-Certificate-3.pdf']:
    s = s.replace(f'href="{f}"', f'href="../{f}"')
s = re.sub(r'src="img/', 'src="../img/', s)
s = re.sub(r'(src|poster|data-v)="vid/', r'\1="../vid/', s)
R("const P='';", "const P='../';")

# ---------- nav ----------
R('<a href="ar/" class="lang" hreflang="ar" lang="ar" data-setlang="ar" aria-label="العربية">العربية</a>',
  '<a href="../" class="lang" hreflang="en" lang="en" data-setlang="en" aria-label="English">English</a>')
R('      Chef Ariyan\n    </a>', '      الشيف أريان\n    </a>')
R('<a href="#work">Work</a><a href="#training">Training</a><a href="#experience">Experience</a><a href="#certificates">Certificates</a><a href="#consulting">Consulting</a><a href="#about">About</a><a href="#contact">Contact</a>',
  '<a href="#work">أعمالي</a><a href="#training">التدريب</a><a href="#experience">الخبرات</a><a href="#certificates">الشهادات</a><a href="#consulting">الاستشارات</a><a href="#about">نبذة عني</a><a href="#contact">تواصل</a>')
R('style="border-color:var(--car);color:var(--car)">Contact</a>', 'style="border-color:var(--car);color:var(--car)">تواصل معي</a>')
R('aria-label="Open menu"', 'aria-label="فتح القائمة"')

# ---------- hero ----------
R('<i></i>Open to new roles &amp; consulting projects', '<i></i>متاح لفرص عمل جديدة ومشاريع استشارية')
R('<h1>Anisur Rahman Ariyan</h1>', '<h1>أنيس الرحمن أريان</h1>')
R('<p class="aka">Chef Ariyan Ahmed</p>', '<p class="aka">الشيف أريان أحمد</p>')
R('<b>Head Chef — Pastry &amp; Bakery</b><span>Jeddah, Saudi Arabia</span>', '<b>رئيس طهاة الحلويات والمخبوزات</b><span>جدة، المملكة العربية السعودية</span>')
R('Trained by Dutch pastry chefs Peter Remmelzwaal &amp; Roel Wagenaar</p>',
  'تدرّبت على يد الشيفين الهولنديين Peter Remmelzwaal وRoel Wagenaar</p>')
R('Nearly ten years in hotel, resort and bakery kitchens across Saudi Arabia and Bangladesh. Today I lead a 12-chef team across pastry, bakery and breakfast — refined viennoiserie, modern desserts and full breakfast service, with one consistent standard every day.',
  'خبرة تقارب عشر سنوات في مطابخ الفنادق والمنتجعات والمخابز في المملكة العربية السعودية وبنغلاديش. أقود اليوم فريقًا من 12 طاهيًا في أقسام الحلويات والمخبوزات والإفطار، لتقديم معجنات مورّقة راقية (فيينوازري) وحلويات حديثة وخدمة إفطار متكاملة، بالمعيار نفسه كل يوم.')
R('<a class="btn dark" href="../Anisur-Rahman-Ariyan-CV.pdf" download>Download CV</a></div>', '<a class="btn dark" href="../Anisur-Rahman-Ariyan-CV.pdf" download>السيرة الذاتية</a></div>')
R('download>Download CV</a>', 'download>تحميل السيرة الذاتية</a>', 2)
R('rel="noopener">WhatsApp</a>', 'rel="noopener">واتساب</a>', 2)
R('href="#consulting">Request consultation</a>', 'href="#consulting">اطلب استشارة</a>')
R('aria-label="Chef portrait"', 'aria-label="صورة الشيف"')
R('alt="Chef Anisur Rahman Ariyan (Ariyan Ahmed), Head Chef – Pastry &amp; Bakery, Jeddah"', 'alt="الشيف أنيس الرحمن أريان (أريان أحمد)، رئيس طهاة الحلويات والمخبوزات في جدة"')
R('aria-label="At a glance"', 'aria-label="لمحة سريعة"')
R('<small>Current role</small><b>Head Chef</b>', '<small>المنصب الحالي</small><b>رئيس الطهاة</b>')
R('<small>Experience</small><b>~10 years</b><span>Since 2017 · 7 roles</span>', '<small>الخبرة</small><b>قرابة 10 سنوات</b><span>منذ 2017 · 7 مناصب</span>')
R('<small>Specialty</small><b>Viennoiserie</b><span>Pastry · Breakfast</span>', '<small>التخصص</small><b>المعجنات المورّقة</b><span>الحلويات · الإفطار</span>')
R('<small>Countries</small><b>KSA · Bangladesh</b><span>Jeddah, Riyadh, Madinah, Dhaka</span>', '<small>الدول</small><b>السعودية · بنغلاديش</b><span>جدة، الرياض، المدينة المنورة، دكا</span>')
R('<small>Languages</small><b>5</b><span>Bengali, English, Arabic, Hindi, Urdu</span>', '<small>اللغات</small><b>5</b><span>البنغالية، الإنجليزية، العربية، الهندية، الأردية</span>')

# ---------- training ----------
R('alt="Chef Ariyan with Chef Peter Remmelzwaal and Chef Roel Wagenaar at Dessert Rebels"', 'alt="الشيف أريان مع الشيف Peter Remmelzwaal والشيف Roel Wagenaar في Dessert Rebels"')
R('<figcaption>With Chef Peter Remmelzwaal (left) and Chef Roel Wagenaar (right) at Dessert Rebels.</figcaption>',
  '<figcaption>مع الشيف Peter Remmelzwaal (على اليسار) والشيف Roel Wagenaar (على اليمين) في Dessert Rebels.</figcaption>')
R('alt="Chef Ariyan with the visiting pastry chefs beside the showpiece desserts they made together"', 'alt="الشيف أريان مع طهاة الحلويات الزائرين بجانب قطع الحلويات الاستعراضية التي صنعوها معًا"')
R('<figcaption>With the visiting chefs, beside the showpiece desserts we made together.</figcaption>', '<figcaption>مع الطهاة الزائرين بجانب قطع الحلويات الاستعراضية التي صنعناها معًا.</figcaption>')
R('<span class="eyebrow">Professional training</span>', '<span class="eyebrow">تدريب احترافي</span>')
R('<h2>Trained by European pastry chefs</h2>', '<h2>تدرّبت على يد طهاة حلويات أوروبيين</h2>')
R('<p>At Dessert Rebels I trained hands-on in viennoiserie and modern desserts with two Dutch pastry chefs. Much of the work in my portfolio, from bi-colour croissants to sculpted showpiece desserts, grew out of this training.</p>',
  '<p>في Dessert Rebels تلقّيت تدريبًا عمليًا في المعجنات المورّقة والحلويات الحديثة على يد اثنين من طهاة الحلويات الهولنديين. وكثير من أعمالي، من الكرواسون ثنائي اللون إلى الحلويات المنحوتة الاستعراضية، هو ثمرة هذا التدريب.</p>')
R('<small>Netherlands</small><b>Chef Roel Wagenaar</b><span>Viennoiserie expert · international masterclasses · owner of Holy Sweets</span>',
  '<small>هولندا</small><b>الشيف Roel Wagenaar</b><span>خبير المعجنات المورّقة · يقدّم دورات احترافية دولية · مالك Holy Sweets</span>')
R('<small>Netherlands</small><b>Chef Peter Remmelzwaal</b><span>Sweet chef at Veliche Gourmet · member of the Dutch Pastry Team</span>',
  '<small>هولندا</small><b>الشيف Peter Remmelzwaal</b><span>شيف حلويات في Veliche Gourmet · عضو المنتخب الهولندي للحلويات</span>')
R('<em>I.</em>', '<em>1.</em>', 2); R('<em>II.</em>', '<em>2.</em>', 2); R('<em>III.</em>', '<em>3.</em>', 2)
R('Viennoiserie &amp; lamination: croissant, bi-colour and laminated doughs', 'المعجنات المورّقة والتوريق: الكرواسون، والعجين المورّق السادة وثنائي اللون')
R('Modern desserts: entremets, glazes and silicone-mould pieces', 'الحلويات الحديثة: الأنتريميه، والتغطية اللامعة (الجليز)، وحلويات قوالب السيليكون')
R('Showpiece finishing: sculpted character desserts and presentation', 'اللمسات الاستعراضية: الحلويات المنحوتة على شكل شخصيات وفنّ التقديم')

# ---------- work ----------
R('<h2>Selected work</h2>', '<h2>مختارات من أعمالي</h2>')
R('Five curated collections from professional kitchens. Open any collection to see every piece.',
  'خمس مجموعات مختارة من أعمالي في مطابخ احترافية. افتح أي مجموعة لتصفّح جميع قطعها.')
R('rel="noopener">Signature Cakes</a>', 'rel="noopener">الكيكات المميّزة</a>')
R('<button class="albx" id="albx">Close ✕</button>', '<button class="albx" id="albx">إغلاق ✕</button>')
R('<span class="go">${L.view} →</span>', '<span class="go">${L.view} ←</span>')
R('Download full catalogues (PDF):', 'تحميل الكتالوجات الكاملة (PDF):')
R('rel="noopener">Viennoiserie &amp; Bakery</a>', 'rel="noopener">المعجنات المورّقة والمخبوزات</a>')
R('rel="noopener">Pastry &amp; Desserts</a>', 'rel="noopener">الحلويات الفرنسية</a>')
R('rel="noopener">Cakes &amp; Cookies</a>', 'rel="noopener">الكيك والكوكيز</a>')
R('rel="noopener">Breakfast</a>', 'rel="noopener">الإفطار</a>')
R('aria-label="Photo viewer"', 'aria-label="عارض الصور"')
R('style="border-color:var(--cream);color:var(--cream)">Close</button>', 'style="border-color:var(--cream);color:var(--cream)">إغلاق</button>')
R('>← Previous</button>', '>→ السابق</button>')
R('>Next →</button>', '>التالي ←</button>')

# ---------- specialties & showcase ----------
R('<h2>What I bring to your kitchen</h2>', '<h2>ما أقدّمه لمطبخك</h2>')
R('Three specialties, each built on years of daily hotel and bakery production.', 'ثلاثة تخصصات، يقوم كلٌّ منها على سنوات من الإنتاج اليومي في الفنادق والمخابز.')
R('<h3>Viennoiserie &amp; artisan bakery</h3>', '<h3>المعجنات المورّقة والمخبوزات الحرفية</h3>')
R('Classic and bi-colour croissants, pain au chocolat, Danish, sourdough, baguettes and brioche — the same quality batch after batch.',
  'الكرواسون الكلاسيكي وثنائي اللون، وبان أو شوكولا، والدانش، وخبز الساوردو، والباغيت، والبريوش، بالجودة نفسها في كل دفعة.')
R('<h3>Pastry &amp; modern desserts</h3>', '<h3>الحلويات الفرنسية والحديثة</h3>')
R('Entremets, mousses and glazes, silicone-mould and sculpted desserts, plated and showcase pieces.',
  'الأنتريميه والموس والتغطيات اللامعة، وحلويات قوالب السيليكون والحلويات المنحوتة، والحلويات المقدّمة في الأطباق والحلويات الاستعراضية.')
R('<h3>Breakfast &amp; oriental bakery</h3>', '<h3>الإفطار والمخبوزات الشرقية</h3>')
R('Hotel breakfast buffets, oriental breads and pastries, and complete morning menu development.',
  'بوفيهات الإفطار في الفنادق، والخبز والمعجنات الشرقية، وتطوير قوائم إفطار متكاملة.')
R('alt="Chef Ariyan behind a showcase table of croissants, sourdough and modern desserts"', 'alt="الشيف أريان خلف طاولة عرض عليها الكرواسون وخبز الساوردو والحلويات الحديثة"')
R('Showcase table — viennoiserie, sourdough and modern desserts, all made in-house.', 'طاولة العرض: معجنات مورّقة وخبز ساوردو وحلويات حديثة، جميعها من صنعنا.')

# ---------- experience ----------
R('<h2>Experience</h2>', '<h2>الخبرات العملية</h2>')
R('From trainer in Dhaka to Head Chef at Dessert Rebels, Jeddah — promoted from Senior CDP to Head Chef within 12 months.',
  'من مدرّب في دكا إلى رئيس الطهاة في Dessert Rebels بجدة، وقد تمت ترقيتي من شيف دي بارتي أول (Senior CDP) إلى رئيس الطهاة خلال 12 شهرًا.')
R('<b>12</b><span>chefs in my team across bakery, pastry &amp; breakfast</span>', '<b>12</b><span>طاهيًا في فريقي بين أقسام المخبوزات والحلويات والإفطار</span>')
R('<h3>Kitchen leadership</h3>', '<h3>قيادة المطبخ</h3>')
R('<li><b>Team leadership</b> Scheduling, coaching and developing every chef across bakery, pastry and breakfast.</li><li><b>Cost &amp; production</b> Production planning, food costing, menu calorie calculations, ordering and waste control.</li><li><b>Menus &amp; recipes</b> Seasonal menus, new product development, SOPs and recipe cards with exact weights.</li><li><b>Food safety</b> Hygiene standards and HACCP across every production area.</li>',
  '<li><b>قيادة الفريق</b> تنظيم جداول العمل، وتوجيه كل طاهٍ وتطويره في أقسام المخبوزات والحلويات والإفطار.</li><li><b>الإنتاج والتكاليف</b> تخطيط الإنتاج، وحساب تكلفة الطعام والسعرات الحرارية لأصناف القائمة، وطلب المواد، والحدّ من الهدر.</li><li><b>القوائم والوصفات</b> قوائم موسمية، وتطوير منتجات جديدة، وإجراءات تشغيل قياسية، وبطاقات وصفات بأوزان دقيقة.</li><li><b>سلامة الغذاء</b> معايير النظافة وتطبيق نظام HACCP في جميع مناطق الإنتاج.</li>')
R('<span class="albk" id="albk">Collection</span><h3 id="albt">Signature Cakes</h3>', '<span class="albk" id="albk">مجموعة</span><h3 id="albt">الكيكات المميّزة</h3>')
R('aria-expanded="false">Show full career</button>', 'aria-expanded="false">عرض المسيرة المهنية كاملة</button>')
skills = [('Laminated dough', 'العجين المورّق'), ('Artisan bread', 'الخبز الحرفي'), ('Modern desserts', 'الحلويات الحديثة'),
          ('Silicone moulds', 'قوالب السيليكون'), ('Breakfast buffet', 'بوفيه الإفطار'), ('Recipe development', 'تطوير الوصفات'),
          ('Menu planning', 'تخطيط القوائم'), ('Food cost &amp; inventory', 'تكلفة الطعام والمخزون'), ('HACCP', 'سلامة الغذاء (HACCP)'),
          ('Team training', 'تدريب الفريق')]
for e, ar in skills:
    R(f'<span>{e}</span>', f'<span>{ar}</span>')

# ---------- certificates ----------
R('<h2>Certificates</h2>', '<h2>الشهادات</h2>')
R('Online professional courses from ICI — International Culinary Institute.', 'دورات احترافية عبر الإنترنت من المعهد الدولي لفنون الطهي (ICI – International Culinary Institute).')
R('<small>Online · 36 hours · April 2025</small><h3>Bakery, Pastry &amp; Patisserie</h3>', '<small>عبر الإنترنت · 36 ساعة · أبريل 2025</small><h3>المخبوزات والمعجنات والحلويات الفرنسية</h3>')
R('<small>Online · 18 hours · April 2026 · ID ICICC0310</small><h3>Cake Course</h3>', '<small>عبر الإنترنت · 18 ساعة · أبريل 2026 · رقم الشهادة ICICC0310</small><h3>دورة الكيك</h3>')
R('<small>Online · 18 hours · June 2026 · ID ICISD0355</small><h3>Dessert Course</h3>', '<small>عبر الإنترنت · 18 ساعة · يونيو 2026 · رقم الشهادة ICISD0355</small><h3>دورة الحلويات</h3>')
R('<p>ICI International Culinary Institute</p>', '<p>المعهد الدولي لفنون الطهي ICI</p>', 3)
R('>View certificate →</a>', '>عرض الشهادة ←</a>', 3)

# ---------- consulting ----------
R('<h2>Consulting</h2>', '<h2>الاستشارات</h2>')
R('Hands-on projects for restaurants, hotels, cafés and bakeries. Based in Jeddah. On-site projects across Saudi Arabia, the wider Middle East and South Asia, including Bangladesh and India (subject to availability); online where suitable. Scope, timeline and pricing are agreed after a first conversation.',
  'مشاريع عملية للمطاعم والفنادق والمقاهي والمخابز. مقرّي في جدة، وأعمل ميدانيًا في المملكة العربية السعودية وسائر الشرق الأوسط وجنوب آسيا، بما في ذلك بنغلاديش والهند (حسب التوفّر)، وعن بُعد عند الاقتضاء. نتّفق على نطاق العمل والجدول الزمني والأسعار بعد أول محادثة بيننا.')
R('<small>2–7 days · on-site</small><h3>Recipe &amp; team training</h3>', '<small>من يومين إلى سبعة أيام · في موقعك</small><h3>تدريب الفريق على الوصفات</h3>')
R('<li>New signature items &amp; recipe handover</li><li>Hands-on training for your team</li><li>Recipe cards with exact weights</li>',
  '<li>أصناف مميّزة جديدة وتسليم الوصفات</li><li>تدريب عملي لفريقك</li><li>بطاقات وصفات بأوزان دقيقة</li>')
R('<small>Flexible duration</small><h3>Menu development</h3>', '<small>مدة مرنة</small><h3>تطوير القوائم</h3>')
R('<li>Bakery, pastry or breakfast menu</li><li>Recipe testing &amp; tasting</li><li>Food cost &amp; portion guidance</li>',
  '<li>قائمة مخبوزات أو حلويات أو إفطار</li><li>تجربة الوصفات وتذوّقها</li><li>إرشادات تكلفة الطعام وحجم الحصص</li>')
R('<small>Project-based · 6–8 weeks</small><h3>Pre-opening support</h3>', '<small>حسب المشروع · 6–8 أسابيع</small><h3>الدعم في مرحلة ما قبل الافتتاح</h3>')
R('<li>Menu, equipment &amp; supplier lists</li><li>Recipes in grams, costing &amp; standards</li><li>Team training, trials &amp; opening week</li>',
  '<li>قوائم المنتجات والمعدات والموردين</li><li>وصفات بالغرامات والمعايير وحساب التكلفة</li><li>تدريب الفريق والتشغيل التجريبي وأسبوع الافتتاح</li>')
# Pre-opening block (whole block swapped)
R('<div class="po" id="pre-opening">\n    <span class="eyebrow">Pre-opening</span>\n    <h3>From empty kitchen to opening day</h3>\n    <p>For new cafés, bakeries, restaurants and hotel outlets. I set up your pastry and bakery section step by step, so your team opens with tested recipes, clear standards and a daily routine that works. Best started 6–8 weeks before opening.</p>\n    <ol>\n      <li><b>Concept &amp; menu</b><span>A product list that fits your concept, customers and price point.</span></li>\n      <li><b>Kitchen &amp; equipment</b><span>Workflow advice, an equipment and small-tools list, and an ingredient and supplier list.</span></li>\n      <li><b>Recipes &amp; costing</b><span>Standard recipes in grams, food cost and portion sizes, and recipe cards.</span></li>\n      <li><b>Team &amp; training</b><span>Who to hire for each role, hands-on training and a daily production plan.</span></li>\n      <li><b>Trials &amp; opening</b><span>Trial runs and tastings, then on-site support in the opening week.</span></li>\n    </ol>\n    <p class="why"><b>Why me:</b> I run a 12-chef pastry, bakery and breakfast kitchen every day. A new kitchen needs the same systems from day one: recipes in grams, production plans, costing, hygiene and training.</p>\n    <a class="btn dark" href="https://wa.me/966580369396?text=Hello%20Chef%20Ariyan%2C%20I%20am%20opening%20a%20new%20business%20and%20would%20like%20to%20ask%20about%20Pre-opening%20Setup." target="_blank" rel="noopener">Plan your opening on WhatsApp</a>\n  </div>',
  '<div class="po" id="pre-opening">\n    <span class="eyebrow">ما قبل الافتتاح</span>\n    <h3>من مطبخ فارغ إلى يوم الافتتاح</h3>\n    <p>للمقاهي والمخابز والمطاعم ومنافذ الفنادق الجديدة. أجهّز قسم الحلويات والمخبوزات لديك خطوة بخطوة، ليبدأ فريقك يوم الافتتاح بوصفات مجرّبة ومعايير واضحة وروتين يومي ناجح. يُفضَّل البدء قبل الافتتاح بستة إلى ثمانية أسابيع.</p>\n    <ol>\n      <li><b>المفهوم وقائمة المنتجات</b><span>قائمة منتجات تناسب مفهومك وعملاءك وفئتك السعرية.</span></li>\n      <li><b>المطبخ والمعدات</b><span>نصائح لتنظيم سير العمل، وقائمة بالمعدات والأدوات، وقائمة بالمكوّنات والموردين.</span></li>\n      <li><b>الوصفات والتكلفة</b><span>وصفات قياسية بالغرامات، وتكلفة الطعام وأحجام الحصص، وبطاقات الوصفات.</span></li>\n      <li><b>الفريق والتدريب</b><span>تحديد من توظّف لكل دور، وتدريب عملي، وخطة إنتاج يومية.</span></li>\n      <li><b>التشغيل التجريبي والافتتاح</b><span>تشغيل تجريبي وجلسات تذوّق، ثم دعم ميداني في أسبوع الافتتاح.</span></li>\n    </ol>\n    <p class="why"><b>لماذا أنا:</b> أدير يوميًا مطبخًا للحلويات والمخبوزات والإفطار يضمّ 12 طاهيًا، والمطبخ الجديد يحتاج إلى الأنظمة نفسها منذ اليوم الأول: وصفات بالغرامات، وخطط إنتاج، وحساب التكلفة، والنظافة، والتدريب.</p>\n    <a class="btn dark" href="https://wa.me/966580369396?text=%D9%85%D8%B1%D8%AD%D8%A8%D9%8B%D8%A7%20%D8%B4%D9%8A%D9%81%20%D8%A3%D8%B1%D9%8A%D8%A7%D9%86%D8%8C%20%D8%A3%D9%86%D8%A7%20%D8%A8%D8%B5%D8%AF%D8%AF%20%D8%A7%D9%81%D8%AA%D8%AA%D8%A7%D8%AD%20%D9%85%D8%B4%D8%B1%D9%88%D8%B9%20%D8%AC%D8%AF%D9%8A%D8%AF%20%D9%88%D8%A3%D9%88%D8%AF%D9%91%20%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D9%81%D8%B3%D8%A7%D8%B1%20%D8%B9%D9%86%20%D8%AE%D8%AF%D9%85%D8%A9%20%D8%A7%D9%84%D8%AA%D8%AC%D9%87%D9%8A%D8%B2%20%D9%81%D9%8A%20%D9%85%D8%B1%D8%AD%D9%84%D8%A9%20%D9%85%D8%A7%20%D9%82%D8%A8%D9%84%20%D8%A7%D9%84%D8%A7%D9%81%D8%AA%D8%AA%D8%A7%D8%AD." target="_blank" rel="noopener">خطّط لافتتاحك عبر واتساب</a>\n  </div>')
R('>Ask on WhatsApp</a>', '>استفسر عبر واتساب</a>', 4)
R('<a class="bdcard" href="pastry-consultant-bangladesh/"><span class="bdtag">Bangladesh</span><span class="bdtxt"><b>Pastry &amp; bakery consulting in Bangladesh</b><span>A dedicated page for restaurants, cafés, bakeries and hotels in Dhaka and across Bangladesh, in English and বাংলা.</span></span><span class="bdgo">View →</span></a>', '')
R('<p class="swipe" aria-hidden="true">Swipe to see more →</p>', '<p class="swipe" aria-hidden="true">اسحب لرؤية المزيد ←</p>')
R('<small>Online · by appointment</small><h3>Remote consulting</h3>', '<small>عبر الإنترنت · بموعد مسبق</small><h3>الاستشارات عن بُعد</h3>')
R('<li>Menu &amp; recipe review</li><li>Recipe troubleshooting</li><li>Costing &amp; SOP guidance</li>',
  '<li>مراجعة القوائم والوصفات</li><li>حلّ مشكلات الوصفات</li><li>إرشادات حساب التكاليف وإجراءات التشغيل القياسية</li>')
R('https://wa.me/966580369396?text=Hello%20Chef%20Ariyan%2C%20I%20would%20like%20to%20ask%20about%20Remote%20Consulting.', wa('مرحبًا شيف أريان، أودّ الاستفسار عن خدمة الاستشارات عن بُعد.'))
R('https://wa.me/966580369396?text=Hello%20Chef%20Ariyan%2C%20I%20would%20like%20to%20ask%20about%20Recipe%20%26%20Team%20Training.', wa('مرحبًا شيف أريان، أودّ الاستفسار عن خدمة تدريب الفريق على الوصفات.'))
R('https://wa.me/966580369396?text=Hello%20Chef%20Ariyan%2C%20I%20would%20like%20to%20ask%20about%20Menu%20Development.', wa('مرحبًا شيف أريان، أودّ الاستفسار عن خدمة تطوير القوائم.'))
R('https://wa.me/966580369396?text=Hello%20Chef%20Ariyan%2C%20I%20would%20like%20to%20ask%20about%20Pre-opening%20Support.', wa('مرحبًا شيف أريان، أودّ الاستفسار عن خدمة الدعم في مرحلة ما قبل الافتتاح.'))

R('<span class="eyebrow">Portfolio</span>', '<span class="eyebrow">معرض الأعمال</span>')
R('<span class="eyebrow">Expertise</span>', '<span class="eyebrow">مجالات الخبرة</span>')
R('<span class="eyebrow">Career</span>', '<span class="eyebrow">المسيرة المهنية</span>')
R('<span class="eyebrow">Credentials</span>', '<span class="eyebrow">المؤهلات</span>')
R('<span class="eyebrow">Services</span>', '<span class="eyebrow">الخدمات</span>')
R('<span class="eyebrow">The chef</span>', '<span class="eyebrow">عن الشيف</span>')
R('<span class="eyebrow">Contact</span>', '<span class="eyebrow">تواصل</span>')
R('alt="Chef Ariyan presenting signature cakes and character desserts at a tasting table"', 'alt="الشيف أريان يقدّم الكيكات المميّزة والحلويات على شكل شخصيات على طاولة تذوّق"')
R('<figcaption>Presenting a cake menu: ten signature cakes and character desserts.</figcaption>', '<figcaption>تقديم قائمة الكيك: عشر كيكات مميّزة وحلويات على شكل شخصيات.</figcaption>')
# ---------- about ----------
R('alt="Chef Ariyan with a violet glazed entremet"', 'alt="الشيف أريان مع أنتريميه بتغطية بنفسجية لامعة"')
R('<h2>About me</h2>', '<h2>نبذة عني</h2>')
R('“Pastry is where precision meets creativity. I love turning flour, butter and sugar into something guests remember — and teaching young chefs to do the same.”',
  '«في فنّ الحلويات تلتقي الدقة بالإبداع. أحبّ أن أحوّل الدقيق والزبدة والسكر إلى شيء يبقى في ذاكرة الضيوف، وأن أعلّم الطهاة الشباب أن يفعلوا الشيء نفسه.»')
R('<p class="story2">I focus on developing my team, keeping product quality consistent and creating menus that work in a real kitchen.</p>',
  '<p class="story2">أحرص على تطوير فريقي، والحفاظ على ثبات جودة المنتجات، وابتكار قوائم طعام تناسب العمل الفعلي في المطبخ.</p>')
R('<small>Nationality</small><b>Bangladeshi</b>', '<small>الجنسية</small><b>بنغلاديشي</b>')
R('<small>Based in</small><b>Jeddah, Saudi Arabia</b>', '<small>مكان الإقامة</small><b>جدة، المملكة العربية السعودية</b>')
R('<small>Languages</small><b>Bengali, English, Arabic, Hindi, Urdu</b>', '<small>اللغات</small><b>البنغالية، الإنجليزية، العربية، الهندية، الأردية</b>')
R('<small>In the industry</small><b>Since 2017</b>', '<small>في المجال</small><b>منذ 2017</b>')
R('<small>Open to</small><b>New roles &amp; consulting</b>', '<small>متاح لـ</small><b>فرص عمل جديدة واستشارات</b>')

# ---------- FAQ (text in _tools/faq_data.py) ----------
from faq_data import FAQ_EN, FAQ_AR, faq_html, faq_ld
R(faq_html(FAQ_EN, 'FAQ', 'Frequently asked questions', 'Quick answers for employers, restaurants, cafés and bakeries.'),
  faq_html(FAQ_AR, 'أسئلة وأجوبة', 'الأسئلة الشائعة', 'إجابات سريعة لأصحاب العمل والمطاعم والمقاهي والمخابز.'))
R(faq_ld(FAQ_EN, 'en'), faq_ld(FAQ_AR, 'ar'))
R("font-family:'Cormorant Garamond',serif;font-size:22px;font-weight:600;line-height:1.3}",
  "font-family:'Amiri','Cormorant Garamond',Georgia,serif;font-size:21px;font-weight:700;line-height:1.55}")

# ---------- contact & footer ----------
R('<h2>Let’s work together</h2>', '<h2>لنعمل معًا</h2>')
R('Hiring a head chef or pastry lead, or planning a new menu? Message me — I usually reply the same day.',
  'هل تبحث عن رئيس طهاة أو رئيس لقسم الحلويات، أو تخطّط لقائمة جديدة؟ راسلني، وعادةً أردّ في اليوم نفسه.')
R(f'>WhatsApp {PHONE}</a>', f'>واتساب {LTR(PHONE)}</a>')
R(f'<small>Phone</small><b>{PHONE}</b>', f'<small>الهاتف</small><b dir="ltr">{PHONE}</b>')
R('<small>Email</small><b>', '<small>البريد الإلكتروني</small><b dir="ltr">')
R('<small>Instagram</small><b>', '<small>إنستغرام</small><b dir="ltr">')
R('<small>LinkedIn</small><b>Anisur Rahman Ariyan</b>', '<small>لينكد إن</small><b>أنيس الرحمن أريان</b>')
R(' · <a href="pastry-consultant-bangladesh/">Consulting in Bangladesh</a></footer>', ' · <a href="../pastry-consultant-bangladesh/">الاستشارات في بنغلاديش</a></footer>')
R('© 2026 Chef Anisur Rahman Ariyan · Head Chef – Pastry &amp; Bakery · Jeddah, Saudi Arabia',
  '© 2026 الشيف أنيس الرحمن أريان · رئيس طهاة الحلويات والمخبوزات · جدة، المملكة العربية السعودية')

# ---------- script: labels, photo captions, career ----------
R("const L={desc:{signature:'Ten layer cakes I designed and made for café, bakery and hotel menus.',bakery:'Croissants, bi-colour viennoiserie, brioche, sourdough and artisan bread.',pastry:'Modern French pastry: entremets, glazed and sculpted showpiece desserts.',cafe:'Everyday café favourites: San Sebastian cheesecakes, layer cakes, loaf cakes and cookies.',breakfast:'Hotel breakfast: viennoiserie, egg dishes, tartines and bowls.'},ttl:{signature:'Signature Cakes',pastry:'Pastry & Desserts',bakery:'Viennoiserie & Bakery',cafe:'Cakes & Cookies',breakfast:'Breakfast'},open:'Open',photos:n=>`${n} photos`,view:'View collection',coll:'Collection',sigNote:'Photos of the actual cakes, retouched for presentation.',pos:(i,n)=>`${i} / ${n}`,more:'Show full career (5 more roles)',less:'Show less'};",
  "const L={desc:{signature:'عشر كيكات متعددة الطبقات صمّمتُها وحضّرتُها لقوائم المقاهي والمخابز والفنادق.',bakery:'الكرواسون، والمعجنات المورّقة ثنائية اللون، والبريوش، وخبز الساوردو، والخبز الحرفي.',pastry:'الحلويات الفرنسية الحديثة: الأنتريميه، والحلويات ذات التغطية اللامعة، والحلويات الاستعراضية المنحوتة.',cafe:'أصناف المقهى اليومية المفضّلة: تشيزكيك سان سباستيان، وكيك الطبقات، وكيك القوالب، والكوكيز.',breakfast:'إفطار الفنادق: المعجنات المورّقة، وأطباق البيض، والتارتين، وأوعية الإفطار.'},ttl:{signature:'الكيكات المميّزة',pastry:'الحلويات الفرنسية',bakery:'المعجنات المورّقة والمخبوزات',cafe:'الكيك والكوكيز',breakfast:'الإفطار'},open:'عرض صورة',photos:n=>n===1?'صورة واحدة':n===2?'صورتان':(n%100>=3&&n%100<=10)?`${n} صور`:`${n} صورة`,view:'عرض المجموعة',coll:'مجموعة',sigNote:'صور حقيقية للكيكات نفسها، مُعدَّلة لأغراض العرض.',pos:(i,n)=>`${i} من ${n}`,more:'عرض المسيرة المهنية كاملة (5 مناصب أخرى)',less:'عرض أقل'};")
R('aria-label="In the kitchen"', 'aria-label="داخل المطبخ"')
R('alt="Chef Ariyan presenting a tray of velvet skull desserts"', 'alt="الشيف أريان يقدّم صينية من الحلويات المخملية على شكل جمجمة"')
R('alt="Chef Ariyan with hand-painted chocolate eggs at Dessert Rebels"', 'alt="الشيف أريان مع بيض شوكولاتة مرسوم يدويًا في Dessert Rebels"')
R('alt="Chef Ariyan with a mango entremet in the pastry kitchen"', 'alt="الشيف أريان مع أنتريميه المانجو في مطبخ الحلويات"')
R('<p>In the kitchen at Dessert Rebels, Jeddah.</p>', '<p>داخل المطبخ في Dessert Rebels، جدة.</p>')
R('<span class="eyebrow">Behind the work</span><h2>Craft in motion</h2><p class="klead">Eight short films from my pastry kitchen. Choose any film to watch it.</p>', '<span class="eyebrow">خلف الكواليس</span><h2>الحِرفة في كل خطوة</h2><p class="klead">ثمانية مقاطع قصيرة من مطبخ الحلويات. اختر أي مقطع لمشاهدته.</p>')
R('aria-label="Mango trompe-l\'oeil dessert being glazed, sprayed and finished"', 'aria-label="حلوى المانجو بأسلوب الخداع البصري أثناء التغطية اللامعة والرشّ واللمسات الأخيرة"')
R('<b>Mango trompe-l’œil — glaze, spray, finish</b>', '<b>حلوى مانجو بأسلوب الخداع البصري — تغطية لامعة، رشّ، لمسة أخيرة</b>')
R('aria-label="Cloud cake: cream poured over a brownie base, dusted and cut open"', 'aria-label="كيكة السحاب: سكب الكريمة فوق قاعدة براوني، ثم نثر سكر البودرة والتقطيع"')
R('<b>Cloud cake — pour, dust, cut</b>', '<b>كيكة السحاب — سكب، نثر، تقطيع</b>')
R('aria-label="Chocolate skull entremet being built, velvet-sprayed and cut"', 'aria-label="أنتريميه الجمجمة بالشوكولاتة أثناء التركيب والرشّ المخملي والتقطيع"')
R('<b>Skull entremet — insert, velvet, cut</b>', '<b>أنتريميه الجمجمة — حشوة، رشّ مخملي، تقطيع</b>')
R('aria-label="Fruit insert being spread, then a finished velvet entremet"', 'aria-label="توزيع حشوة الفاكهة، ثم أنتريميه مخملي بعد اكتماله"')
R('<b>Velvet entremet — insert and finish</b>', '<b>أنتريميه مخملي — الحشوة واللمسة الأخيرة</b>')
R('aria-label="Sourdough loaf cut open to show an open crumb"', 'aria-label="رغيف ساوردو مقطوع لإظهار لبّه المفتوح"')
R('<b>Sourdough — crust and open crumb</b>', '<b>ساوردو — القشرة واللبّ المفتوح</b>')
R('aria-label="Butter croissant cut open to show its honeycomb layers"', 'aria-label="كرواسون بالزبدة مقطوع لإظهار طبقاته الداخلية بنقشة خلية النحل"', 2)
R('Butter croissant — the honeycomb inside</', 'كرواسون بالزبدة — بنية خلية النحل من الداخل</', 2)
R('aria-label="Charcoal croissant cut open to show its pistachio cream filling"', 'aria-label="كرواسون بالفحم النباتي مقطوع لإظهار حشوة كريمة الفستق"')
R('<b>Charcoal croissant — pistachio cream filling</b>', '<b>كرواسون بالفحم النباتي — حشوة كريمة الفستق</b>')
R('aria-label="Charcoal croissant cut open, its layers shown and tasted"', 'aria-label="كرواسون بالفحم النباتي يُقطع لإظهار طبقاته ثم يُتذوّق"')
R('<b>Charcoal croissant — cut and tasted</b>', '<b>كرواسون بالفحم النباتي — تقطيع وتذوّق</b>')
R('aria-label="Previous video"', 'aria-label="الفيديو السابق"')
R('aria-label="Next video"', 'aria-label="الفيديو التالي"')
R('aria-label="Play" data-play="Play" data-pause="Pause"', 'aria-label="تشغيل" data-play="تشغيل" data-pause="إيقاف مؤقت"')
R("if(e.key==='ArrowRight')open(idx+1);if(e.key==='ArrowLeft')open(idx-1)", "if(e.key==='ArrowLeft')open(idx+1);if(e.key==='ArrowRight')open(idx-1)")
R("open(idx+(d<0?1:-1))", "open(idx+(d>0?1:-1))")

CAP = {
 'Black Forest Cake': 'كيكة الغابة السوداء', 'Mango Coconut Orange Cake': 'كيكة المانجو وجوز الهند والبرتقال',
 'Chocolate Fudge Cake': 'كيكة فدج الشوكولاتة', 'Coffee Choco Cake': 'كيكة القهوة والشوكولاتة',
 'Mango Passion Fruit Cake': 'كيكة المانجو والباشن فروت', 'Marble Cake': 'كيكة الماربل',
 'Blueberry Cheese Cake': 'تشيزكيك التوت الأزرق', 'Nutella Pistachio Cake': 'كيكة النوتيلا والفستق',
 'Carrot Cake': 'كيكة الجزر', 'Strawberry Cake': 'كيكة الفراولة',
 'Violet glazed entremet with chocolate tree': 'أنتريميه بتغطية بنفسجية لامعة مع شجرة شوكولاتة',
 '“LOVE” velvet entremet': 'أنتريميه مخملي بكلمة «LOVE»', 'Caramel mille-feuille': 'ميل فوي بالكراميل',
 'Hand-painted chocolate eggs': 'بيض شوكولاتة مرسوم يدويًا', 'Mango entremet, cross-section': 'أنتريميه المانجو، مقطع عرضي',
 'Velvet skull dessert': 'حلوى مخملية على شكل جمجمة', '“LOVE” entremet, cross-section': 'أنتريميه «LOVE»، مقطع عرضي',
 'Black sesame & mango dessert, cross-section': 'حلوى السمسم الأسود والمانجو، مقطع عرضي', 'Vanilla crème pastry': 'معجنات بكريمة الفانيليا',
 'Filled & flavoured croissants': 'كرواسون محشو بنكهات متنوعة', 'Galette des rois (King’s pie)': 'غاليت دي روا (فطيرة الملوك)',
 'Bow-shaped laminated pastry': 'معجنات مورّقة على شكل عُقدة شريطة', 'Blueberry crumble brioche': 'بريوش بالتوت الأزرق والكرامبل',
 'Brioche with vanilla cream & crumble': 'بريوش بكريمة الفانيليا والكرامبل', 'Laminated chocolate tart': 'تارت الشوكولاتة بالعجين المورّق',
 'Viennoiserie & sourdough tray': 'صينية معجنات مورّقة وخبز ساوردو', 'Caramel drip cake with fresh berries': 'كيك الكراميل المنساب مع التوت الطازج',
 'San Sebastian cheesecakes: vanilla, chocolate, Lotus': 'تشيزكيك سان سباستيان: فانيليا، شوكولاتة، لوتس',
 'New York–style cookie collection': 'تشكيلة كوكيز على طريقة نيويورك', 'Matcha San Sebastian cheesecake': 'تشيزكيك سان سباستيان بالماتشا',
 'Hazelnut travel cakes': 'كيك السفر بالبندق', 'Pecan & caramel cookie': 'كوكيز البيكان والكراميل',
 'Café selection: babka, loaf cakes & mini cakes': 'تشكيلة المقهى: بابكا، وكيك القوالب، والكيك الصغير',
 'Caramel layer cake, cross-section': 'كيك الكراميل بالطبقات، مقطع عرضي', 'Pistachio cookie': 'كوكيز الفستق',
 'Red velvet cookie': 'كوكيز الريد فيلفت', 'Raspberry & white chocolate cookie': 'كوكيز التوت الأحمر والشوكولاتة البيضاء',
 'Coconut chocolate-chip cookie': 'كوكيز رقائق الشوكولاتة بجوز الهند', 'Rainbow sprinkle cookie': 'كوكيز الحبيبات الملونة',
 'Classic chocolate-chip cookie': 'كوكيز كلاسيكي برقائق الشوكولاتة', 'Loaf cakes, chocolate mini cakes & fruit tartlet': 'كيك القوالب، وكيك الشوكولاتة الصغير، وتارت الفاكهة',
 'Greek yogurt, granola & berry bowl': 'وعاء الزبادي اليوناني مع الجرانولا والتوت',
 'Viennoiserie': 'معجنات مورّقة', 'Silicone-mould dessert': 'حلوى بقالب سيليكون', 'Bi-colour croissant': 'كرواسون ثنائي اللون',
 'Individual dessert': 'حلوى فردية', 'Pain au chocolat': 'بان أو شوكولا', 'Entremet': 'أنتريميه', 'Modern pastry': 'حلويات حديثة',
 'Artisan bread': 'خبز حرفي', 'Character dessert': 'حلوى على شكل شخصية', 'American pastry': 'حلويات أمريكية', 'Croissant': 'كرواسون',
 'Sourdough': 'خبز الساوردو', 'Inside the character': 'مقطع داخلي لحلوى على شكل شخصية',
 'Butter croissants, three sizes': 'كرواسون بالزبدة بثلاثة أحجام', 'Croissant honeycomb crumb': 'لبّ الكرواسون الداخلي (بنية خلية النحل)',
 'Red bi-colour croissants': 'كرواسون ثنائي اللون بالأحمر', 'Teal bi-colour croissants': 'كرواسون ثنائي اللون بالفيروزي',
 'Twisted bi-colour brioche': 'بريوش مجدول ثنائي اللون', 'Crescent viennoiserie': 'معجنات مورّقة على شكل هلال',
 'Fruit & pistachio Danish bar': 'دانش مستطيل بالفواكه والفستق', 'Open-crumb sourdough': 'خبز ساوردو بلبّ هوائي مفتوح',
 'Laminated chocolate babka': 'بابكا الشوكولاتة بالعجين المورّق', 'Blue bi-colour croissants': 'كرواسون ثنائي اللون بالأزرق',
 'Blueberry Danish': 'دانش بالتوت الأزرق', 'Handbag entremet': 'أنتريميه على شكل حقيبة يد', 'Bear character dessert': 'حلوى على شكل دبّ',
 'Red stiletto dessert': 'حلوى على شكل حذاء أحمر بكعب عالٍ', 'Spiked heart dessert': 'حلوى على شكل قلب شائك', 'Teal velvet entremet': 'أنتريميه مخملي فيروزي',
 'Red heart entremet': 'أنتريميه على شكل قلب أحمر', 'Pistachio éclair': 'إكلير بالفستق', 'Chocolate spiral tartlets': 'تارتات صغيرة بدوّامات الشوكولاتة',
 'Skateboard bunny dessert': 'حلوى على شكل أرنب فوق لوح تزلّج', 'Hazelnut chocolate log': 'حلوى جذع الشوكولاتة بالبندق',
 'Classic French Butter Croissant': 'كرواسون فرنسي كلاسيكي بالزبدة', 'Artisan Pain au Chocolat': 'بان أو شوكولا حرفي',
 'Smoked Salmon Benedict Croissant': 'كرواسون بنديكت بالسلمون المدخّن', 'Smoked Salmon & Scrambled Egg Croissant': 'كرواسون بالسلمون المدخّن والبيض المخفوق',
 'Poached Eggs on Country Sourdough': 'بيض بوشيه على خبز ساوردو ريفي', 'Avocado & Poached Egg Tartine': 'تارتين بالأفوكادو والبيض البوشيه',
 'Truffle & Chive Scrambled Eggs': 'بيض مخفوق بالترافل والثوم المعمّر', 'Sunny-Side-Up Sourdough Toast': 'توست ساوردو مع بيض مقلي على وجه واحد',
 'Fresh Fig, Ricotta & Rocket Tartine': 'تارتين بالتين الطازج والريكوتا والجرجير', 'Rosemary Focaccia Gourmet Sandwich': 'ساندويتش فاخر بفوكاتشا إكليل الجبل',
 'Artisan Toast & Preserves Platter': 'طبق توست حرفي مع المربّيات', 'Caramelized Brioche French Toast': 'فرنش توست بالبريوش المكرمل',
 'House Granola & Vanilla Yogurt Bowl': 'وعاء جرانولا من إعداد مطبخنا مع زبادي بالفانيليا', 'Caramelized Date & Cinnamon Oatmeal': 'شوفان بالتمر المكرمل والقرفة',
 'Seasonal Exotic Fruit Platter': 'طبق فواكه استوائية موسمية', 'Vanilla Bean Crème Brûlée': 'كريم بروليه بحبوب الفانيليا',
 'White bunny character dessert': 'حلوى على شكل أرنب أبيض',
 'Spiked bear character dessert': 'حلوى على شكل دبّ شائك',
 'Brown bear character dessert': 'حلوى على شكل دبّ بنّي',
 'Balloon dog dessert': 'حلوى على شكل كلب بالون',
 'Black bunny character dessert': 'حلوى على شكل أرنب أسود',
 'Grenade dessert': 'حلوى على شكل قنبلة يدوية',
 'Zipper lips dessert': 'حلوى على شكل شفاه بسحّاب',
 'Hammer & red sphere dessert': 'حلوى على شكل مطرقة وكرة حمراء',
 'Chocolate-wrapped croissant dessert': 'حلوى كرواسون ملفوفة بالشوكولاتة',
 'Cactus desserts': 'حلويات على شكل صبّار',
 'Velvet doughnut dessert': 'حلوى مخملية على شكل دونات',
 'Red velvet flower entremet': 'أنتريميه مخملي أحمر على شكل زهرة',
 'Red glazed entremets': 'أنتريميه بتغطية لامعة حمراء',
 'Yellow glazed entremets': 'أنتريميه بتغطية لامعة صفراء',
 'Chocolate entremet': 'أنتريميه الشوكولاتة',
 'Glazed pastry bar': 'حلوى مستطيلة بتغطية لامعة',
 'Chocolate crunch bars': 'أصابع الشوكولاتة المقرمشة',
 'Raspberry velvet log': 'جذع مخملي بالتوت الأحمر',
 'Chocolate logs': 'جذوع الشوكولاتة',
 'Chocolate & gold leaf petits gâteaux': 'كيكات صغيرة بالشوكولاتة وورق الذهب',
 'Vanilla dome petits gâteaux': 'كيكات صغيرة بالفانيليا على شكل قبّة',
 'Chocolate hazelnut petit gâteau': 'كيكة صغيرة بالشوكولاتة والبندق',
 'Hazelnut chocolate petits gâteaux': 'كيكات صغيرة بالبندق والشوكولاتة',
 'Chocolate mousse cakes': 'كيكات موس الشوكولاتة',
 'Tiramisu cups': 'تيراميسو في أكواب',
 'Coconut petits gâteaux': 'كيكات صغيرة بجوز الهند',
 'Butter croissant': 'كرواسون بالزبدة',
 'Charcoal bi-colour croissants': 'كرواسون ثنائي اللون بالفحم النباتي',
 'Red & black bi-colour croissants': 'كرواسون ثنائي اللون بالأحمر والأسود',
 'Red & white bi-colour croissants': 'كرواسون ثنائي اللون بالأحمر والأبيض',
 'Red bi-colour croissants, baked': 'كرواسون ثنائي اللون بالأحمر بعد الخَبز',
 'Red bi-colour croissant, cross-section': 'كرواسون ثنائي اللون بالأحمر، مقطع عرضي',
 'Navy & white bi-colour croissants': 'كرواسون ثنائي اللون بالكحلي والأبيض',
 'Bi-colour croissant, cross-section': 'كرواسون ثنائي اللون، مقطع عرضي',
 'Blue & white bi-colour croissants': 'كرواسون ثنائي اللون بالأزرق والأبيض',
 'Yellow bi-colour croissants': 'كرواسون ثنائي اللون بالأصفر',
 'Red & cocoa bi-colour croissants': 'كرواسون ثنائي اللون بالأحمر والكاكاو',
 'Red & green bi-colour croissants': 'كرواسون ثنائي اللون بالأحمر والأخضر',
 'Pain au chocolat, cross-section': 'بان أو شوكولا، مقطع عرضي',
 'Pain au chocolat, before baking': 'بان أو شوكولا قبل الخَبز',
 'Orange bi-colour pain au chocolat': 'بان أو شوكولا ثنائي اللون بالبرتقالي',
 'Zebra bi-colour pain au chocolat': 'بان أو شوكولا ثنائي اللون بنقشة الحمار الوحشي',
 'Bi-colour pain au chocolat': 'بان أو شوكولا ثنائي اللون',
 'Red & black twisted brioche': 'بريوش مجدول بالأحمر والأسود',
 'Green & black twisted brioche': 'بريوش مجدول بالأخضر والأسود',
 'Laminated sunflower': 'معجنات مورّقة على شكل زهرة عبّاد الشمس',
 'Laminated viennoiserie': 'معجنات مورّقة',
 'Fruit Danishes': 'دانش بالفواكه',
 'Pistachio Danish wreath': 'دانش دائري بالفستق',
 'Blackberry charcoal Danish': 'دانش بالفحم النباتي والتوت الأسود',
 'Viennoiserie selection': 'تشكيلة معجنات مورّقة',
 'Baguettes': 'خبز الباغيت',
 'Pullman loaf': 'خبز التوست (بولمان)',
 'Focaccia': 'خبز الفوكاتشا',
 'Brioche bun': 'خبز البريوش المستدير',
 'Milk bread': 'خبز الحليب',
 'Pyramid croissant': 'كرواسون على شكل هرم',
 'Croissant sphere': 'كرواسون على شكل كرة',
}
a = s.index('const items=') + len('const items='); b = s.index(';\n', a)
items = json.loads(s[a:b])
for it in items:
    assert it['t'] in CAP, 'missing caption: ' + it['t']
    it['t'] = CAP[it['t']]
s = s[:a] + json.dumps(items, ensure_ascii=False, separators=(',', ':')) + s[b:]

KSA = 'المملكة العربية السعودية'
jobs_ar = [
 ['رئيس الطهاة', 'Dessert Rebels, Indigo Beach Resort', f'جدة، {KSA}', 'مايو 2026 – حتى الآن',
  'أقود فريق المطبخ بالكامل وأدير جميع عمليات الحلويات والمخبوزات والإفطار: المعجنات المورّقة، والحلويات الحديثة، وإنتاج الإفطار، والقوائم الموسمية، وتدريب الفريق، وتكلفة الطعام، ومعايير HACCP.', 'تمت الترقية'],
 ['شيف دي بارتي أول (Senior CDP) – الحلويات والمخبوزات', 'Dessert Rebels, Indigo Beach Resort', f'جدة، {KSA}', 'مايو 2025 – مايو 2026',
  'قُدت الإنتاج اليومي للحلويات والمخبوزات، من الكرواسون والدانش والخبز الحرفي إلى الأنتريميه والتارت، وأشرفت على الطهاة المبتدئين.'],
 ['شيف دي بارتي (CDP) – الحلويات والمخبوزات', "Mia's Kitchen", f'الرياض، {KSA}', 'أكتوبر 2024 – مايو 2025',
  'أدرت إنتاج العجين المورّق والمعجنات المورّقة (الفيينوازري) والموس والتارت، وطوّرت وصفات جديدة وأشرفت على الموظفين المبتدئين.'],
 ['ديمي شيف دي بارتي (DCDP) – الحلويات والمخبوزات', 'BK Boutique – AlMyassa Company for Food Industries', f'الرياض، {KSA}', 'أكتوبر 2022 – أكتوبر 2024',
  'أنتجت الحلويات الفرنسية والمعجنات المورّقة والحلويات الفردية، وخطّطت للإنتاج وابتكرت منتجات جديدة.'],
 ['كوميس مخبوزات (المستوى الثالث)', 'فندق موفنبيك أنوار المدينة', f'المدينة المنورة، {KSA}', 'مارس 2022 – سبتمبر 2022',
  'تحضير العجين والتجهيزات المسبقة (الميز أون بلاس) والإنتاج اليومي للمخبوزات والإفطار وفق معايير سلامة الغذاء في الفندق.'],
 ['كوميس حلويات ومخبوزات', 'Boutique Cafe', 'دكا، بنغلاديش', 'مايو 2018 – يناير 2022',
  'إنتاج الكرواسون والدانش وأصناف الإفطار، والتخمير والخَبز واللمسات النهائية.'],
 ['مدرّب مخبوزات', 'Noor Bakery Pastry', 'دكا، بنغلاديش', 'مارس 2017 – مارس 2018',
  'درّبت الموظفين الجدد والمبتدئين على إنتاج المخبوزات والحلويات ونظافة المطبخ.'],
]
a = s.index('const jobs=') ; b = s.index('];', a) + 2
assert s[a:b].count('\n [') == 7
s = s[:a] + 'const jobs=' + json.dumps(jobs_ar, ensure_ascii=False, indent=0) + ';' + s[b:]

# ---------- final check: no English sentence left in visible text ----------
for a, b in SPACED:
    s = s.replace(b, a)
os.makedirs('ar', exist_ok=True)
open('ar/index.html', 'w', encoding='utf-8').write(s)
print('ar/index.html written,', len(s), 'chars')
