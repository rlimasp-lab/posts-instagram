"""Enigma da Reforma nº 1: ND tipo 06 pagamento antecipado (pré-venda). Rodar da raiz do repositório."""
import asyncio,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import estilos as e
T='ENIGMA DA REFORMA Nº 1'
C='h1{font-size:112px;line-height:1.14}.stamp{top:172px}.miolo{background-image:repeating-linear-gradient(transparent 0 59px,#ebe3d3 59px 61px)}.miolo p,.miolo .box{font-size:39px}.miolo ul li{font-size:37px}.col .i{font-size:33px}'
def pg(k,b,n,**a): return e.page('caso',k,b,n,top=T,extra_css=C,**a)
S=[
pg('capa',"<h1 style='margin-top:90px'>A nota saiu.<br>O produto <em>não.</em></h1><div class=pistas><div class=c><b>PISTA A</b>O dinheiro já caiu na conta.</div><div class=c><b>PISTA B</b>O estoque não se mexeu.</div><div class=c><b>PISTA C</b>O relógio marca 5 dias.</div></div>",'1/6',stamp='ARQUIVO ABERTO',footr='siga as pistas →'),
pg('miolo',"<div class=k>A CENA</div><h2>Pré-venda no site</h2><p>A loja abre a pré-venda de um lançamento. O consumidor <b>paga hoje</b> e só recebe <b>em 30 dias</b>.</p><p>O pedido está pago, mas não há o que expedir.</p><div class=box>A dúvida do caso: o IBS e a CBS esperam a entrega ou começam no pagamento?</div>",'2/6'),
pg('miolo',"<div class=k>PISTA 1: A REGRA</div><h2>O pagamento <em>conta</em></h2><p>Recebeu antes de entregar? O débito de IBS e CBS é <b>antecipado</b> para o período do pagamento.</p><p>O documento é a <b>Nota de Débito tipo 06</b>, pagamento antecipado, da NT 2025.002.</p><div class=box>Ela registra o dinheiro que entrou. A saída do produto fica para a nota de venda.</div>",'3/6'),
pg('miolo',"<div class=k>PISTA 2: O RELÓGIO</div><h2>Os 5 dias</h2><div class=cols style='margin-top:0'><div class='col a'><div class=l>Entregou em até 5 dias</div><div class=i>Com a nota de venda emitida, a tipo 06 é dispensada</div><div class=i>Débito no período da entrega</div></div><div class='col b'><div class=l>Vai passar de 5 dias</div><div class=i>Emita a tipo 06 em até 5 dias do pagamento</div><div class=i>Débito no período do pagamento</div></div></div><p style='margin-top:36px'>Limite: o <b>3º dia</b> do período de apuração seguinte.</p>",'4/6',src='Base: Decreto 13.194/2026 (CBS) e Resolução CGIBS 23/2026 (IBS).'),
pg('miolo',"<div class=k>A SOLUÇÃO</div><h2>O ERP precisa ter</h2><ul><li><span class=c></span><span>Pedido de pré-venda <b>separado</b> do pedido normal</span></li><li><span class=c></span><span><b>Alerta</b> de pedido pago sem entrega antes do 5º dia</span></li><li><span class=c></span><span>Nota de venda com a <b>chave da tipo 06</b>, para não pagar duas vezes</span></li><li><span class=c></span><span>Não vai mais entregar? <b>Evento 112140</b> para os itens não fornecidos</span></li></ul>",'5/6'),
pg('fim',"<h1 style='font-size:78px;margin-top:100px'>O pagamento abriu o caso.<br>A entrega <em>fecha.</em></h1><p><b>Salve</b> para a próxima pré-venda e <b>mande</b> para quem cuida do fiscal da loja.</p>",'6/6',stamp='SOLUCIONADO',src='Regulamentação em andamento. Valide sempre com o seu contador.'),
]
asyncio.run(e.render(S,sys.argv[1]))
