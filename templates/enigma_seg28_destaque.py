"""Enigma da Reforma nº 2: CBS e IBS na nota em janeiro, cobrança só em março. Rodar da raiz do repositório."""
import asyncio,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import estilos as e
T='ENIGMA DA REFORMA Nº 2'
C='h1{font-size:104px;line-height:1.14}h2{line-height:1.28}.stamp{top:172px}.miolo{background-image:repeating-linear-gradient(transparent 0 59px,#ebe3d3 59px 61px)}.miolo p,.miolo .box{font-size:39px}.miolo ul li{font-size:37px}.col .i{font-size:33px}'
F='Base: comunicado conjunto da Receita Federal e do Comitê Gestor do IBS, 23/12/2026.'
def pg(k,b,n,**a): return e.page('caso',k,b,n,top=T,extra_css=C,**a)
def li(t): return f"<li><span class=c></span><span>{t}</span></li>"
S=[
pg('capa',"<h1 style='margin-top:150px'>Está na nota.<br>Ninguém <em>cobrou.</em></h1><div class=pistas><div class=c><b>PISTA A</b>A nota de janeiro mostra CBS e IBS.</div><div class=c><b>PISTA B</b>Não há guia para pagar.</div><div class=c><b>PISTA C</b>Tudo muda em 1º de março.</div></div>",'1/6',stamp='ARQUIVO ABERTO',footr='siga as pistas →'),
pg('miolo',"<div class=k>A CENA</div><h2>Primeira venda de 2027</h2><p>A loja vende um produto de <b>R$&nbsp;1.000</b> em janeiro. A nota sai com <b>R$&nbsp;104 de CBS</b> e <b>R$&nbsp;1 de IBS</b>.</p><p>O financeiro vê os valores e pergunta quando vence.</p><div class=box>A dúvida do caso: se o imposto está na nota, por que ninguém vai cobrar?</div>",'2/6',src='Exemplo simples: base de R$ 1.000, sem redução de alíquota.'),
pg('miolo',"<div class=k>PISTA 1: A REGRA</div><h2>A cobrança mudou. A nota <em>não.</em></h2><p>O acordo homologado no STF levou a cobrança para <b>1º de março de 2027</b>.</p><p>O calendário das notas <b>ficou como estava</b>. O destaque com as alíquotas reais começa em <b>1º de janeiro</b>.</p><div class=box><b>10,4%</b> de CBS e <b>0,1%</b> de IBS, com redução quando o produto tiver direito.</div>",'3/6',src=F),
pg('miolo',"<div class=k>PISTA 2: O CALENDÁRIO</div><h2>Duas fases</h2><div class=cols style='margin-top:0'><div class='col a'><div class=l>Janeiro e fevereiro</div><div class=i>CBS e IBS na nota, como teste</div><div class=i>Sem recolhimento dos dois</div><div class=i>PIS e Cofins seguem valendo</div></div><div class='col b'><div class=l>A partir de 1º de março</div><div class=i>CBS e IBS na nota, para valer</div><div class=i>Começa a cobrança</div><div class=i>A CBS entra no lugar de PIS e Cofins</div></div></div><p style='margin-top:36px'>Só no <b>Simples Nacional</b>? Sem destaque obrigatório até 28/02.</p>",'4/6',src=F),
pg('miolo',"<div class=k>A SOLUÇÃO</div><h2>O ERP precisa ter</h2><ul>"+li("Alíquotas de <b>10,4% e 0,1%</b> prontas para 1º de janeiro")+li("Destaque na nota <b>sem gerar conta a pagar</b> até 28/02")+li("PIS e Cofins <b>ligados</b> até o fim de fevereiro")+li("Virada de março <b>por data</b>, já testada antes")+"</ul>",'5/6'),
pg('fim',"<h1 style='font-size:78px;margin-top:100px'>Janeiro mostra.<br>Março <em>cobra.</em></h1><p><b>Salve</b> para conferir a primeira nota de janeiro e <b>mande</b> para quem cuida do fiscal da loja.</p>",'6/6',stamp='SOLUCIONADO',src='Regulamentação em andamento. Valide sempre com o seu contador.'),
]
asyncio.run(e.render(S,sys.argv[1]))
