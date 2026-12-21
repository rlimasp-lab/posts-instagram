"""Estilos novos para variar o feed: CASO (série Enigma da Reforma), FICHA, BLOCO e CONVERSA.
Regras de uso e rodízio em ESTILOS.md. Uso:
    import estilos as e
    S=[e.page('caso','capa',body,'1/6',top='ENIGMA DA REFORMA Nº 1'), ...]
    asyncio.run(e.render(S,'2026-12/seg21_enigma01'))
Classes que funcionam no body de qualquer estilo:
    h1, h2, p, b, em (destaque), .k (rótulo pequeno), .box (caixa de destaque),
    ol > li > .n + span (passos numerados), ul > li > .c + span (checklist),
    .cols > .col.a / .col.b > .l + .i (comparação), .pistas > .c > b + texto (bilhetes),
    .fine (texto pequeno, ex.: aviso do contador).
Kinds: 'capa', 'miolo', 'fim'. O render imprime avisos se algo passar da área útil."""
import base64, asyncio
from playwright.async_api import async_playwright
G='/usr/share/fonts/truetype/google-fonts/ofl/'; I='/usr/share/fonts/opentype/inter/'
def ff(n,p,w='400'):
    return f"@font-face{{font-family:'{n}';src:url(data:font/ttf;base64,{base64.b64encode(open(p,'rb').read()).decode()});font-weight:{w}}}"
FONTS=(ff('Arch',G+'archivoblack/ArchivoBlack-Regular.ttf')+ff('DMS',G+'dmsans/DMSans[opsz,wght].ttf','100 1000')
 +ff('Mono',G+'anonymouspro/AnonymousPro-Regular.ttf')+ff('Mono',G+'anonymouspro/AnonymousPro-Bold.ttf','700')
 +ff('Int',I+'Inter-Regular.otf')+ff('Int',I+'Inter-SemiBold.otf','600')+ff('Int',I+'Inter-ExtraBold.otf','800'))
