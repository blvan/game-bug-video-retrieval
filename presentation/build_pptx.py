"""Build the editable PowerPoint deck. Run with python-pptx installed."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.chart.data import CategoryChartData

ROOT = Path(__file__).resolve().parent
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
INK, MUTED, TEAL, GOLD, PAPER, SOFT = ('21333B', '56686C', '006C67', 'B07724', 'FAFAF7', 'E8F0EC')

def color(value): return RGBColor.from_string(value)

def box(slide, x, y, w, h, fill):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb = color(fill)
    shape.line.fill.background()
    return shape

def text(slide, value, x, y, w, h, size=23, bold=False, fill=INK):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = shape.text_frame; tf.clear(); tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(.02)
    tf.margin_top = tf.margin_bottom = Inches(.02)
    for i, line in enumerate(value.split('\n')):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line; p.font.name = 'Calibri'; p.font.size = Pt(size)
        p.font.bold = bold; p.font.color.rgb = color(fill)
        p.space_after = Pt(9)
    return shape

def slide(section, title):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb = color(PAPER)
    text(s, section.upper(), .65, .25, 12, .35, 13, True, TEAL)
    text(s, title, .65, .75, 12.05, .85, 29, True)
    box(s, .65, 1.65, 1.0, .025, TEAL)
    text(s, 'I. Demchenko  /  ESS · variant B', .65, 7.07, 10, .25, 11, fill=MUTED)
    text(s, f'{len(prs.slides)} / 12', 11.9, 7.07, .8, .25, 11, fill=MUTED)
    return s

def bullets(s, items, x=.7, y=2, w=11.8, size=23, step=.9):
    for i, item in enumerate(items):
        text(s, '•', x, y+i*step, .25, .6, size, True, TEAL)
        text(s, item, x+.35, y+i*step, w-.35, step-.05, size)

def takeaway(s, value):
    box(s, .65, 6.35, 12.0, .014, TEAL)
    text(s, value, .7, 6.48, 11.8, .46, 19, True, TEAL)

def stat(s, value, label, x, y, w=3.5):
    text(s, value, x, y, w, .8, 46, True, TEAL)
    text(s, label, x, y+.9, w, .65, 20, fill=MUTED)

def table(s, headers, rows, x, y, w, h, widths=None, size=19):
    t = s.shapes.add_table(len(rows)+1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h)).table
    if widths:
        for col, width in zip(t.columns, widths): col.width = Inches(width)
    for r, values in enumerate([headers]+rows):
        for c, value in enumerate(values):
            cell=t.cell(r,c); cell.text=str(value)
            cell.fill.solid(); cell.fill.fore_color.rgb=color(TEAL if r==0 else (SOFT if r%2 else PAPER))
            cell.margin_left=Inches(.13); cell.margin_right=Inches(.08)
            cell.margin_top=Inches(.06); cell.margin_bottom=Inches(.03)
            for p in cell.text_frame.paragraphs:
                p.font.name='Calibri';p.font.size=Pt(size);p.font.bold=(r==0)
                p.font.color.rgb=color('FFFFFF' if r==0 else INK)
    return t

s=prs.slides.add_slide(prs.slide_layouts[6])
s.background.fill.solid();s.background.fill.fore_color.rgb=color(PAPER)
text(s,'VÝSKUM SOFTVÉROVÝCH REPOZITÁROV',.7,.45,12,.5,16,True,TEAL)
text(s,'From Bug Reports\nto Gameplay Videos',.7,1.35,12,1.8,43,True)
text(s,'Evaluating CLIP-Based Retrieval\nin Open-Source Game Repositories',.7,3.35,11,1.2,25)
box(s,.7,5.05,2,.035,TEAL)
text(s,'Ivan Demchenko',.7,5.4,11,.5,24)
text(s,'Technická univerzita v Košiciach · FEI\nESS — variant B',.7,5.98,11,.9,18,fill=MUTED)
text(s,'37 hlásení  /  41 videí  /  13 repozitárov',.7,7,11,.3,14,fill=MUTED)

s=slide('Úvod a motivácia','Dokáže opis chyby nájsť správne video?')
box(s,.7,2.1,7.3,1.8,SOFT)
text(s,'Príklad: Wesnoth #6960',.95,2.3,6.8,.5,24,True,TEAL)
text(s,'Pri útoku zmizne obrázok jednotky.\nK hláseniu je pripojené video.',.95,2.95,6.7,.9,23)
text(s,'Máme text hlásenia a zbierku nahrávok.\nCieľ: relevantné video čo najvyššie v poradí.',.8,4.35,7.3,1.25,23)
stat(s,'41','videí v spoločnom súbore',8.65,2.4,3.9)
text(s,'Krátka animácia sa môže stratiť medzi vzorkovanými snímkami.',8.65,4.25,3.9,1.45,21)
takeaway(s,'Vyhľadávanie podľa opisu konkrétnej chyby.')
s.notes_slide.notes_text_frame.text='Príklad: https://github.com/wesnoth/wesnoth/issues/6960\nCLIP: Radford et al., ICML 2021.'

s=slide('Výskumné otázky','Tri otázky, jeden experiment')
for i,(label,question) in enumerate([
 ('RQ1 · Presnosť','Ako presne dokáže CLIP nájsť správne herné video podľa textu reálneho bug reportu?'),
 ('RQ2 · Text','Ako ovplyvňuje textová reprezentácia reportu úspešnosť vyhľadávania?'),
 ('RQ3 · Kategórie','Ako sa úspešnosť líši medzi kategóriami vizuálnych chýb?')]):
    y=2.05+i*1.45;box(s,.7,y,11.9,1.25,SOFT)
    text(s,label,.95,y+.18,2.7,.7,22,True,TEAL)
    text(s,question,3.8,y+.16,8.5,.95,23)

s=slide('Metóda','Od GitHub issue k overenej dvojici')
text(s,'Repozitáre  →  Issue a komentáre  →  Videá  →  Kontrola',.75,2.05,12,.7,24,True,TEAL)
for x,value,label in [(1,'37','hlásení'),(5,'41','rôznych videí'),(9,'13','repozitárov')]:stat(s,value,label,x,3)
text(s,'Z 52 dvojíc bolo 47 potvrdených človekom. Audit kontextu vyradil štyri ukážky očakávaného alebo opraveného správania; jedna nahrávka bola nedostupná.',.8,5.05,11.8,1.1,22)
takeaway(s,'42 asociácií: jedno video môže patriť k viacerým hláseniam.')

s=slide('Metóda','CLIP porovná text so snímkami videa')
text(s,'Tri varianty textu',.8,2,5.5,.6,25,True,TEAL)
bullets(s,['Titulok','Titulok + očistený opis','Titulok + štruktúrovaný opis'],.8,2.8,5.4,22,.7)
text(s,'75 obsahových + 2 špeciálne tokeny.\nSkrátené: 25/37 očistených a 19/37 štruktúrovaných textov.',.8,5.05,5.4,1.35,20)
text(s,'Spracovanie videa',7,2,5.5,.6,25,True,TEAL)
bullets(s,['CLIP ViT-B/32 · váhy OpenAI','Bez dotrénovania','1 snímka/s vrátane času 0','Spolu 4 880 snímok'],7,2.8,5.5,21,.65)
text(s,'Skóre = maximum kosínovej podobnosti textu so snímkami.',7,5.65,5.5,.95,21)

s=slide('Metóda','Jedno hlásenie = jeden vyhodnotený dopyt')
for x,title,body in [(.8,'Recall@k','Podiel relevantných videí\nv prvých k výsledkoch.'),(7,'MRR','Priemer prevráteného poradia\nprvého relevantného videa.')]:
    box(s,x,2.2,5.5,1.75,SOFT);text(s,title,x+.2,2.4,5.1,.5,26,True,TEAL);text(s,body,x+.2,3.1,5.1,.8,23)
bullets(s,['Spoločný súbor: 41 videí; samostatne videá z rovnakého repozitára.','Viac videí jedného issue tvorí množinu relevantných výsledkov.'],.8,4.55,11.8,22,.8)
takeaway(s,'Priemer za 37 hlásení; každé má rovnakú váhu.')

s=slide('Výsledky','RQ1 a RQ2 · Očistený opis pomáha')
text(s,'Recall@5 · spoločný súbor 41 videí · základný variant',.8,1.9,12,.5,18,fill=MUTED)
data=CategoryChartData();data.categories=['Titulok','Očistený opis','Štruktúrovaný opis'];data.add_series('Recall@5',[.527,.622,.608])
chart=s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED,Inches(.8),Inches(2.45),Inches(11.6),Inches(2.35),data).chart
chart.has_legend=False;chart.chart_style=10
chart.value_axis.minimum_scale=0;chart.value_axis.maximum_scale=1
chart.value_axis.tick_labels.number_format='0%';chart.value_axis.tick_labels.font.size=Pt(12)
chart.category_axis.reverse_order=True;chart.category_axis.tick_labels.font.size=Pt(18)
plot=chart.plots[0];plot.has_data_labels=True;plot.data_labels.position=XL_LABEL_POSITION.OUTSIDE_END
plot.data_labels.number_format='0.0%';plot.data_labels.font.size=Pt(18)
for point,fill in zip(chart.series[0].points,[MUTED,TEAL,GOLD]):point.format.fill.solid();point.format.fill.fore_color.rgb=color(fill)
text(s,'Náhodné poradie: očakávaný Recall@5 = 12,2 % (5/41).',.8,4.85,12,.4,17,fill=MUTED)
table(s,['','Titulok','Očistený opis','Štruktúrovaný opis'],[['Recall@1','21,6 %','25,7 %','20,3 %'],['MRR','0,375','0,436','0,390']],.8,5.35,11.7,.9,size=16)
takeaway(s,'Očistený opis: +9,5 percentuálneho bodu Recall@5 oproti titulku.')

s=slide('Výsledky','Veľkosť súboru a dĺžka textu menia výsledok')
text(s,'Videá z rovnakej hry',.8,2,5.5,.7,24,True,TEAL)
table(s,['Text','R@1','R@5','MRR'],[['Titulok','44,6 %','89,2 %','0,665'],['Očistený','48,6 %','94,6 %','0,688'],['Štruktúrovaný','41,9 %','94,6 %','0,665']],.8,2.8,5.7,2.3,widths=[2.1,1.15,1.2,1.25],size=16)
text(s,'11 z 13 repozitárov má najviac päť videí. Recall@5 je vtedy automaticky 100 %.',.8,5.35,5.6,.9,20)
text(s,'Úplný text po blokoch',7.05,2,5.5,.7,24,True,TEAL)
stat(s,'68,9 %','Recall@5 · očistený opis',7.05,2.95,5.4)
text(s,'Štruktúrovaný opis: 59,5 %.\nSpoločný súbor 41 videí.\nDodatočné prieskumné porovnanie.',7.05,4.8,5.4,1.4,21)

s=slide('Výsledky','RQ3 · Kategórie sú zatiaľ malé')
text(s,'Štruktúrovaný opis · spoločný súbor 41 videí',.8,1.95,12,.5,18,fill=MUTED)
table(s,['Kategória','Hlásenia','R@1','R@5','MRR'],[['Iné vizuálne prejavy','20','20,0 %','47,5 %','0,372'],['Vykresľovanie','10','30,0 %','70,0 %','0,450'],['Priestor a kolízie','4','12,5 %','75,0 %','0,371'],['Animácie','2','0,0 %','100,0 %','0,333'],['Kamera','1','0,0 %','100,0 %','0,333']],.8,2.7,11.7,3.25,widths=[4.3,1.7,1.9,1.9,1.9],size=20)
takeaway(s,'Malé skupiny nepostačujú na závery o náročnosti kategórií.')

s=slide('Výsledky','Jedna nahrávka tvorí 72 % snímok')
stat(s,'3 492','zo 4 880 snímok: NetHack',.8,2.35,5.2)
text(s,'Približne 58 minút videa.\nMaximum dáva dlhšej nahrávke viac príležitostí na vysokú podobnosť.',.8,4.25,5.3,1.5,23)
text(s,'Po odstránení hlásenia aj videa',7,2,5.6,.8,22,True,TEAL)
text(s,'36 hlásení · 40 videí',7,2.85,5.4,.5,19,fill=MUTED)
table(s,['Text','Recall@5'],[['Titulok','51,4 %'],['Očistený opis','63,9 %'],['Štruktúrovaný opis','62,5 %']],7,3.6,5.4,2.1,widths=[3.7,1.7],size=19)
takeaway(s,'Menia sa dopyty aj videá: ide o citlivosť na výber dát.')

s=slide('Ohrozenia validity','Čo obmedzuje interpretáciu výsledkov')
text(s,'Dáta a posudzovanie',.8,2,5.5,.6,24,True,TEAL)
bullets(s,['Malá účelová vzorka; nerovnomerné hry a kategórie.','Dvojice potvrdil jeden človek. Kategórie nemajú nezávislé ľudské overenie.','Zdieľané videá a súvisiace hlásenia obmedzujú nezávislosť.'],.8,2.85,5.5,21,1.15)
text(s,'Model a vyhodnotenie',7,2,5.5,.6,24,True,TEAL)
bullets(s,['Iné video môže tiež ukazovať relevantnú chybu.','Maximum zvýhodňuje dĺžku; 1 snímka/s môže minúť prejav chyby.','Skracovanie textu; bloky skúmané dodatočne.'],7,2.85,5.5,21,1.15)

s=slide('Záver','Opis pomáha, širšie overenie ešte treba')
stat(s,'62,2 %','Recall@5 · očistený opis, základ',.8,2.05,5.5)
stat(s,'68,9 %','Recall@5 · očistený opis po blokoch',7,2.05,5.5)
bullets(s,['Reprodukovateľný postup od zberu reportov po metriky.','Rovnaký súbor: 37 hlásení a 41 videí.','Ďalší krok: viac nezávisle posúdených reportov.'],.8,4.1,11.8,23,.7)
link=text(s,'github.com/blvan/game-bug-video-retrieval',.8,6.55,11.8,.45,19,fill=TEAL)
link.text_frame.paragraphs[0].runs[0].hyperlink.address='https://github.com/blvan/game-bug-video-retrieval'

prs.core_properties.title='From Bug Reports to Gameplay Videos'
prs.core_properties.author='Ivan Demchenko'
prs.core_properties.subject='ESS — variant B'
output=ROOT/'game-bug-video-retrieval-legacy.pptx'
prs.save(output)
# Round-trip check: all content is native editable shapes; one native chart.
check=Presentation(output)
assert len(check.slides)==12
assert sum(shape.has_chart for slide in check.slides for shape in slide.shapes)==1
for n,slide in enumerate(check.slides,1):
    for shape in slide.shapes:
        assert shape.left >= 0 and shape.top >= 0, (n,shape.name)
        assert shape.left+shape.width <= check.slide_width, (n,shape.name)
        assert shape.top+shape.height <= check.slide_height, (n,shape.name)
print(f'Saved {output}: 12 slides, editable text/tables/chart; shape bounds checked.')
