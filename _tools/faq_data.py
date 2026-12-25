# FAQ content for the home page (English) and the Arabic page.
# index.html holds the English FAQ; build_ar.py swaps it for the Arabic one.
FAQ_EN = [
 ("Who is Chef Anisur Rahman Ariyan?",
  "I’m Anisur Rahman Ariyan (Chef Ariyan Ahmed), a Bangladeshi Head Chef – Pastry & Bakery at Dessert Rebels, Indigo Beach Resort in Jeddah, Saudi Arabia. I have nearly ten years of experience in hotel, resort and bakery kitchens, and trained with Dutch pastry chefs Peter Remmelzwaal and Roel Wagenaar."),
 ("What consulting services do you offer?",
  "Recipe and team training, menu development, pre-opening support for new bakeries, cafés, restaurants and hotels, and remote consulting for menu reviews, recipe troubleshooting and costing. Training includes written recipe cards with exact weights."),
 ('Can you set up a new pastry and bakery section before opening?',
  'Yes. I can plan the menu, write recipes in grams with costing, prepare equipment, ingredient and supplier lists, train your team and run trial days, then support you on-site in the opening week. It works best if we start 6–8 weeks before opening. I bring the systems I use every day running a 12-chef pastry, bakery and breakfast kitchen.'),
 ("Do you work outside Saudi Arabia?",
  "Yes. I’m based in Jeddah and take on-site projects across Saudi Arabia, the Middle East and South Asia, including Bangladesh and India, subject to availability. Menu reviews and recipe troubleshooting can also be done online."),
 ("What can you teach my team?",
  "Laminated doughs — classic and bi-colour croissants, pain au chocolat and Danish — sourdough and artisan bread, modern entremets, mousses and glazes, café cakes and cookies, and hotel breakfast items."),
 ("Which languages do you train in?",
  "Bengali, English, Arabic, Hindi and Urdu, so training can be given in the language your team understands best."),
 ("Are you open to a full-time role?",
  "Yes. I’m open to head chef and pastry & bakery leadership roles in Saudi Arabia and across the Middle East. You can download my CV or message me on WhatsApp."),
 ("How do we start, and what does it cost?",
  "Send a WhatsApp message with your business, city and what you need. Scope, timeline and fees are agreed after a first conversation."),
]
FAQ_AR = [
 ("من هو الشيف أنيس الرحمن أريان؟",
  "أنا أنيس الرحمن أريان (الشيف أريان أحمد)، بنغلاديشي الجنسية، رئيس طهاة الحلويات والمخبوزات في Dessert Rebels بمنتجع Indigo Beach في جدة، المملكة العربية السعودية. لديّ خبرة تقارب عشر سنوات في مطابخ الفنادق والمنتجعات والمخابز، وتدرّبتُ على يد طاهيَي الحلويات الهولنديَّين Peter Remmelzwaal وRoel Wagenaar."),
 ("ما الخدمات الاستشارية التي تقدّمها؟",
  "تدريب الفريق على الوصفات، وتطوير قوائم الطعام، والدعم في مرحلة ما قبل الافتتاح للمخابز والمقاهي والمطاعم والفنادق الجديدة، والاستشارات عن بُعد لمراجعة القوائم وحلّ مشكلات الوصفات وحساب التكاليف. ويشمل التدريب بطاقات وصفات مكتوبة بأوزان دقيقة."),
 ('هل يمكنك تجهيز قسم جديد للحلويات والمخبوزات قبل الافتتاح؟',
  'نعم. يمكنني تخطيط قائمة المنتجات، وكتابة الوصفات بالغرامات مع حساب التكلفة، وإعداد قوائم المعدات والمكوّنات والموردين، وتدريب فريقك وتنفيذ أيام تشغيل تجريبية، ثم دعمك ميدانيًا في أسبوع الافتتاح. ويكون ذلك أفضل إذا بدأنا قبل الافتتاح بستة إلى ثمانية أسابيع. وأعتمد في ذلك على الأنظمة التي أطبّقها يوميًا في إدارة مطبخ للحلويات والمخبوزات والإفطار يضمّ 12 طاهيًا.'),
 ("هل تعمل خارج المملكة العربية السعودية؟",
  "نعم. مقرّي في جدة، وأنفّذ مشاريع ميدانية في المملكة العربية السعودية والشرق الأوسط وجنوب آسيا، بما في ذلك بنغلاديش والهند، حسب التوفّر. ويمكن أيضًا مراجعة القوائم وحلّ مشكلات الوصفات عن بُعد."),
 ("ماذا يمكنك أن تعلّم فريقي؟",
  "العجين المورّق (الكرواسون الكلاسيكي وثنائي اللون، وبان أو شوكولا، والدانش)، وخبز الساوردو والخبز الحرفي، والأنتريميه الحديثة والموس والتغطيات اللامعة، وكيك المقاهي والكوكيز، وأصناف إفطار الفنادق."),
 ("بأيّ اللغات تقدّم التدريب؟",
  "البنغالية والإنجليزية والعربية والهندية والأردية، لذا يمكن تقديم التدريب باللغة التي يفهمها فريقك على أفضل وجه."),
 ("هل أنت منفتح على وظيفة بدوام كامل؟",
  "نعم. أرحّب بفرص العمل في مناصب رئيس الطهاة وقيادة أقسام الحلويات والمخبوزات في المملكة العربية السعودية وفي مختلف أنحاء الشرق الأوسط. يمكنك تحميل سيرتي الذاتية أو مراسلتي عبر واتساب."),
 ("كيف نبدأ، وكم التكلفة؟",
  "أرسل رسالة عبر واتساب تذكر فيها نوع نشاطك ومدينتك وما تحتاجه. نتّفق على نطاق العمل والجدول الزمني والأسعار بعد أول محادثة بيننا."),
]
import json, html
def faq_html(items, eyebrow, h2, lead):
    rows = "\n".join(f'      <details class="q"><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(a, quote=False)}</p></details>' for q, a in items)
    return f'''<section class="band" id="faq">
  <div class="wrap fq">
    <div><span class="eyebrow">{eyebrow}</span><h2>{h2}</h2><p class="lead">{lead}</p></div>
    <div class="qs">
{rows}
    </div>
  </div>
</section>'''
def faq_ld(items, lang):
    return '<script type="application/ld+json" id="faqld">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}, ensure_ascii=False) + '</script>'
FAQ_CSS = '''<style>
.fq{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(28px,5vw,64px);align-items:start}
.qs{border-top:1px solid var(--ink)}
.q{border-bottom:1px solid var(--line)}
.q summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:18px;padding:17px 0;font-family:'Cormorant Garamond',serif;font-size:22px;font-weight:600;line-height:1.3}
.q summary::-webkit-details-marker{display:none}
.q summary::after{content:"+";font-family:Inter,sans-serif;font-weight:400;font-size:22px;line-height:1.2;color:var(--acc);transition:transform .2s}
.q[open] summary::after{transform:rotate(45deg)}
.q summary:hover{color:var(--acc)}
.q p{color:var(--mute);font-size:15.5px;line-height:1.65;padding:0 0 18px;max-width:62ch}
@media(max-width:860px){.fq{grid-template-columns:1fr;gap:8px}.q summary{font-size:20px}}
</style>'''
