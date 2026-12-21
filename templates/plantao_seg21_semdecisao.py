import sys,asyncio,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import estilos as e
S=[e.page('bloco','capa',"""<h1 style='font-size:128px'>Sem decisão. Vale <em>1º de janeiro.</em></h1><div class=bar></div>
<p>Até as 14h de hoje, o STF não decidiu sobre o acordo que levaria a CBS, o IBS e o Imposto Seletivo para 1º&nbsp;de março.</p>
<p>Enquanto isso, <b>o calendário original continua de pé.</b></p>""",'21.12.2026 · 14H',top='PLANTÃO · REFORMA',
 src='Regulamentação em andamento. Valide sempre com o seu contador.',footr='SALVE E COMPARTILHE')]
asyncio.run(e.render(S,sys.argv[1]))