HANDLE='@rodrigolima.erp'
BASE="""*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;display:flex;flex-direction:column}
.main{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0}
ol,ul{list-style:none}
h1+p,h1+.pistas{margin-top:34px}
ol li{display:flex;gap:28px;align-items:flex-start;margin-bottom:30px}
ol li .n{flex-shrink:0;width:58px;height:58px;display:flex;align-items:center;justify-content:center;font-size:30px;margin-top:-2px}
ul li{display:flex;gap:26px;align-items:flex-start;padding:18px 0}
ul li .c{flex-shrink:0;width:40px;height:40px;margin-top:5px;display:flex;align-items:center;justify-content:center}
ul li .c:after{content:'';width:9px;height:19px;border:solid currentColor;border-width:0 5px 5px 0;transform:rotate(45deg);margin-top:-5px}
.cols{display:flex;gap:26px;margin-top:36px}.col{flex:1;padding:30px 28px}
.col .l{font-size:22px;letter-spacing:2px;text-transform:uppercase;margin-bottom:16px;font-weight:700}
.col .i{font-size:30px;line-height:1.35;padding:12px 0;border-top:1.5px solid currentColor}
"""
# ---------- CASO: dossiê de investigação (série fixa Enigma da Reforma)
CASO=BASE+""".s{font-family:DMS;color:#1b1b1b}
.capa,.fim{background:#1b1d1f;padding:70px}
.miolo{background:#f3ede1;background-image:repeating-linear-gradient(transparent 0 59px,#ddd3c0 59px 61px);padding:84px 86px 70px}
.miolo:before{content:'';position:absolute;left:62px;top:0;bottom:0;width:3px;background:#c9584e;opacity:.55}
.folder{position:relative;flex:1;background:#d9bf8c;border-radius:6px 6px 10px 10px;padding:66px 62px 52px;margin-top:40px;display:flex;flex-direction:column;box-shadow:0 30px 60px rgba(0,0,0,.5)}
.folder:before{content:'';position:absolute;top:-38px;left:0;width:320px;height:40px;background:#d9bf8c;border-radius:10px 10px 0 0}
.lbl{display:flex;justify-content:space-between;font-family:Mono;font-weight:700;font-size:25px;letter-spacing:3px;border-bottom:3px solid #1b1b1b;padding-bottom:16px}
.miolo .lbl{border-color:#8a7f6c;color:#6b6152}
.stamp{position:absolute;right:52px;top:140px;transform:rotate(-12deg);border:7px solid #b3261e;color:#b3261e;font-family:Mono;font-weight:700;font-size:42px;letter-spacing:6px;padding:6px 22px;opacity:.88}
h1{font-family:Arch;font-weight:400;font-size:100px;line-height:1.04;letter-spacing:-2px;text-transform:uppercase}
h2{font-family:Arch;font-weight:400;font-size:70px;line-height:1.08;letter-spacing:-1px;margin-bottom:34px;text-transform:uppercase}
em{font-style:normal;color:#b3261e}
.k{font-family:Mono;font-weight:700;font-size:26px;letter-spacing:3px;color:#b3261e;margin-bottom:20px}
p{font-size:35px;line-height:1.5;margin-bottom:26px;color:#2b2b2b}b{font-weight:800;color:#111}
.box{border:3px dashed #1b1b1b;padding:30px 34px;font-size:33px;line-height:1.45;margin:10px 0 26px;background:rgba(255,255,255,.45)}
ol li{font-size:33px;line-height:1.45}ol li .n{font-family:Mono;font-weight:700;border:3px solid #b3261e;color:#b3261e;border-radius:50%}
ul li{font-size:33px;line-height:1.4;border-bottom:1.5px solid #ddd3c0}ul li .c{border:3px solid #1b1b1b;color:#b3261e}
.col.a{border:3px solid #1b1b1b}.col.b{background:#1b1d1f;color:#f3ede1}
.pistas{display:flex;gap:24px;margin-top:40px}
.pistas .c{flex:1;background:#fffdf6;padding:24px 22px 26px;font-size:27px;line-height:1.35;transform:rotate(-1.5deg);box-shadow:0 6px 14px rgba(0,0,0,.22);position:relative}
.pistas .c:nth-child(2){transform:rotate(1.6deg)}.pistas .c:nth-child(3){transform:rotate(-.6deg)}
.pistas .c:before{content:'';position:absolute;top:-16px;left:50%;margin-left:-50px;width:100px;height:30px;background:rgba(232,220,170,.9)}
.pistas .c b{display:block;font-family:Mono;font-size:21px;letter-spacing:2px;color:#b3261e;margin-bottom:8px}
.fine{font-size:22px;color:#5a5244;margin-top:30px}
.ft{display:flex;justify-content:space-between;font-family:Mono;font-size:24px;letter-spacing:1px;margin-top:34px}
.capa .ft,.fim .ft{color:#d9bf8c}.miolo .ft{color:#6b6152}"""
def _caso(kind,body,n,top,stamp,src,footr):
    st=f"<div class=stamp>{stamp}</div>" if stamp else ''
    srcd=f"<div class=fine>{src}</div>" if src else ''
    ft=f"<div class=ft><span>{HANDLE}</span><span>{footr or n}</span></div>"
    if kind=='miolo':
        return f"<div class='s miolo'><div class=lbl><span>{top}</span><span>{n}</span></div><div class=main>{body}</div>{srcd}{ft}</div>"
    return f"<div class='s {kind}'><div class=folder><div class=lbl><span>ARQUIVO: REFORMA</span><span>{top}</span></div>{st}<div class=main>{body}</div>{srcd}</div>{ft}</div>"
