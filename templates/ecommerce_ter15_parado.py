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
page('dark',"<h1>Tem produto<br>que não vendeu<br>nem na <span class='g'>Black<br>Friday.</span></h1><div class='sub'>Estoque parado é <b>dinheiro preso.</b> E o seu ERP já sabe quais são.</div>",'ARRASTE ›','E-COMMERCE NA PRÁTICA'),
page('white',"<h2>O caso</h2><p>A loja comprou pesado para a <b>Black Friday</b> e o <b>Natal</b>. Os mais vendidos acabaram rápido.</p><p>Outros <b>quase não saíram</b> da prateleira, nem com desconto.</p><div class='box'>Esse estoque ocupa espaço, pode gerar <span class='o'>custo de armazenagem</span> no fulfillment e prende o caixa da reposição.</div>",'2/6'),
page('white',"<h2>Como enxergar</h2><p>A <b>curva ABC</b> separa os produtos pelo peso na venda. Poucos itens <b>A</b> trazem a maior parte do faturamento. Muitos itens <b>C</b> vendem pouco.</p><div class='box'>Junte a curva com os <span class='o'>dias sem venda</span> de cada SKU. Aí aparece quem está parado de verdade.</div><p>Olhe o <b>valor parado</b>, não só a quantidade.</p>",'3/6'),
page('white',"<h2>O fluxo</h2><ol><li><span class='n'>1</span><span>O ERP gera o relatório de <b>giro por SKU</b>, com a data da última venda.</span></li><li><span class='n'>2</span><span>O estoque aparece <b>por depósito</b>, incluindo o que está no Full.</span></li><li><span class='n'>3</span><span>O comercial decide: <b>promoção</b>, kit com um item A ou trazer de volta do Full.</span></li><li><span class='n'>4</span><span>As <b>compras de janeiro</b> usam essa lista antes de repor.</span></li></ol>",'4/6'),
page('white',"<h2>O que o seu sistema<br>precisa ter</h2><ul><li><span class='c'></span><span><b>Data da última venda</b> de cada SKU, em todos os canais</span></li><li><span class='c'></span><span>Estoque <b>por depósito</b>, inclusive o do marketplace</span></li><li><span class='c'></span><span><b>Custo médio</b> atualizado para saber o valor parado</span></li><li><span class='c'></span><span><b>Curva ABC</b> por período e por canal</span></li></ul><div class='box'>Comprar bem começa por <span class='o'>saber o que não saiu.</span></div>",'5/6'),
page('dark',"<h1>Estoque parado<br>não é estoque.<br>É <span class='g'>caixa preso.</span></h1><div class='sub'>Faltam 10 dias para o Natal e ainda dá tempo de girar. <b>Siga para ver mais <span style=\"white-space:nowrap\">e-commerce</span> na prática.</b></div><div class='btn'>@rodrigolima.erp</div>",'6/6','SALVE ESTE POST','E-commerce na prática'),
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
