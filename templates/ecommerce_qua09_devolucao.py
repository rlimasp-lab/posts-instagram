import base64,asyncio,sys
from playwright.async_api import async_playwright
S=sys.argv[1]; OUT=sys.argv[2]
I='/usr/share/fonts/opentype/inter/'
def ff(n,p,w='400',fmt='truetype'):
    b=base64.b64encode(open(p,'rb').read()).decode()
    return f"@font-face{{font-family:'{n}';src:url(data:font/{'ttf' if fmt=='truetype' else 'otf'};base64,{b}) format('{fmt}');font-weight:{w}}}"
FONTS=ff('Anton',S+'/fonts/Anton.ttf')+ff('Oswald',S+'/fonts/Oswald.ttf','200 700')+''.join(ff('Inter',I+f,w,'opentype') for f,w in [('Inter-Regular.otf','400'),('Inter-Medium.otf','500'),('Inter-SemiBold.otf','600'),('Inter-Bold.otf','700')])
CSS=FONTS+"""
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden}
.s{width:1080px;height:1350px;position:relative;padding:150px 96px 0;font-family:Inter;display:flex;flex-direction:column}
.dark{background:radial-gradient(circle at 75% 10%,#262626 0%,#070707 75%);color:#fff}
.white{background:#fff;color:#555}
.white:before{content:'';position:absolute;top:0;left:0;right:0;height:12px;background:linear-gradient(90deg,#f7a823,#e3101a)}
.pill{position:absolute;top:100px;left:96px;border:3px solid #f7a823;color:#f7a823;border-radius:60px;padding:12px 30px;font-family:Oswald;font-weight:600;font-size:26px;letter-spacing:3px}
.main{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:40px}
h1{font-family:Anton;font-weight:400;text-transform:uppercase;font-size:124px;line-height:1.22;letter-spacing:.5px}
.g{background:linear-gradient(90deg,#f7a823,#e3101a);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{font-size:38px;line-height:1.45;color:#e8e8e8;margin-top:40px}
.sub b{color:#fff}
h2{font-family:Oswald;font-weight:700;color:#e07a26;font-size:84px;line-height:1.15;margin-bottom:40px}
p{font-size:38px;line-height:1.5;margin-bottom:30px}
p b,li b{color:#1f1f1f;font-weight:700}
.box{background:#f4ece3;border-radius:28px;padding:40px 44px;font-size:38px;line-height:1.5;color:#333;margin:14px 0 34px}
.box .o{color:#e07a26;font-weight:700}
ol{list-style:none}
ol li{display:flex;gap:34px;align-items:flex-start;font-size:37px;line-height:1.45;margin-bottom:40px}
ol li .n{flex-shrink:0;width:60px;height:60px;background:#e07a26;color:#fff;border-radius:10px;font-family:Oswald;font-weight:700;font-size:34px;display:flex;align-items:center;justify-content:center;margin-top:-2px}
ul{list-style:none;margin-bottom:30px}
ul li{display:flex;gap:30px;align-items:flex-start;font-size:36px;line-height:1.45;padding:20px 0;border-bottom:2px solid #eee}
ul li .c{flex-shrink:0;width:42px;height:42px;background:#e07a26;border-radius:8px;margin-top:6px;display:flex;align-items:center;justify-content:center}
ul li .c:after{content:'';width:10px;height:20px;border:solid #fff;border-width:0 5px 5px 0;transform:rotate(45deg);margin-top:-5px}
.foot{position:absolute;left:96px;right:96px;bottom:70px;display:flex;justify-content:space-between;font-family:Oswald;font-weight:500;font-size:28px;color:#999;letter-spacing:.5px}
.dark .foot{color:#fff}
.btn{display:inline-block;align-self:flex-start;background:#e07a26;color:#fff;font-family:Oswald;font-weight:600;font-size:46px;padding:22px 42px;border-radius:16px;margin-top:56px}
.fine{font-size:25px;color:#9a9a9a;margin-top:44px}
"""
def page(cls,body,n,pill='',left='@rodrigolima.erp'):
    pl=f"<div class='pill'>{pill}</div>" if pill else ''
    return f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='s {cls}'>{pl}<div class='main'>{body}</div><div class='foot'><span>{left}</span><span>{n}</span></div></div></body></html>"