# ---------- FICHA: documento fiscal em papel quadriculado
FICHA=BASE+""".s{background:#fbfaf6;background-image:linear-gradient(#e9e4da 1.5px,transparent 1.5px),linear-gradient(90deg,#e9e4da 1.5px,transparent 1.5px);background-size:54px 54px;padding:80px 84px 70px;font-family:DMS;color:#161616}
.fim{background-color:#161616;background-image:linear-gradient(#262626 1.5px,transparent 1.5px),linear-gradient(90deg,#262626 1.5px,transparent 1.5px);color:#fbfaf6}
.hd{display:flex;justify-content:space-between;font-family:Mono;font-size:24px;letter-spacing:2px;border:2.5px solid currentColor;padding:18px 24px}
.k{font-family:Mono;font-weight:700;font-size:26px;letter-spacing:3px;color:#d2491a;margin-bottom:24px}
h1{font-weight:800;font-size:112px;line-height:1.03;letter-spacing:-3px}
h2{font-weight:800;font-size:76px;line-height:1.06;letter-spacing:-2px;margin-bottom:32px}
em{font-style:normal;background:#ffd23f;color:#161616;padding:0 10px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
p{font-size:35px;line-height:1.48;margin-bottom:24px;color:#333}.fim p{color:#d8d4cc}b{font-weight:800;color:inherit}
.box{border:2.5px solid #161616;background:#fff;padding:28px 32px;font-size:33px;line-height:1.45;margin:8px 0 24px;font-family:DMS}
ol li{font-size:33px;line-height:1.45}ol li .n{font-family:Mono;font-weight:700;background:#161616;color:#ffd23f}
ul li{font-size:33px;line-height:1.4;border-bottom:2px dashed #cfc8bb}ul li .c{border:2.5px solid #161616;background:#ffd23f;color:#161616}
.col.a{border:2.5px solid #161616;background:#fff}.col.b{background:#161616;color:#ffd23f}
.fine{font-family:Mono;font-size:21px;opacity:.75;margin-top:24px}
.ft{display:flex;justify-content:space-between;font-family:Mono;font-size:24px;border-top:2.5px dashed currentColor;padding-top:20px;margin-top:30px}"""
def _ficha(kind,body,n,top,stamp,src,footr):
    srcd=f"<div class=fine>{src}</div>" if src else ''
    return f"<div class='s {kind}'><div class=hd><span>{top}</span><span>DOC. {n}</span></div><div class=main>{body}</div>{srcd}<div class=ft><span>{HANDLE}</span><span>{footr or 'arraste >>'}</span></div></div>"
# ---------- BLOCO: cor sólida, tipografia gigante (amarelo na capa e no fim, preto e branco no miolo)
BLOCO=BASE+""".s{padding:76px 80px 66px;font-family:Int;color:#111}
.capa,.fim{background:#ffcf33}.miolo{background:#fff}.miolo.alt{background:#111;color:#fff}
.tp{display:flex;justify-content:space-between;font-weight:800;font-size:24px;letter-spacing:2px}
.capa .main,.fim .main{justify-content:flex-end}
h1{font-family:Arch;font-weight:400;font-size:150px;line-height:.96;letter-spacing:-5px;text-transform:uppercase}
h2{font-family:Arch;font-weight:400;font-size:82px;line-height:1;letter-spacing:-2px;text-transform:uppercase;margin-bottom:36px}
.bar{width:170px;height:20px;background:currentColor;margin:40px 0 30px}
em{font-style:normal;background:#ffcf33;color:#111;padding:0 12px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.capa em,.fim em{background:#111;color:#ffcf33}
.k{font-weight:800;font-size:24px;letter-spacing:3px;margin-bottom:22px;opacity:.7}
p{font-size:36px;line-height:1.45;font-weight:600;margin-bottom:24px}b{font-weight:800}
.box{background:#ffcf33;color:#111;padding:30px 34px;font-size:34px;line-height:1.42;font-weight:600;margin:8px 0 24px}
ol li{font-size:34px;line-height:1.42;font-weight:600}ol li .n{font-family:Arch;background:#111;color:#ffcf33}.alt ol li .n{background:#ffcf33;color:#111}
ul li{font-size:34px;line-height:1.4;font-weight:600;border-bottom:3px solid currentColor}ul li .c{background:#ffcf33;color:#111}
.col.a{border:4px solid currentColor}.col.b{background:#ffcf33;color:#111}
.fine{font-size:22px;font-weight:600;opacity:.75;margin-top:30px}
.ft{display:flex;justify-content:space-between;font-weight:800;font-size:24px;margin-top:40px}"""
def _bloco(kind,body,n,top,stamp,src,footr):
    srcd=f"<div class=fine>{src}</div>" if src else ''
    return f"<div class='s {kind}'><div class=tp><span>{top}</span><span>{n}</span></div><div class=main>{body}</div>{srcd}<div class=ft><span>{HANDLE}</span><span>{footr or 'ARRASTE →'}</span></div></div>"
