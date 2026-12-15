"""Six Telegram series of Oct–Nov 2026 (Fatimiyya and Baqiyyatullah), four languages, from the channels' own posts.

  mother-of-the-pure-imams-in-the-quran   🏴 The Mother of the Pure Imams in the Noble Qur'an   (7 posts, 25 Oct – 16 Nov)
  seerah-fatimi                           🏵 Seerah Fatimi                                       (8, 4 Oct – 29 Nov)
  she-was-a-light-named-fatimah           🕯 She was a light, and so she was named Fatimah        (8, 29 Sep – 12 Nov)
  fatimi-supplications                    ▪️ the daily supplications of Lady Fatimah             (7, 29 Sep – 13 Nov)
  peace-be-upon-baqiyyatullah             🌿 Chapter 1, Parts 1–9                                 (6 Oct – 18 Nov; Arabic has no Part 1)
  baqiyyatullah-is-best-for-you           the names and titles of Baqiyyatullah, one verse each   (7, the long posts since 29 Sep)

Text = the posts word for word (work/tg/scan-<lang>.json, made by tg_scan.py). Removed: hashtags, divider lines, the @channel
footer, reaction counts, the emoji that open lines. A vowelled Arabic line is a quotation box, the ❝ line after it its translation;
📚 / 📖 lines are citations. Part N is the same post in every language; a part a channel never posted has no page in that language.
The titles series re-posted five verses in a longer form in November: those parts use the newer post, and the short video posts
(Aug – mid-Sep) are left out. A series without a picture of its own uses the site's default card.
A part whose post came with its own picture (the photo message just before the text, saved as images/tg-series/<slug>-<n>.jpg)
gets that picture; the other parts show the series cover.
Series names and descriptions are my wording (unreviewed).
usage: python3 build_tg_series.py [slug ...] [--dry]     then build_sitemap.py, build_taxo.py, check_site.py
"""
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
import json, os, re, sys, html, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_articles import *
import build_articles as BA
import build_mourning as M
from PIL import Image, ImageFilter, ImageEnhance

