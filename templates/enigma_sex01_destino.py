"""Enigma da Reforma nº 4: presente entregue em outra cidade e o IBS do destino. Rodar da raiz do repositório."""
import asyncio,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import estilos as e
T='ENIGMA DA REFORMA Nº 4'
C='h1{font-size:96px;line-height:1.14}h2{line-height:1.28}.stamp{top:172px}.miolo{background-image:repeating-linear-gradient(transparent 0 59px,#ebe3d3 59px 61px)}.miolo p,.miolo .box{font-size:39px}.miolo ul li{font-size:37px}.col .i{font-size:33px}'
def pg(k,b,n,**a): return e.page('caso',k,b,n,top=T,extra_css=C,**a)
def li(t): return f"<li><span class=c></span><span>{t}</span></li>"
S=[
pg('capa',"<h1 style='margin-top:130px'>Comprou em São Paulo.<br>O IBS é de <em>Recife.</em></h1><div class=pistas><div class=c><b>PISTA A</b>O comprador mora em São Paulo.</div><div class=c><b>PISTA B</b>A loja fica em Curitiba.</div><div class=c><b>PISTA C</b>A caixa é um presente.</div></div>",'1/6',stamp='ARQUIVO ABERTO',footr='siga as pistas →'),
pg('miolo',"<div class=k>A CENA</div><h2>Um presente, três cidades</h2><p>Uma cliente de <b>São Paulo</b> compra um perfume no site de uma loja de <b>Curitiba</b>.</p><p>No pedido, ela pede a entrega na casa da mãe, em <b>Recife</b>.</p><div class=box>A dúvida do caso: qual das três cidades define o IBS dessa venda?</div>",'2/6'),
pg('miolo',"<div class=k>PISTA 1: A REGRA</div><h2>Siga a <em>caixa</em></h2><p>Na venda de produto, o local da operação é onde ele é <b>entregue</b>.</p><p>Na compra pela internet, vale o <b>destino final</b> que o comprador indicou.</p><div class=box>O IBS soma a alíquota do <b>estado</b> e a do <b>município</b> de destino. Neste caso, Pernambuco e Recife.</div>",'3/6',src='Base: LC 214/2025, arts. 11 e 15.'),
pg('miolo',"<div class=k>PISTA 2: O RELÓGIO</div><h2>Por que ninguém notou</h2><div class=cols style='margin-top:0'><div class='col a'><div class=l>2027 e 2028</div><div class=i>0,05% do estado e 0,05% do município</div><div class=i>Igual no país todo</div><div class=i>Cidade errada não muda o valor</div></div><div class='col b'><div class=l>A partir de 2029</div><div class=i>A alíquota do IBS começa a subir</div><div class=i>Cada estado e município pode ter a sua</div><div class=i>Cidade errada pode virar imposto errado</div></div></div>",'4/6',src='Base: LC 214/2025, arts. 14, 15 e 344. O ICMS segue com regras próprias na transição.'),
pg('miolo',"<div class=k>A SOLUÇÃO</div><h2>O ERP precisa ter</h2><ul>"+li("Endereço do <b>comprador</b> e da <b>entrega</b> em campos separados")+li("Integração que traz os <b>dois</b> do site e do marketplace")+li("<b>Local de entrega</b> na nota quando for diferente do comprador")+li("Código do <b>município</b> conferido pelo CEP da entrega")+"</ul>",'5/6'),
pg('fim',"<h1 style='font-size:78px;margin-top:100px'>Não siga quem pagou.<br>Siga a <em>entrega.</em></h1><p><b>Salve</b> para testar um pedido de presente e <b>mande</b> para quem cuida da integração da loja.</p>",'6/6',stamp='SOLUCIONADO',src='Regulamentação em andamento. Valide sempre com o seu contador.'),
]
asyncio.run(e.render(S,sys.argv[1]))