# ---------- CONVERSA: cartão de post de rede social, voz em primeira pessoa
CONV=BASE+""".s{background:#eef0f3;padding:70px 76px;font-family:Int;color:#0f1419}
.fim{background:linear-gradient(160deg,#f7a823,#e3501a)}
.card{flex:1;background:#fff;border-radius:30px;padding:56px 58px 44px;display:flex;flex-direction:column}
.who{display:flex;align-items:center;gap:22px;margin-bottom:30px}
.av{width:88px;height:88px;border-radius:50%;background:linear-gradient(135deg,#f7a823,#e3101a);color:#fff;font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center}
.nm{font-weight:800;font-size:32px}.hn{font-size:26px;color:#536471;margin-top:4px}
h1{font-size:72px;line-height:1.15;font-weight:800;letter-spacing:-1.5px}
h2{font-size:54px;line-height:1.15;font-weight:800;letter-spacing:-1px;margin-bottom:28px}
em{font-style:normal;color:#e3501a}
.k{font-weight:800;font-size:22px;letter-spacing:2px;color:#536471;margin-bottom:18px;text-transform:uppercase}
p{font-size:36px;line-height:1.42;margin-bottom:24px}b{font-weight:800}
.box{background:#f4f6f8;border-left:8px solid #e3501a;border-radius:12px;padding:26px 30px;font-size:33px;line-height:1.42;margin:6px 0 24px}
ol li{font-size:33px;line-height:1.42}ol li .n{background:#0f1419;color:#fff;border-radius:50%;font-weight:800}
ul li{font-size:33px;line-height:1.4;border-bottom:1.5px solid #e6e9ec}ul li .c{background:#e3501a;color:#fff;border-radius:50%}
.col{border-radius:16px}.col.a{background:#f4f6f8}.col.b{background:#0f1419;color:#fff}
.fine{font-size:22px;color:#536471;margin-top:24px}
.meta{margin-top:26px;padding-top:24px;border-top:1.5px solid #e6e9ec;font-size:25px;color:#536471;display:flex;justify-content:space-between}"""
def _conv(kind,body,n,top,stamp,src,footr):
    srcd=f"<div class=fine>{src}</div>" if src else ''
    return f"<div class='s {kind}'><div class=card><div class=who><div class=av>RL</div><div><div class=nm>Rodrigo Lima</div><div class=hn>{HANDLE} · {top}</div></div></div><div class=main>{body}</div>{srcd}<div class=meta><span>{footr or 'arraste para o lado'}</span><span>{n}</span></div></div></div>"
STY={'caso':(CASO,_caso),'ficha':(FICHA,_ficha),'bloco':(BLOCO,_bloco),'conversa':(CONV,_conv)}
def page(style,kind,body,n,top='',stamp='',src='',footr='',extra_css=''):
    """kind: capa | miolo | fim (no BLOCO, 'miolo alt' deixa o slide preto). top: rótulo do cabeçalho.
    stamp: carimbo (só CASO, capa/fim; ex.: 'ARQUIVO ABERTO', 'SOLUCIONADO')."""
    css,fn=STY[style]
    return f"<html><head><meta charset='utf-8'><style>{FONTS}{css}{extra_css}</style></head><body>{fn(kind,body,n,top,stamp,src,footr)}</body></html>"
CHECK="""(()=>{const m=document.querySelector('.main');const mr=m.getBoundingClientRect();let worst=0;
for(const e of m.querySelectorAll('*')){const r=e.getBoundingClientRect();worst=Math.max(worst,r.bottom-mr.bottom,mr.top-r.top)}
return Math.round(worst)})()"""
async def render(slides,prefix):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(slides,1):
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            over=await pg.evaluate(CHECK)
            if over>2: print(f'AVISO slide {i}: conteúdo passa da área útil em {over}px; corte texto')
            await pg.screenshot(path=f'{prefix}_{i:02d}.jpg',type='jpeg',quality=92)
        await b.close()