LANGS4 = ['en', 'ar', 'fa', 'ur']
D = ROOT + 'images/articles/'
SER = {
 'mother-of-the-pure-imams-in-the-quran': dict(
    pic='images/mother-of-the-pure-imams-in-the-quran.jpg', head='mark:🕯',
    name={'en': 'The Mother of the Pure Imams (p) in the Noble Qur’an', 'ar': 'أمّ الأئمّة الأطهار (ع) في القرآن الكريم', 'fa': 'امّ الأئمّه الأطهار (س) در قرآن کریم', 'ur': 'امّ الائمّہ الاطہار (س) قرآنِ کریم میں'},
    desc={'en': 'Verses of the Qur’an that, in the narrations of the Ahl al-Bayt (p), refer to Lady Fatimah al-Zahra (p), and her sufferings.',
          'ar': 'آيات من القرآن الكريم تشير، بحسب روايات أهل البيت (ع)، إلى السيدة فاطمة الزهراء (ع) وإلى مصائبها.',
          'fa': 'آیاتی از قرآن کریم که بنا بر روایات اهل بیت (ع) به حضرت فاطمه زهرا (س) و مصائب ایشان اشاره دارد.',
          'ur': 'قرآنِ کریم کی وہ آیات جو اہلِ بیت (ع) کی روایات کے مطابق حضرت فاطمہ زہرا (س) اور ان کے مصائب کی طرف اشارہ کرتی ہیں۔'},
    parts=[{'en': 23856, 'fa': 23062, 'ar': 594, 'ur': 638}, {'en': 23931, 'fa': 23122, 'ar': 654, 'ur': 698}, {'en': 24023, 'fa': 23211, 'ar': 741, 'ur': 789},
           {'en': 24035, 'fa': 23222, 'ar': 750, 'ur': 798}, {'en': 24045, 'fa': 23232, 'ar': 761, 'ur': 808}, {'en': 24051, 'fa': 23238, 'ar': 767, 'ur': 816},
           {'en': 24057, 'fa': 23244, 'ar': 773, 'ur': 822}]),
 'seerah-fatimi': dict(
    pic='images/tg-series/seerah-fatimi-1.jpg', head='mark:🏵',
    name={'en': 'Seerah Fatimi', 'ar': 'السيرة الفاطمية', 'fa': 'سیره فاطمی', 'ur': 'سیرتِ فاطمی'},
    desc={'en': 'Short readings on the station of Lady Fatimah al-Zahra (p): her names, her place in the Qur’an and her relation to the Wilayah.',
          'ar': 'قراءات قصيرة في مقام السيدة فاطمة الزهراء (ع): أسماؤها، ومكانتها في القرآن، وصلتها بالولاية.',
          'fa': 'نوشتارهایی کوتاه درباره‌ی جایگاه حضرت فاطمه زهرا (س): نام‌ها، جایگاه ایشان در قرآن و نسبت ایشان با ولایت.',
          'ur': 'حضرت فاطمہ زہرا (س) کے مقام پر مختصر تحریریں: ان کے نام، قرآن میں ان کا مقام اور ولایت سے ان کا تعلق۔'},
    parts=[{'en': 23655, 'fa': 22872, 'ar': 414, 'ur': 448}, {'en': 23715, 'fa': 22924, 'ar': 461, 'ur': 500}, {'en': 23777, 'fa': 22984, 'ar': 518, 'ur': 558},
           {'en': 23862, 'fa': 23067, 'ar': 599, 'ur': 643}, {'en': 23927, 'fa': 23120, 'ar': 652, 'ur': 694}, {'en': 23994, 'fa': 23183, 'ar': 714, 'ur': 761},
           {'en': 24053, 'fa': 23240, 'ar': 769, 'ur': 818}, {'en': 24141, 'fa': 23328, 'ar': 858, 'ur': 907}, {'en': 24181, 'fa': 23363, 'ar': 893, 'ur': 944}]),
 'she-was-a-light-named-fatimah': dict(
    pic=None, head='last',
    name={'en': 'She Was a Light, and So She Was Named Fatimah', 'ar': 'كانت نورًا فسُمّيت فاطمة', 'fa': 'نوری بود، پس فاطمه نامیده شد', 'ur': 'وہ نور تھیں، سو فاطمہ کہلائیں'},
    desc={'en': 'The names and titles of Lady Fatimah al-Zahra (p), one at a time, through mourning, tawassul and the hadith.',
          'ar': 'أسماء السيدة فاطمة الزهراء (ع) وألقابها، واحدًا واحدًا، بالرثاء والتوسّل وشرح الحديث.',
          'fa': 'اسامی و القاب حضرت فاطمه زهرا (س)، یکی پس از دیگری، در قالب ذکر مصیبت، توسل و شرح حدیث.',
          'ur': 'حضرت فاطمہ زہرا (س) کے اسماء و القاب، ایک ایک کر کے، مرثیہ، توسل اور حدیث کی روشنی میں۔'},
    parts=[{'en': 23594, 'fa': 22827, 'ar': 373, 'ur': 403}, {'en': 23619, 'fa': 22849, 'ar': 394, 'ur': 425}, {'en': 23675, 'fa': 22889, 'ar': 429, 'ur': 465},
           {'en': 23745, 'fa': 22954, 'ar': 488, 'ur': 529}, {'en': 23823, 'fa': 23026, 'ar': 559, 'ur': 603}, {'en': 23904, 'fa': 23103, 'ar': 635, 'ur': 680},
           {'en': 23967, 'fa': 23153, 'ar': 685, 'ur': 731}, {'en': 24029, 'fa': 23214, 'ar': 744, 'ur': 792}]),
 'fatimi-supplications': dict(
    pic=None, head='first',
    name={'en': 'Fatimi Supplications', 'ar': 'الأدعية الفاطمية', 'fa': 'ادعیه فاطمی', 'ur': 'ادعیہ فاطمی'},
    desc={'en': 'The supplications of Lady Fatimah al-Zahra (p) for each day of the week, in Arabic with their translation.',
          'ar': 'أدعية السيدة فاطمة الزهراء (ع) لأيام الأسبوع.',
          'fa': 'دعاهای حضرت فاطمه زهرا (س) برای روزهای هفته، به عربی همراه با ترجمه.',
          'ur': 'حضرت فاطمہ زہرا (س) کی ہفتے کے دنوں کی دعائیں، عربی متن اور ترجمے کے ساتھ۔'},
    parts=[{'en': 23599, 'fa': 22832, 'ar': 377, 'ur': 408}, {'en': 23651, 'fa': 22870, 'ar': 412, 'ur': 443}, {'en': 23716, 'fa': 22925, 'ar': 462, 'ur': 501},
           {'en': 23874, 'fa': 23080, 'ar': 612, 'ur': 654}, {'en': 23960, 'fa': 23149, 'ar': 683, 'ur': 727}, {'en': 24030, 'fa': 23215, 'ar': 745, 'ur': 793},
           {'en': 24041, 'fa': 23228, 'ar': 755, 'ur': 804}]),
 'peace-be-upon-baqiyyatullah': dict(
    pic='images/peace-be-upon-baqiyyatullah.jpg', head='first+sub',
    name={'en': 'Peace Be upon Baqiyyatullah', 'ar': 'السلام على بقية الله', 'fa': 'السلام علی بقیة الله', 'ur': 'السلام علی بقیۃ اللہ'},
    desc={'en': 'A weekly series on the greeting «Peace be upon you, O Baqiyyatullah» and what it teaches about Imam al-Mahdi (ajtf).',
          'ar': 'سلسلة أسبوعية حول السلام «السلام عليك يا بقيّة الله» وما يعلّمنا عن الإمام المهدي (عج).',
          'fa': 'مجموعه‌ای هفتگی درباره‌ی سلامِ «السلام علیک یا بقیة الله» و آنچه درباره‌ی امام مهدی (عج) به ما می‌آموزد.',
          'ur': 'سلام «السلام علیک یا بقیۃ اللہ» پر ہفتہ وار سلسلہ، اور یہ کہ یہ امام مہدی (عج) کے بارے میں ہمیں کیا سکھاتا ہے۔'},
    parts=[{'en': 23679, 'fa': 22892, 'ur': 467}, {'en': 23730, 'fa': 22938, 'ar': 475, 'ur': 515}, {'en': 23804, 'fa': 23010, 'ar': 543, 'ur': 587},
           {'en': 23886, 'fa': 23089, 'ar': 621, 'ur': 665}, {'en': 23887, 'fa': 23090, 'ar': 622, 'ur': 666}, {'en': 23950, 'fa': 23140, 'ar': 672, 'ur': 717},
           {'en': 24010, 'fa': 23199, 'ar': 729, 'ur': 777}, {'en': 24069, 'fa': 23256, 'ar': 785, 'ur': 834}, {'en': 24070, 'fa': 23257, 'ar': 786, 'ur': 835}, {'en': 24190, 'fa': 23370, 'ar': 900, 'ur': 952}]),
 'baqiyyatullah-is-best-for-you': dict(
    pic='images/tg-series/baqiyyatullah-is-best-for-you-4.jpg', head='none',
    name={'en': 'Baqiyyatullah Is Best for You: The Names and Titles of Imam al-Mahdi (ajtf)', 'ar': 'بقيّة الله خير لكم: أسماء بقيّة الله (عج) وألقابه',
          'fa': 'بقیة الله خیر لکم: اسامی و القاب حضرت بقیة الله (عج)', 'ur': 'بقیۃ اللہ تمہارے لیے بہتر ہے: حضرت بقیۃ اللہ (عج) کے اسماء و القاب'},
    desc={'en': 'Verses of the Qur’an read, through the narrations, as names and titles of Imam al-Mahdi (ajtf), one verse at a time.',
          'ar': 'آيات من القرآن الكريم تُقرأ، في ضوء الروايات، أسماءً وألقابًا للإمام المهدي (عج)، آيةً آية.',
          'fa': 'آیاتی از قرآن کریم که در پرتو روایات، از اسامی و القاب امام مهدی (عج) سخن می‌گویند؛ آیه به آیه.',
          'ur': 'قرآنِ کریم کی آیات جو روایات کی روشنی میں امام مہدی (عج) کے اسماء و القاب بیان کرتی ہیں، ایک ایک آیت۔'},
    parts=[{'en': 23989, 'fa': 23179, 'ar': 710, 'ur': 755}, {'en': 24047, 'fa': 23234, 'ar': 763, 'ur': 810}, {'en': 23969, 'fa': 23155, 'ar': 687, 'ur': 734},
           {'en': 24092, 'fa': 23277, 'ar': 805, 'ur': 854}, {'en': 24093, 'fa': 23280, 'ar': 809, 'ur': 858}, {'en': 23769, 'fa': 22975, 'ar': 509, 'ur': 549},
           {'en': 24137, 'fa': 23324, 'ar': 854, 'ur': 902}, {'en': 24228, 'fa': 23409, 'ar': 937, 'ur': 988},
           {'en': 24240, 'fa': 23420, 'ar': 948, 'ur': 1000}]),       # in the order of the channel's own numbering: Blessed Names 63-71
    'lady-khadijah-in-the-fatimiyya-days': dict(
    pic=None, head='last',
    name={'en': 'Lady Khadijah (p) in the Days of Fatimiyya', 'ar': 'السيدة خديجة (ع) في الأيام الفاطمية', 'fa': 'حضرت خدیجه (س) در ایام فاطمیه', 'ur': 'ایامِ فاطمیہ میں حضرت خدیجہ (س)'},
    desc={'en': 'Lady Khadijah al-Kubra (p) and her daughter Lady Fatimah al-Zahra (p): narrations read in the days of Fatimiyya.',
          'ar': 'السيدة خديجة الكبرى (ع) وابنتها السيدة فاطمة الزهراء (ع): روايات تُقرأ في الأيام الفاطمية.',
          'fa': 'حضرت خدیجه کبری (س) و دخترشان حضرت فاطمه زهرا (س): روایاتی برای ایام فاطمیه.',
          'ur': 'حضرت خدیجہ کبریٰ (س) اور ان کی بیٹی حضرت فاطمہ زہرا (س): ایامِ فاطمیہ میں پڑھی جانے والی روایات۔'},
    parts=[{'en': (24001, 24002), 'fa': (23190, 23191), 'ar': 721, 'ur': (768, 769)}, {'en': 24063, 'fa': 23250, 'ar': 779, 'ur': 828},
           {'en': 24102, 'fa': 23289, 'ar': 819, 'ur': 867}]),     # 30 Nov ("the luminous manifestation…") says "to be continued": next time
    'sermon-of-mufakharah': dict(
    pic='images/tg-series/sermon-of-mufakharah-1.jpg', head='bar',
    name={'en': 'The Sermon of Mufakharah', 'ar': 'خطبة المفاخرة', 'fa': 'خطبه مفاخره', 'ur': 'خطبۂ مفاخرہ'},
    desc={'en': 'The Mufakharah between Imam Ali (p) and Lady Fatimah al-Zahra (p), each naming their virtues with «أَنَا», phrase by phrase.',
          'ar': 'المفاخرة بين الإمام علي (ع) والسيدة فاطمة الزهراء (ع)، يذكر كلٌّ منهما فضائله بضمير «أَنَا»، فقرةً فقرة.',
          'fa': 'مفاخره‌ی امیرالمؤمنین (ع) و حضرت فاطمه زهرا (س) که هر یک فضائل خود را با «أَنَا» بیان می‌کنند؛ فراز به فراز.',
          'ur': 'امیرالمؤمنین (ع) اور حضرت فاطمہ زہرا (س) کا مفاخرہ، جس میں دونوں «أَنَا» کہہ کر اپنے فضائل بیان کرتے ہیں؛ فقرہ بہ فقرہ۔'},
    parts=[{'en': 24164, 'fa': 23348, 'ar': 879, 'ur': 936}, {'en': 24202, 'fa': 23393, 'ar': 927, 'ur': 984}]),
    'martyrdom-of-imam-al-hadi': dict(
    pic='images/martyrdom-of-imam-al-hadi.jpg', head='first',
    name={'en': 'The Martyrdom of Imam al-Hadi (p)', 'ar': 'شهادة الإمام الهادي (ع)', 'fa': 'شهادت حضرت امام هادی (ع)', 'ur': 'شہادت حضرت امام ہادی (ع)'},
    desc={'en': 'The life of Imam Ali al-Hadi (p), his words on the scholars in the time of occultation, his noble mother, and his special salawat.',
          'ar': 'حياة الإمام عليّ الهادي (ع)، وكلامه في علماء زمن الغيبة، وأمّه الجليلة، والصلاة الخاصّة عليه.',
          'fa': 'نگاهی به زندگانی حضرت امام هادی (ع)، سخن ایشان درباره‌ی عالمان دوران غیبت، مادر بزرگوارشان و صلوات خاصه‌ی ایشان.',
          'ur': 'حضرت امام ہادی (ع) کی حیاتِ طیبہ، زمانۂ غیبت کے علما کے بارے میں ان کا کلام، ان کی والدۂ ماجدہ اور ان کی صلواتِ خاصہ۔'},
    parts=[{'en': (24237, 24236), 'fa': 23417, 'ar': 945, 'ur': (997, 996)}, {'en': 24239, 'fa': 23419, 'ar': 947, 'ur': 999},
           {'en': 24247, 'fa': 23426, 'ar': 954, 'ur': 1006}, {'en': 24249, 'fa': 23428, 'ar': 956, 'ur': 1008}]),     # 13-14 Dec; the condolence post itself is left out
}
SCAN = {l: {p['n']: p for p in json.load(open(HERE + f'work/tg/scan-{l}.json', encoding='utf-8'))} for l in LANGS4}
DIV = re.compile(r'^[\s✦━┈🥀🍂▫️▪️◾️➖─\-–—_•·❁﷽🌙🕋⭐️⚜️اﷺ]*$')
JUNK = re.compile(r'^([❤👍🔥😢🙏💔🥰😭]+\d*|Watch the video:?|TikTok|📎.*)$')
LEAD = re.compile(r'^[\s🌸📖🖋💡📜✨🍏🌿🔹❤️👑🕊📚💫🌹🔸▪️▫️◾️⚜️🖤🍂💔💧🔜🔅💎🕯🏵🔥🏴⭐️❇️🌙📗📙📔📓🤲●•🟢✅💠]+')
REF = re.compile(r'^\s*[📚📖📔📓]')
SRCHEAD = re.compile(r'^(SOURCES|Sources|References|المصادر|مصادر|منابع|مآخذ|حوالہ جات|حوالے)\s*:?$')
ARL = re.compile(r'[ء-ي]'); DIA = re.compile(r'[ً-ْ]'); LAT = re.compile(r'[A-Za-z]')
ESC = lambda t: html.escape(t, quote=False)


