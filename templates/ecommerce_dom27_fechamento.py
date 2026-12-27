import sys,asyncio,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import estilos as e
T='E-COMMERCE NA PRÁTICA'
X='.capa h1,.fim h1{line-height:1.1}h2{line-height:1.12}'
def pg(kind,body,n,**k): return e.page('bloco',kind,body,n,top=T,extra_css=X,**k)
def li(t): return f"<li><span class=c></span><span>{t}</span></li>"
def ol(*t): return '<ol>'+''.join(f"<li><span class=n>{i}</span><span>{x}</span></li>" for i,x in enumerate(t,1))+'</ol>'
S=[
pg('capa',"<h1 style='font-size:132px'>Dezembro vendeu <em>quanto?</em></h1><div class=bar></div><p>O marketplace diz um número. O ERP diz outro.<br>O banco diz um terceiro.</p><p><b>Os três podem estar certos.</b></p>",'1/6'),
pg('miolo',"<div class=k>O CASO</div><h2>Três telas, três valores</h2><p>Um exemplo simples, do mesmo mês e da mesma loja:</p><ul><li><span>Painel de vendas: <b>R$&nbsp;100&nbsp;mil</b></span></li><li><span>Notas no ERP: <b>R$&nbsp;92&nbsp;mil</b></span></li><li><span>Repasses no banco: <b>R$&nbsp;70&nbsp;mil</b></span></li></ul><p style='margin-top:34px'>Alguém pergunta o resultado do mês e <b>cada área responde um valor.</b></p>",'2/6'),
pg('miolo alt',"<div class=k>POR QUE ACONTECE</div><h2>Cada um conta uma <em>data</em></h2>"+ol("<b>Vendido:</b> a data em que o pedido foi pago.","<b>Faturado:</b> a data em que a nota foi emitida.","<b>Recebido:</b> a data em que o repasse caiu, já sem comissão e taxas.")+"<div class=box>Pedido pago em 31/12 e faturado em 02/01 aparece em meses diferentes.</div>",'3/6'),
pg('miolo',"<div class=k>A CONTA</div><h2>Do vendido ao faturado</h2><ul><li><span>Pedidos pagos em dezembro: <b>R$&nbsp;100&nbsp;mil</b></span></li><li><span>Menos os que ficaram sem nota até 31/12: <b>R$&nbsp;12&nbsp;mil</b></span></li><li><span>Mais os de novembro com nota em dezembro: <b>R$&nbsp;4&nbsp;mil</b></span></li></ul><div class=box style='margin-top:36px'>Faturado: <b>R$&nbsp;92&nbsp;mil.</b> A diferença tem nome e lista de pedidos.</div>",'4/6'),
pg('miolo alt',"<div class=k>O QUE FAZER ATÉ 31/12</div><h2>Feche com lista</h2>"+ol("Escolha a <b>hora do corte</b> e avise todas as áreas.","Salve a lista de <b>pedidos pagos sem nota</b> no corte.","Salve a lista de <b>notas com repasse em aberto</b>, por canal.","Separe <b>cancelados e devolvidos</b> do mês."),'5/6'),
pg('fim',"<h1 style='font-size:100px;line-height:1.26'>Três números.<br><em>Uma</em> explicação.</h1><div class=bar></div><p><b>Salve</b> para o fechamento do dia 31 e <b>mande</b> para quem cuida do financeiro da loja.</p>",'6/6',footr='SIGA PARA VER MAIS'),
]
asyncio.run(e.render(S,sys.argv[1]))
