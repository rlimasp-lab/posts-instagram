"""Enigma da Reforma nº 3: brinde e bonificação (leve 3, pague 2) no IBS e na CBS. Rodar da raiz do repositório."""
import asyncio,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import estilos as e
T='ENIGMA DA REFORMA Nº 3'
C='h1{font-size:104px;line-height:1.14}h2{line-height:1.28}.stamp{top:172px}.miolo{background-image:repeating-linear-gradient(transparent 0 59px,#ebe3d3 59px 61px)}.miolo p,.miolo .box{font-size:39px}.miolo ul li{font-size:37px}.col .i{font-size:33px}'
F='Base: LC 214/2025, art. 5º, e Decreto 12.955/2026 (CBS), alterado pelo Decreto 13.194/2026.'
def pg(k,b,n,**a): return e.page('caso',k,b,n,top=T,extra_css=C,**a)
def li(t): return f"<li><span class=c></span><span>{t}</span></li>"
S=[
pg('capa',"<h1 style='margin-top:130px'>Saiu de graça.<br>Pagou <em>imposto.</em></h1><div class=pistas><div class=c><b>PISTA A</b>Dois itens com preço zero.</div><div class=c><b>PISTA B</b>Só um deles tem IBS e CBS.</div><div class=c><b>PISTA C</b>A resposta está no motivo.</div></div>",'1/6',stamp='ARQUIVO ABERTO',footr='siga as pistas →'),
pg('miolo',"<div class=k>A CENA</div><h2>Duas promoções</h2><p>Uma loja de cosméticos faz <b>leve 3, pague 2</b> no creme.</p><p>Na mesma semana, manda uma <b>nécessaire de brinde</b> em cada pedido.</p><div class=box>A dúvida do caso: se os dois saem por zero, por que só um paga IBS e CBS?</div>",'2/6'),
pg('miolo',"<div class=k>PISTA 1: A REGRA</div><h2>Grátis também <em>conta</em></h2><p>A lei da reforma coloca <b>brindes e bonificações</b> entre as operações com IBS e CBS.</p><p>Mas a bonificação <b>fica de fora</b> se cumprir duas condições:</p><div class=box><b>1.</b> Está no documento fiscal.<br><b>2.</b> Não depende de um evento posterior.</div>",'3/6',src=F),
pg('miolo',"<div class=k>PISTA 2: OS SUSPEITOS</div><h2>Quem é quem</h2><div class=cols style='margin-top:0'><div class='col a'><div class=l>Creme: bonificação</div><div class=i>A loja vende esse produto</div><div class=i>A unidade a mais entra no lugar de um desconto</div><div class=i><b style='color:inherit'>Na nota: sem IBS e CBS</b></div></div><div class='col b'><div class=l>Nécessaire: brinde</div><div class=i>A loja não vende esse item</div><div class=i>Vai grátis ao consumidor, para promover a marca</div><div class=i><b style='color:inherit'>Tem IBS e CBS</b></div></div></div>",'4/6',src=F),
pg('miolo',"<div class=k>A SOLUÇÃO</div><h2>O ERP precisa ter</h2><ul>"+li("Brinde e bonificação com <b>regras fiscais separadas</b>")+li("A unidade grátis do leve 3, pague 2 <b>na mesma nota</b> da venda")+li("Brinde com <b>cadastro e estoque</b>, não só jogado na caixa")+li("Prêmio que depende de compra futura <b>marcado para análise</b>")+"</ul>",'5/6'),
pg('fim',"<h1 style='font-size:78px;margin-top:100px'>O preço é zero.<br>O motivo <em>decide.</em></h1><p><b>Salve</b> para a próxima promoção e <b>mande</b> para quem monta as campanhas da loja.</p>",'6/6',stamp='SOLUCIONADO',src='Regulamentação em andamento. Valide sempre com o seu contador.'),
]
asyncio.run(e.render(S,sys.argv[1]))
