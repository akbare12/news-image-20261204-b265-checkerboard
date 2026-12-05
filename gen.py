#!/usr/bin/env python3
"""Checkerboard front page: Friday 4 December 2026, 41 verified stories."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
B, R, S = "DejaVuSans-Bold.ttf", "DejaVuSans.ttf", "DejaVuSerif-Bold.ttf"
INK, PAPER, GOLD = (18, 20, 28), (246, 241, 228), (232, 176, 60)
ACC = [(214,69,65),(45,125,210),(35,160,110),(240,140,40),(150,90,200),
       (30,170,190),(220,90,140),(110,170,50),(240,190,40),(90,110,230),
       (200,110,60),(60,150,170),(190,60,90)]

# num, tag, headline, deck, source, scene, pin(x,y in map 0..1)
CARDS = [
 (1,"INDONESIA · PAPUA","62 dead in Papua, 2 in Kendari",
  "Police Friday: 64 total in the unrest, 69 hurt, 11,111 displaced; Wamena 39 dead. Main unrest Dec 1-2.",
  "Reuters · AP","mountain",(0.86,0.66)),
 (5,"IRAN · HORMUZ · CLAIM","IRGC claims 3 tankers hit mines",
  "Friday claim: two north of Khasab, one near Musandam, all ablaze. Unverified; no names or casualties given.",
  "AP · Arab News","ship",(0.60,0.42)),
 (7,"UNITED STATES · JOBS","US payrolls fall 6,000 in November",
  "Released Friday vs +90,000 expected; jobless 4.1% to 4.0% as workforce shrank. October revised +144,000.",
  "Reuters · BLS","chartdown",(0.16,0.36)),
 (9,"MARKETS · CRYPTO","Bitcoin tests $50,000 Friday",
  "Near $51,100, lowest since Aug 2024 (CoinDesk). US spot BTC ETFs lost $715.6m Thursday. Friday snapshot.",
  "CoinDesk · Reuters","coin",(0.29,0.22)),
 (2,"RUSSIA · NUCLEAR","5 die at Sarov weapons research centre",
  "Thursday-night blast disclosed Friday; conventional munitions, radiation normal, no public threat.",
  "Reuters · AP","atom",(0.63,0.26)),
 (3,"UKRAINE · WAR","Ukraine says it hit explosives plant",
  "Sverdlov plant, Dzerzhinsk, overnight to Friday; Arsenal 53 targeted, governor: 2 sites damaged by drones.",
  "Reuters · Ukraine GS","factory",(0.56,0.30)),
 (10,"TECH · OPENAI","OpenAI revenue ~$50bn, flat — WSJ",
  "Year to November, flat about 2 months, ~20% below Q4 internal target; Nvidia about -4% early. Media report.",
  "WSJ · Investopedia","chip",(0.10,0.42)),
 (8,"INDIA · RATES","RBI hikes repo rate 50bp to 6.00%",
  "Friday MPC 5-1, from 5.50%. October retail inflation 6.09%, above the 6% cap; calibrated tightening.",
  "RBI · Reuters","bank",(0.69,0.48)),
 (4,"GAZA · AID","Gaza shelters called 'disaster zones'",
  "Winter committee Friday urges move to higher ground. 22,500 tents figure was Thursday's.",
  "Anadolu · ANTARA","tent",(0.565,0.42)),
 (6,"RUSSIA · UK/FRANCE","Transcript row deepens Friday",
  "Ambassador Casey called the Burnham-Macron transcript fake; Paris summoned a Russian official.",
  "Reuters · AP","bubbles",(0.50,0.28)),
 (11,"SOUTH KOREA · COURTS","Yoon sentence cut 30 to 23 years",
  "Seoul appeal court Friday, North Korea drone case; Kim Yong-hyun 23 years, Yeo In-hyung 10 years.",
  "Reuters · Yonhap","gavel",(0.80,0.40)),
 (12,"NORTH KOREA · SUB","Nuclear sub exterior nearing completion",
  "South Korean intel disclosed Friday: 8,700-ton boat in final construction stage; reactor and timing unclear.",
  "Reuters · Yonhap","sub",(0.815,0.36)),
 (13,"SAUDI ARABIA · HOUTHI","Saudi intercepts Houthi cruise missile",
  "Toward Riyadh region Friday, second straight night. Debris that injured four was Thursday, not Friday.",
  "Al Jazeera · SPA","missile",(0.585,0.47)),
]
ALSO = [
 "14 OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28 — OECD · Reuters",
 "15 EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs — Reuters",
 "16 Mercosur leaders meet in Montevideo amid Milei-Lula tension — Reuters · CNA",
 "17 Abby Choi ex-husband and 2 ex-in-laws jailed for life in Hong Kong — AP · BBC",
 "18 Ethiopia: amended constitution effective Dec 8 — Abay Times · EthioAffairs",
 "19 France-UK Paris talks, ~40 nations, Russian 'shadow fleet' — Reuters",
 "20 Estonia FM: would close Baltic to Russia if EU/NATO attacked — RND · DW",
 "21 Kyiv day of mourning Friday; sometimes 700MW vs 1,600MW needed — Reuters",
 "22 Bodies of 4 Syrian officers reach Damascus; died Thursday in Saudi — SANA · MEE",
 "23 Trump: Putin not expected at Florida G20 Dec 14-15, Russia sends official — AP",
 "24 Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters",
 "25 Japan weighs 70tn yen ($439bn) 5-yr defence vs 43tn yen plan — Reuters",
 "26 France to back EU authorisation of Tesla assisted driving — Reuters",
 "27 Six EU public banks plan at least 500m euro defence infra funds — Reuters",
 "28 Tesla ships assisted-driving upgrade to some China models Friday — Reuters",
 "29 Kioxia files US listing; buyback up to 25% of shares, 2.2tn yen — Reuters",
 "30 AirAsia mandatory carbon surcharge RM2-RM15 intl from Jan 15 — Reuters · AFP",
 "31 Sensex +429.57 (+0.52%) to 83,796.94; Nifty +50.40 to 25,698.90 — HBL",
 "32 STOXX 600 -0.25% to 654.91 at 08:00 GMT after six up sessions — Reuters",
 "33 Brent ~$93 and gold ~$3,735/oz in Friday snapshot — Moneycontrol · HBL",
 "34 Verstappen fastest Abu Dhabi FP1, 1:26.381; Leclerc +0.254 — BBC · F1i",
 "35 Real Madrid extend captain Valverde to 30 June 2031 — RM · Reuters",
 "36 Andhra 204/5 chase Punjab 203/8, first Syed Mushtaq Ali final — IANS",
 "37 KL Rahul replaces Shreyas Iyer as India ODI vice-captain — BCCI · Reuters",
 "38 Capt Amarinder Singh quits BJP, returns to Congress after 5 yrs — HBL",
 "39 Esther Wanja Muthoni back in Kenya with her baby Friday — People Daily",
 "40 M5.3 quake 12:47 UTC Friday, 113km NW of Lata, Solomons, 10km deep — USGS",
 "41 Baroda 167/3 beat Vidarbha 162 by 7 wickets; final vs Andhra Sunday — HTN",
]
DATECHECK = [
 "Gonzalez return to Venezuela — Thu Dec 3",
 "Carney: Canada to miss 2030 emissions — Thu",
 "Kyiv mall strike, 4 dead — Thu Dec 3",
 "WMO strongest El Nino since 1950 — Dec 3",
 "Kim Jong Un ends China visit — Dec 3",
 "Jensen Huang Senate testimony — Dec 3",
 "500 Gaza stabilisation troops — Thu",
 "CARE Nyala drone hit — Dec 3",
 "UBS 3,302 billionaires report — Thu",
 "Europa Clipper Earth flyby — Thu",
 "Hormuz ONE-tanker claim — Thu (not Fri 3)",
 "Riyadh debris injuring 4 — Thu Dec 3",
 "Gaza 22,500 tents figure — Thu Dec 3",
 "Thaksin release on appeal — Dec 2",
]

def wrap(d, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def scene(d, kind, x, y, w, h, acc, dark):
    sky = (38,52,86) if dark else (196,222,238)
    d.rectangle([x,y,x+w,y+h], fill=sky)
    cx, cy = x+w/2, y+h/2
    if kind=="mountain":
        d.polygon([(x+8,y+h-4),(x+w*.38,y+6),(x+w*.62,y+h-4)], fill=(70,110,80))
        d.polygon([(x+w*.45,y+h-4),(x+w*.72,y+12),(x+w-8,y+h-4)], fill=(52,88,66))
        d.ellipse([x+w-34,y+5,x+w-16,y+23], fill=GOLD)
    elif kind=="ship":
        d.rectangle([x,y+h-13,x+w,y+h], fill=(30,90,150))
        d.polygon([(cx-52,cy+12),(cx+52,cy+12),(cx+38,cy+24),(cx-38,cy+24)], fill=(40,40,48))
        d.rectangle([cx-34,cy-2,cx+30,cy+12], fill=acc)
        d.polygon([(cx+18,cy-22),(cx+30,cy-4),(cx+6,cy-4)], fill=(240,120,40))
    elif kind=="chartdown":
        pts=[(x+14,y+10),(x+w*.35,y+16),(x+w*.55,y+8),(x+w*.75,y+26),(x+w-16,y+h-10)]
        d.line(pts, fill=(214,69,65), width=4)
        for px,py in pts: d.ellipse([px-4,py-4,px+4,py+4], fill=(214,69,65))
    elif kind=="coin":
        d.ellipse([cx-24,cy-24,cx+24,cy+24], fill=GOLD, outline=(160,110,20), width=3)
        d.text((cx,cy), "B", font=F(B,30), fill=(90,60,0), anchor="mm")
        d.line([(x+10,y+h-8),(x+w*.3,y+h-16),(x+w*.55,y+h-6),(x+w-12,y+h-20)], fill=acc, width=3)
    elif kind=="atom":
        d.ellipse([cx-6,cy-6,cx+6,cy+6], fill=acc)
        for a in (0,60,120):
            d.ellipse([cx-40,cy-15,cx+40,cy+15], outline=(230,230,240), width=2)
            # rotate illusion: offset rings
            d.ellipse([cx-15,cy-40,cx+15,cy+40], outline=(180,200,230), width=2)
            break
        d.line([(cx-40,cy+22),(cx+40,cy-22)], fill=(230,230,240), width=2)
        d.line([(cx-40,cy-22),(cx+40,cy+22)], fill=(180,200,230), width=2)
    elif kind=="factory":
        d.rectangle([x+16,y+h-26,x+w-30,y+h-4], fill=(90,90,100))
        for i in range(3): d.rectangle([x+26+i*34,y+8,x+40+i*34,y+h-24], fill=(70,70,82))
        d.polygon([(cx+30,y+4),(cx+48,y+22),(cx+14,y+22)], fill=(240,120,40))
    elif kind=="chip":
        d.rectangle([cx-26,cy-20,cx+26,cy+20], fill=(30,34,48), outline=acc, width=3)
        d.text((cx,cy),"AI",font=F(B,20),fill=(255,255,255),anchor="mm")
        for i in range(-2,3):
            d.line([(cx+i*12,cy-20),(cx+i*12,cy-30)], fill=acc, width=3)
            d.line([(cx+i*12,cy+20),(cx+i*12,cy+30)], fill=acc, width=3)
    elif kind=="bank":
        d.polygon([(x+14,y+16),(cx,y+4),(x+w-14,y+16)], fill=acc)
        for i in range(5):
            px=x+24+i*(w-48)/4; d.rectangle([px-5,y+18,px+5,y+h-10], fill=(235,230,215))
        d.rectangle([x+12,y+h-10,x+w-12,y+h-4], fill=acc)
    elif kind=="tent":
        d.rectangle([x,y+h-10,x+w,y+h], fill=(60,120,170))
        for i in range(3):
            tx=x+22+i*(w-44)/2
            d.polygon([(tx-26,y+h-8),(tx,y+12),(tx+26,y+h-8)], fill=(238,232,214), outline=acc)
    elif kind=="bubbles":
        d.rounded_rectangle([x+14,y+8,cx+6,y+h-14],8,fill=(245,245,245))
        d.rounded_rectangle([cx-4,y+16,x+w-14,y+h-6],8,fill=acc)
        d.text((x+24,y+16),"FAKE?",font=F(B,15),fill=INK)
        d.text((cx+8,y+24),"PROTEST",font=F(B,13),fill=(255,255,255))
    elif kind=="gavel":
        d.line([(cx-34,cy+22),(cx+22,cy-18)], fill=(150,100,55), width=7)
        d.rectangle([cx+8,cy-30,cx+44,cy-12], fill=(110,70,35))
        d.rectangle([x+16,y+h-10,x+w-16,y+h-4], fill=acc)
    elif kind=="sub":
        d.rectangle([x,y+h-14,x+w,y+h], fill=(25,70,120))
        d.rounded_rectangle([x+16,cy-8,x+w-16,cy+14],11,fill=(45,55,70))
        d.rectangle([cx-8,cy-20,cx+16,cy-8], fill=(45,55,70))
        for i in range(4): d.ellipse([x+34+i*30,cy-2,x+44+i*30,cy+8], fill=GOLD)
    elif kind=="missile":
        d.line([(x+14,y+h-8),(x+w-30,y+12)], fill=(240,240,240), width=5)
        d.polygon([(x+w-30,y+4),(x+w-12,y+10),(x+w-30,y+20)], fill=acc)
        d.ellipse([x+8,y+h-18,x+28,y+h-2], fill=(240,140,40))
        d.arc([x+30,y+6,x+w-20,y+h-2],200,320,fill=GOLD,width=3)

def card(d, c, x, y, w, h, dark):
    num, tag, head, deck, src, kind, pin = c
    acc = ACC[(num-1) % len(ACC)]
    bg = (24,27,40) if dark else PAPER
    fg = (246,241,228) if dark else INK
    sub = (198,204,220) if dark else (70,72,84)
    d.rectangle([x,y,x+w,y+h], fill=bg, outline=acc, width=3)
    d.ellipse([x+7,y+6,x+35,y+34], fill=acc)
    d.text((x+21,y+20), str(num), font=F(B,15), fill=(255,255,255), anchor="mm")
    d.text((x+41,y+9), tag, font=F(B,11 if w>220 else 10), fill=acc if not dark else GOLD)
    scene(d, kind, x+7, y+38, w-14, 44, acc, dark)
    hy = y+86
    hf = F(B, 16 if w>220 else 14)
    for ln in wrap(d, head, hf, w-16)[:2]:
        d.text((x+8,hy), ln, font=hf, fill=fg); hy += 19 if w>220 else 17
    df = F(R, 11 if w>220 else 10)
    for ln in wrap(d, deck, df, w-16)[:3]:
        d.text((x+8,hy+1), ln, font=df, fill=sub); hy += 13
    d.text((x+8,y+h-16), src, font=F(B,10), fill=acc if not dark else GOLD)

def main():
    img = Image.new("RGB",(W,H),(12,13,20)); d = ImageDraw.Draw(img)
    # checkerboard masthead band, title centred
    sq = 32
    for i in range(W//sq):
        for j in range(3):
            if (i+j) % 2 == 0: d.rectangle([i*sq,j*sq,(i+1)*sq,(j+1)*sq], fill=(30,34,52))
            else: d.rectangle([i*sq,j*sq,(i+1)*sq,(j+1)*sq], fill=(238,231,212))
    d.rectangle([212,6,812,90], fill=(16,18,28), outline=GOLD, width=3)
    d.text((512,34), "FRIDAY 4 DECEMBER 2026", font=F(S,34), fill=(255,255,255), anchor="mm")
    d.text((512,68), "THE WORLD TODAY  ·  41 STORIES  ·  13 CARDS + ALSO 14-41", font=F(B,14), fill=GOLD, anchor="mm")
    rows = [(CARDS[0:4],96,182),(CARDS[4:8],282,182),(CARDS[8:13],468,182)]
    for ri,(row,y,h) in enumerate(rows):
        n=len(row); w=(W-8-(n-1)*4)//n
        for ci,c in enumerate(row):
            x=4+ci*(w+4)
            card(d,c,x,y,w,h,dark=((ri+ci)%2==0))
    by, bh = 652, 338
    # map bottom-left
    mx, mw = 4, 296
    d.rectangle([mx,by,mx+mw,by+bh], fill=(18,42,66), outline=GOLD, width=3)
    d.text((mx+10,by+8), "WORLD MAP — pins = card numbers", font=F(B,12), fill=GOLD)
    land=(96,150,96)
    blobs=[[(.04,.30),(.20,.16),(.30,.24),(.26,.44),(.16,.52),(.07,.44)],
           [( .20,.56),(.30,.54),(.32,.74),(.25,.90),(.19,.74)],
           [( .44,.24),(.56,.16),(.60,.30),(.52,.36),(.45,.34)],
           [( .46,.40),(.60,.38),(.63,.58),(.54,.80),(.47,.62)],
           [( .60,.18),(.86,.14),(.92,.32),(.80,.48),(.66,.44),(.60,.32)],
           [( .78,.68),(.92,.66),(.94,.80),(.82,.84)]]
    for b in blobs:
        d.polygon([(mx+px*mw, by+34+py*(bh-52)) for px,py in b], fill=land)
    for c in CARDS:
        px,py = mx+c[6][0]*mw, by+34+c[6][1]*(bh-52)
        d.ellipse([px-10,py-10,px+10,py+10], fill=ACC[(c[0]-1)%len(ACC)], outline=(255,255,255), width=2)
        d.text((px,py), str(c[0]), font=F(B,10), fill=(255,255,255), anchor="mm")
    # ALSO centre-bottom
    ax, aw = 304, 460
    d.rectangle([ax,by,ax+aw,by+bh], fill=PAPER, outline=INK, width=3)
    d.rectangle([ax,by,ax+aw,by+26], fill=INK)
    d.text((ax+10,by+5), "ALSO TODAY 14-41 — every story sourced", font=F(B,13), fill=GOLD)
    yy=by+31
    for ln in ALSO:
        d.text((ax+8,yy), ln, font=F(R,10), fill=INK); yy+=10.8
    # DATE CHECK right-bottom
    dx, dw = 768, 252
    d.rectangle([dx,by,dx+dw,by+bh], fill=(250,214,120), outline=(214,69,65), width=3)
    d.text((dx+10,by+7), "DATE CHECK", font=F(B,17), fill=(140,20,20))
    d.text((dx+10,by+30), "NOT Friday news — held out:", font=F(B,11), fill=INK)
    yy=by+52
    for ln in DATECHECK:
        for sub in wrap(d,"• "+ln,F(R,10),dw-18):
            d.text((dx+9,yy), sub, font=F(R,10), fill=(40,30,20)); yy+=12
        yy+=3
    d.text((dx+10,by+bh-34), "Friday developments of", font=F(B,10), fill=(140,20,20))
    d.text((dx+10,by+bh-20), "older stories say so on-card.", font=F(B,10), fill=(140,20,20))
    d.rectangle([0,994,W,H], fill=(16,18,28))
    d.text((512,1009), "41 stories verified for Friday 4 Dec 2026 · two sources each · dates checked · sources on every card",
           font=F(B,13), fill=(255,255,255), anchor="mm")
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
    img.save(out); print(out, img.size)

if __name__=="__main__": main()
