import sys,asyncio,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import estilos as e
T='E-COMMERCE NA PRÁTICA'
X='h1{line-height:1.16}h2{line-height:1.14}'
def pg(kind,body,n,**k): return e.page('ficha',kind,body,n,top=T,extra_css=X,**k)
def ul(*t): return '<ul>'+''.join(f"<li><span class=c></span><span>{x}</span></li>" for x in t)+'</ul>'
def ol(*t): return '<ol>'+''.join(f"<li><span class=n>{i}</span><span>{x}</span></li>" for i,x in enumerate(t,1))+'</ol>'
S=[
pg('capa',"<div class=k>REVISÃO DE ACESSOS</div><h1>O ano vira. Quem ainda tem a <em>chave</em> da sua loja?</h1><p>Gente que saiu, agência antiga e integração esquecida podem continuar <b>entrando no sistema</b>.</p>",'1/6'),
pg('miolo',"<div class=k>O CASO</div><h2>A senha que todos usam</h2><p>Um exemplo comum: a loja tem <b>um só usuário</b> no marketplace, usado por cinco pessoas.</p><p>Uma delas saiu em outubro. Ninguém trocou a senha.</p><div class=box>Se um preço mudar hoje à noite, <b>não dá para saber quem mudou</b>.</div>",'2/6'),
pg('miolo',"<div class=k>ONDE OLHAR</div><h2>Cinco portas <em>abertas</em></h2>"+ul("<b>Marketplaces:</b> usuários e aplicativos autorizados","<b>ERP:</b> usuários ativos e permissões","<b>Integração:</b> chaves e contas de serviço","<b>Loja própria:</b> administradores e plugins","<b>E-mail:</b> quem recebe o código de acesso"),'3/6'),
pg('miolo',"<div class=k>CUIDADO</div><h2>Não corte tudo de uma vez</h2><p>A integração pode estar ligada ao <b>usuário de alguém que saiu</b>. Se você bloquear sem olhar, ela pode parar.</p><div class=cols><div class='col a'><div class=l>Pessoa</div><div class=i>Usuário com nome</div><div class=i>Bloqueia ao sair</div></div><div class='col b'><div class=l>Integração</div><div class=i>Usuário próprio</div><div class=i>Troca com teste</div></div></div>",'4/6'),
pg('miolo',"<div class=k>PASSO A PASSO</div><h2>A revisão de janeiro</h2>"+ol("Liste <b>todos os acessos</b>, sistema por sistema.","Marque <b>dono e motivo</b> de cada um.","Veja o que <b>depende</b> dele antes de bloquear.","Bloqueie, teste um <b>pedido completo</b> e siga.","Ligue a <b>verificação em duas etapas</b>."),'5/6'),
pg('fim',"<div class=k>PARA GUARDAR</div><h1>Acesso sem dono é <em>porta aberta</em>.</h1><p style='margin-top:34px'><b>Salve</b> para a primeira semana de janeiro e <b>mande</b> para quem cuida dos sistemas da loja.</p><p>Quando foi a última revisão aí?</p>",'6/6',footr='siga para ver mais'),
]
asyncio.run(e.render(S,sys.argv[1]))