def vowelled(t):
    a = len(ARL.findall(t))
    return a >= 8 and not LAT.search(t) and len(DIA.findall(t)) / a > 0.3


def parse(text, how):
    """-> (heading, blocks); blocks: ('ar', t) | ('tr', t) | ('ref', t) | ('p', [lines])"""
    lines = [l.strip() for l in text.split('\n')]
    lines = [l for l in lines if not l.startswith('#') and '@misbah' not in l and not JUNK.match(l)]
    i = 0
    while i < len(lines) and (not lines[i] or DIV.match(lines[i])): i += 1
    head, start = [], i
    if how != 'none':
        while i < len(lines) and lines[i] and not DIV.match(lines[i]): head.append(lines[i]); i += 1
    if how == 'bar' and not any('|' in h for h in head) and len(head) < 2: head, i = [], start   # Part 1: "Series | Part 1 | heading"; from Part 2 a title block; else no header
    clean = lambda s: LEAD.sub('', s).replace('🕯', '').replace('🏵', '').replace('▫️', '').replace('🏴', '').replace('🔖', '').replace('⭐️', '').strip(' 💎')
    heading = ''
    if head:
        if how == 'last': heading = clean(head[-1])
        elif how.startswith('first'): heading = clean(head[0])
        elif how == 'bar': heading = clean(next((h for h in head if '|' in h), head[-1]).split('|')[-1])
        elif how.startswith('mark:'): heading = clean(next((h for h in head if how[5:] in h), head[0]))
        tail = next((h for h in head if h.startswith('🔖')), '')          # "🔖 Part N" under the title: a title spread over several posts
        if tail: heading = f'{heading} — {clean(tail)}'
    blocks, buf, refs = [], [], False
    def flush():
        nonlocal buf
        if buf: blocks.append(('p', buf)); buf = []
    for l in lines[i:]:
        if not l or DIV.match(l): flush(); continue
        t = clean(l).replace('❞', '').replace('❝', '').strip()
        if not t: continue
        if how == 'none' and not heading and l[:2] in ('⭐️', '❇️') and re.search(r'[\d۰-۹٠-٩]+\)', l): heading = t; continue   # "⭐️ 65) Blessed Name: …"
        if SRCHEAD.match(t): flush(); refs = True; continue
        if refs or REF.match(l): flush(); blocks.append(('ref', t)); continue
        if vowelled(t): flush(); blocks.append(('ar', t)); continue
        if l.startswith('❝') and blocks and blocks[-1][0] == 'ar': flush(); blocks.append(('tr', t)); continue
        buf.append(t)
    flush()
    if how == 'first+sub' and blocks and blocks[0][0] == 'p' and lines[i:] and any(x.startswith('🔅') for x in lines[i:i + 3]):
        sub = blocks[0][1][0]                                    # the 🔅 line under "Chapter 1 — Part N" names the part
        heading = f'{heading} — {sub}'
        blocks[0] = ('p', blocks[0][1][1:]) if len(blocks[0][1]) > 1 else None
        blocks = [b for b in blocks if b]
    return heading, blocks


