import sys,asyncio,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import estilos as e
T='E-commerce na prática'
def pg(kind,body,n,**k): return e.page('conversa',kind,body,n,top=T,**k)
def li(t): return f"<li><span class=c></span><span>{t}</span></li>"
def ol(*t): return '<ol>'+''.join(f"<li><span class=n>{i}</span><span>{x}</span></li>" for i,x in enumerate(t,1))+'</ol>'
S=[
pg('capa',"<h1>O frete come a margem e o culpado é o <em>cadastro</em>.</h1><p>Eu vejo muita loja brigar com a transportadora quando o erro está na <b>medida da caixa</b>.</p>",'1/6'),
pg('miolo',"<h2>A cena que eu mais vejo</h2><p>O produto pesa <b>1 kg</b>. No cadastro, alguém digitou 1 kg e deixou a medida do produto <b>sem a embalagem</b>.</p><p>O frete foi calculado com esse dado. Depois, a transportadora mediu a caixa de verdade.</p><div class=box>A diferença chega dias depois, quando a venda já foi fechada.</div>",'2/6'),
pg('miolo',"<h2>Caixa grande <em>também pesa</em></h2><p>Caixa de 40 x 30 x 20 cm com 1 kg dentro:</p><div class=cols><div class='col a'><div class=l>Na balança</div><div class=i><b>1 kg</b></div><div class=i>Peso real</div></div><div class='col b'><div class=l>Na conta</div><div class=i>24.000 ÷ 6.000 = 4 kg</div><div class=i>Peso cúbico</div></div></div><p style='margin-top:34px'>Em geral, vale o <b>maior</b>. O divisor 6.000 é comum, mas confira o do seu contrato.</p>",'3/6'),
pg('miolo',"<h2>Onde o erro nasce</h2><ul>"+li("Medida do <b>produto</b>, e não da caixa pronta para envio.")+li("Peso em <b>grama</b> num sistema e em <b>quilo</b> no outro.")+li("Kit com a medida de <b>uma peça só</b>.")+li("Embalagem trocada e cadastro antigo.")+li("Cada canal com uma medida diferente.")+"</ul>",'4/6'),
pg('miolo',"<h2>O que eu faria em janeiro</h2>"+ol("Liste os <b>20 itens</b> que mais saem.","Meça e pese cada um <b>já embalado</b>.","Corrija no <b>ERP</b> e envie de lá para todos os canais.","Compare frete <b>calculado</b> e <b>cobrado</b>, por pedido.","Defina <b>quem mede</b> quando a embalagem muda."),'5/6'),
pg('fim',"<h1>Uma fita métrica pode render mais que um <em>desconto</em>.</h1><p><b>Salve</b> para fazer em janeiro e <b>mande</b> para quem cuida do cadastro e da expedição.</p><p>Na sua loja, quem mede a caixa?</p>",'6/6',footr='siga para ver mais'),
]
asyncio.run(e.render(S,sys.argv[1]))