slides=[
page('dark',"<h1>O Natal passa.<br>As devoluções<br><span class='g'>chegam depois.</span></h1><div class='sub'>Janeiro é o mês das trocas. Se o produto volta e o ERP não acompanha, <b>o estoque e o caixa ficam errados</b>.</div>",'ARRASTE ›','E-COMMERCE NA PRÁTICA'),
page('white',"<h2>O caso</h2><p>Na compra online, o cliente tem <b>7 dias</b> para desistir, pelo artigo 49 do Código de Defesa do Consumidor.</p><p>O pacote volta, fica <b>numa caixa no canto</b> e ninguém dá entrada no sistema.</p><div class='box'>O marketplace já <b>estornou o cliente</b>, mas o produto não voltou para o estoque. <span class='o'>Ele existe e não aparece para venda.</span></div>",'2/6'),
page('white',"<h2>Por que acontece</h2><p>A devolução corre em <b>três lugares ao mesmo tempo</b>: no marketplace, na transportadora e no armazém.</p><div class='box'>Se cada um anda sozinho, <span class='o'>o estorno, a nota e o estoque não se encontram.</span></div><p>No fim do mês, a conciliação mostra <b>valores que ninguém sabe explicar</b>.</p>",'3/6'),
page('white',"<h2>O fluxo</h2><ol><li><span class='n'>1</span><span>A devolução aberta no canal entra no ERP <b>ligada ao pedido original</b>.</span></li><li><span class='n'>2</span><span>O pacote chega e passa por <b>conferência</b>: item certo, quantidade e estado.</span></li><li><span class='n'>3</span><span>Sai a <b>nota de devolução</b> e o item entra no depósito certo: <b>venda</b> ou <b>avaria</b>.</span></li><li><span class='n'>4</span><span>O estorno do marketplace é <b>conciliado</b> com a devolução no financeiro.</span></li></ol>",'4/6'),
page('white',"<h2>O que o seu sistema<br>precisa ter</h2><ul><li><span class='c'></span><span>Devolução <b>ligada ao pedido e à nota</b> de venda</span></li><li><span class='c'></span><span><b>Depósito separado</b> para item em análise ou com avaria</span></li><li><span class='c'></span><span>Painel das <b>devoluções a caminho</b> e das que já chegaram</span></li><li><span class='c'></span><span>Estorno do canal <b>batido com a devolução</b> no financeiro</span></li></ul><div class='box'>Defina um <b>prazo interno</b>: <span class='o'>pacote que chegou hoje tem entrada no sistema hoje.</span></div>",'5/6'),
page('dark',"<h1>Manda para<br>quem recebe as<br><span class='g'>devoluções.</span></h1><div class='sub'>Janeiro chega rápido. <b>Siga para ver mais <span style=\"white-space:nowrap\">e-commerce</span> na prática.</b></div><div class='btn'>@rodrigolima.erp</div>",'6/6','SALVE ESTE POST','E-commerce na prática'),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome');pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(slides,1):
            await pg.set_content(h);await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(300)
            ov=await pg.evaluate("(()=>{const m=document.querySelector('.main'),f=document.querySelector('.foot');const r=[...m.querySelectorAll('*')].reduce((a,e)=>Math.max(a,e.getBoundingClientRect().bottom),0);return [Math.round(r),Math.round(f.getBoundingClientRect().top),Math.round(m.getBoundingClientRect().top)]})()")
            print(i,ov)
            await pg.screenshot(path=f'{OUT}_{i:02d}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