def body(a):
    out = []
    for k, t in a['blocks']:
        if k == 'ar': out.append(f'<div class="quran-verse"><span class="quran-ar" lang="ar" dir="rtl">{ESC(t)}</span></div>')
        elif k == 'tr': out.append(f'<p class="art-quote-tr">{ESC(t)}</p>')
        elif k == 'ref': out.append(f'<p class="tg-ref">{ESC(t)}</p>')
        else:
            prose = sum(map(len, t)) / len(t) > 45 and not any(x.startswith('➖') for x in t)                # hard-wrapped prose joins up; verse and short lines keep their breaks
            out.append('<p>' + (' ' if prose else '<br>').join(ESC(x) for x in t) + '</p>')
    return ['<div class="bio-ch">'] + out + ['</div>']


BA.body_html = body


def own_pic(slug, n): return ROOT + f'images/tg-series/{slug}-{n}.jpg'


def covers(slug, pic, part=None):
    """The series picture (or the site's default card) — or one part's own picture — on a blurred fill: banner, og and thumb per language."""
    im = Image.open(own_pic(slug, part) if part else ROOT + (pic or 'images/og-default.jpg')).convert('RGB')
    for l in LANGS4:
        s = f'{slug}-{part}-{l}' if part else f'{slug}-cover-{l}'
        for stem, (W, H) in ((f'{s}.jpg', (1200, 630)), (f'og-{s}.jpg', (1200, 630)), (f'thumb-{s}.jpg', (480, 270))):
            bg = im.resize((W, round(W * im.height / im.width)), Image.LANCZOS)
            y = max(0, (bg.height - H) // 2)
            bg = ImageEnhance.Brightness(bg.crop((0, y, W, y + H)).filter(ImageFilter.GaussianBlur(H / 22))).enhance(0.45)
            fg = im.resize((round(H * im.width / im.height), H), Image.LANCZOS)
            bg.paste(fg, ((W - fg.width) // 2, 0)); bg.save(D + stem, 'JPEG', quality=82, progressive=True, optimize=True)


def fix_cover(path, slug, lang):
    s = open(path, encoding='utf-8').read()
    cov = f'{slug}-cover-{lang}'
    for pre in ('og-', 'thumb-', ''):
        s = re.sub(r'/images/articles/' + pre + re.escape(slug) + r'-(\d+)-' + lang + r'\.jpg',
                   lambda m: m.group(0) if os.path.exists(own_pic(slug, m.group(1))) else f'/images/articles/{pre}{cov}.jpg', s)
    open(path, 'w', encoding='utf-8').write(s)


def build(slug, cfg, dry=False):
    import taxonomy as TX
    CAT = json.load(open(HERE + 'catalog.json'))
    TP = {l: template(l) for l in LANGS4}
    arts = {}
    for n, ids in enumerate(cfg['parts'], 1):
        for l, pid in ids.items():
            pids = pid if isinstance(pid, tuple) else (pid,)        # a post the channel split over two messages
            p = SCAN[l][pids[0]]
            texts = [SCAN[l][x]['text'] for x in pids]
            if slug == 'martyrdom-of-imam-al-hadi':               # "Part 1 of 2" / "Part 2 of 2" of one post: one page, the title block once
                texts = [re.sub(r'(?m)^▫️ (Part|حصہ) \S+ (of|از) \S+$', '', t) for t in texts]
                texts[1:] = [re.sub(r'(?m)^🏴.*🏴$', '', t) for t in texts[1:]]
            heading, blocks = parse('\n\n'.join(texts), cfg['head'])
            if not heading:                                       # no title line: the first citation names the verse
                heading = next((t for k, t in blocks if k == 'ref'), '') or f"{cfg['name'][l]} — {S[l]['part'].format(n=num(n, l))}"
            first = ' '.join(' '.join(t) for k, t in blocks if k == 'p')
            date = p['date'][:10]
            if len(first) < 60:                                   # a supplication in Arabic: no prose of its own, so the heading and its first line
                first = f"{heading}: " + ' '.join(t if isinstance(t, str) else ' '.join(t) for k, t in blocks if k in ('ar', 'p'))
            desc = BA.clip(re.sub(r'\s+', ' ', first), 150)          # 150: quotation marks are escaped in the tag and count again there
            arts[(l, n)] = dict(lang=l, title=heading, desc=desc, published=date, modified=date,
                                heads=[{'t': 'p', 'x': S[l]['part'].format(n=num(n, l))}], hero_video=None,
                                body=[{'t': 'p', 'x': t if isinstance(t, str) else ' '.join(t)} for k, t in blocks],
                                tags=[], og='x', img=dict(w=1200, h=630, orig=(1200, 630)), blocks=blocks)
    for l in LANGS4:                                              # the same heading twice (one title over several posts): number them
        seen = [arts[(l, n)]['title'] for n in range(1, len(cfg['parts']) + 1) if (l, n) in arts]
        for n in range(1, len(cfg['parts']) + 1):
            if (l, n) in arts and seen.count(arts[(l, n)]['title']) > 1:
                arts[(l, n)]['title'] += f" — {S[l]['part'].format(n=num(n, l))}"
    if dry:
        for (l, n), a in sorted(arts.items(), key=lambda kv: (kv[0][1], kv[0][0])): print(n, l, a['title'][:90])
        return
    covers(slug, cfg['pic'])
    for n in range(1, len(cfg['parts']) + 1):
        if os.path.exists(own_pic(slug, n)): covers(slug, None, n)
    nums = sorted({n for (_, n) in arts})
    month = TX.ITEMS[slug][0]
    for (l, n), a in arts.items():
        have = [k for k in nums if (l, k) in arts]
        href = lambda k=None, lg=l: f"{PFX[lg]}/articles/{slug}/" + (f'{k}/' if k else '')
        sr = dict(name=cfg['name'][l], href=href(), n=n)
        i = have.index(n)
        if i > 0: sr['prev'] = (href(have[i - 1]), arts[(l, have[i - 1])]['title'])
        if i + 1 < len(have): sr['next'] = (href(have[i + 1]), arts[(l, have[i + 1])]['title'])
        avail = [ll for ll in LANGS4 if (ll, n) in arts]
        path = BA.page(f'{slug}/{n}', l, a, avail, TP, series=sr)
        fix_cover(ROOT + path, slug, l)
        CAT[f'{slug}/{n}'] = dict(slug=f'{slug}/{n}', series=slug, month=month, langs=avail, titles={ll: arts[(ll, n)]['title'] for ll in avail},
                                  tags=[], tags_l={ll: [] for ll in avail}, published=max(arts[(ll, n)]['published'] for ll in avail), img=True,
                                  descs={ll: arts[(ll, n)]['desc'] for ll in avail})
    M.SER, M.NAME, M.series_desc, M.TP = slug, cfg['name'], (lambda lang: cfg['desc'][lang]), TP
    for l in LANGS4:
        tmp = []                                                  # series_page() looks for per-part images: lend it the cover, then drop the copies
        for n in nums:
            for pre in ('thumb-', '', 'og-'):
                dst = D + f'{pre}{slug}-{n}-{l}.jpg'
                if not os.path.exists(dst): shutil.copy(D + f'{pre}{slug}-cover-{l}.jpg', dst); tmp.append(dst)
        M.series_page(l, {(l, n): arts[(l, n)] for n in nums if (l, n) in arts}, LANGS4)
        fix_cover(ROOT + f"{PFX[l].lstrip('/')}{'/' if PFX[l] else ''}articles/{slug}/index.html", slug, l)
        for f in tmp: os.remove(f)
    CAT[slug] = dict(slug=slug, kind='series', month=month, langs=LANGS4, titles=cfg['name'], tags=[], tags_l={},
                     published=max(a['published'] for a in arts.values()), img=True, descs=cfg['desc'])
    json.dump(CAT, open(HERE + 'catalog.json', 'w'), ensure_ascii=False, indent=1)
    print(slug, len(arts), 'pages')


if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if not a.startswith('--')]
    for slug, cfg in SER.items():
        if not only or slug in only: build(slug, cfg, '--dry' in sys.argv)
