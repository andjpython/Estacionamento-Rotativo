from pathlib import Path
import re, base64, html, json, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
items=[
('Casos de uso','Quem faz o quê','O morador consulta. O porteiro opera. O supervisor autoriza exceções e pode assumir o turno com a própria credencial. O Master administra perfis. A competência para multas e envio externo ainda precisa de validação.'),
('Classes','Regras e responsabilidades','O vínculo residencial identifica a unidade no momento da entrada. A política avalia elegibilidade e ordem. Acesso temporário e ocupação são registros distintos. Uma visita mantém o vínculo com o anfitrião sem transferir a propriedade do veículo.'),
('Sequência','Uma passagem, uma decisão','O registro da passagem antecede a identificação. A confirmação deve ser idempotente, ou seja, repetir uma requisição não pode ocupar outra vaga. Se a conexão cair, consultar o resultado pelo identificador antes de tentar novamente.'),
('Atividades','Entrada e saída do morador','Uma vaga por unidade e por CPF. Uma vaga comum disponível pode atender o carro do morador PcD quando a categoria reservada estiver lotada. O sentido inverso exige credencial válida. Repetir a verificação de conversão durante os 15 minutos sem reiniciar o prazo.'),
('Entidades e relações','Modelo lógico proposto','PK identifica a linha, FK aponta para outra entidade e UQ indica unicidade. Um círculo indica participação opcional e o pé de galinha permite vários registros. Preservar os índices de vaga e veículo ativos e controlar a exceção de visita por autorização vinculada.'),
('Componentes','Aplicação Flask modular','A portaria e o portal compartilham as regras do servidor. A gravação do evento e da ocupação deve ocorrer na mesma transação. O verificador deve retomar avisos pendentes sem duplicá-los. A interface com o cadastro oficial permanece em aberto.'),
('Implantação','Acesso pelo celular e pela portaria','Proposta de homologação com Python 3.15.3, Flask 3.1.3 e Waitress 3.0.2. Somente o servidor acessa o SQL. A disponibilidade depende de testes de carga, restauração e comunicação segura. Não há implantação pública nesta etapa.'),
('Câmera e OCR','Piloto e tratamento de exceções','Começar com fotos fictícias via Bluetooth. Medir acerto da placa inteira, tempo de resposta e falsas associações. A placa identifica o cadastro, sem comprovar quem dirige. O piloto não abre o portão. O envio de evidências depende de validação administrativa e legal.')]
def uri(data,mime):
    return 'data:'+mime+';base64,'+base64.b64encode(data).decode()
nav=panels=options=''
readme=['# Arquitetura proposta | Etapa 1.7 · v0.32','','Abrir index.html em um navegador. O painel contém todos os diagramas e fontes. Para editar, alterar os arquivos .puml, gerar novamente com PlantUML 1.2025.4 em SVG e executar gerar.py com Python 3.','']
sources=sorted(root.glob('*.puml'))
assert len(sources)==8
for i,((title,sub,note),p) in enumerate(zip(items,sources),1):
    svg=p.with_suffix('.svg')
    xml=ET.parse(svg)
    texts=' '.join((e.text or '') for e in xml.iter() if e.tag.endswith('}text'))
    assert 'Syntax Error' not in texts and len(texts)>100
    if i==1:
        assert set(re.findall(r'CU[0-9]{2}',texts))=={f'CU{n:02}' for n in range(1,30)}
    img=uri(svg.read_bytes(),'image/svg+xml')
    code=uri(p.read_bytes(),'text/plain')
    nav+=f'<button onclick="show({i})">{i:02} &nbsp; {title}</button>'
    panels+=f'<article id="d{i}"><small>DIAGRAMA {i:02} / 08</small><h1>{sub}</h1><p>{note}</p><div class="box"><img alt="{title}" src="{img}"></div><footer><a href="{code}" download="{p.name}">Editar em PlantUML ↓</a><a href="{img}" download="{svg.name}">Salvar SVG ↓</a></footer></article>'
    readme.extend([f'## {i:02} · {title}',note,'',f'[Vetor]({svg.name}) · [Fonte]({p.name})',''])
cu=(root.parent/'casos-de-uso.md')
if cu.exists():
    rows=[line.split('|')[1:4] for line in cu.read_text(encoding='utf-8-sig').splitlines() if re.match(r'^\| CU\d\d ',line)]
    assert len(rows)==29
    (root/'catalogo.txt').write_text('\n'.join(' | '.join(v.strip() for v in row) for row in rows),encoding='utf8')
for row in (root/'catalogo.txt').read_text(encoding='utf8').splitlines():
    options+='<li>'+html.escape(row)+'</li>'
assert options.count('<li>')==29
page="""<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Estacionamento Rotativo · Arquitetura</title><style>
*{box-sizing:border-box}body{margin:0;background:#f2f6f8;color:#102f45;font:16px/1.5 'Segoe UI',Arial,sans-serif}aside{position:fixed;inset:0 auto 0 0;width:254px;background:#102f45;color:#fff;padding:26px 16px;overflow:auto}header{font-size:21px;font-weight:650;margin:8px 9px 30px}small{color:#00756b;font-weight:bold;letter-spacing:1.7px;font-size:12px}aside small{color:#8ee4d6}button,input{font:inherit;padding:10px 12px;border:0;border-radius:6px}button{cursor:pointer;background:#dae7ee;color:#10334b}aside button{width:100%;text-align:left;background:none;color:white;margin-bottom:4px}button:hover,button.active{background:#0f746d;color:white}main{margin-left:254px;padding:22px 4vw;max-width:1450px}h1{font-size:clamp(25px,3vw,36px);line-height:1.18;margin:6px 0}p{max-width:920px;margin:12px 0 20px}article{display:none}article.on{display:block}.box{background:white;border:1px solid #dae3ea;overflow:auto;max-height:68vh;border-radius:12px}img{display:block;width:100%;height:auto;margin:auto}footer,.tools{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:12px 0}a{color:#076961;font-weight:600}li{padding:12px;border-bottom:1px solid #c8d6db}input{width:100%;border:1px solid #89a7b4}details{margin:18px 0}summary{cursor:pointer;font-weight:bold}ul{padding:0;list-style:none}
@media(max-width:780px){aside{position:static;width:100%;padding:12px}header{margin:0 0 8px}nav{display:flex;overflow:auto}aside button{white-space:nowrap;width:auto}main{margin:0;padding:14px}}
@media print{aside,.tools,footer,details{display:none}main{margin:0;padding:0}article{display:block;break-after:page}.box{overflow:visible;max-height:none}img{width:100%!important;max-height:73vh;object-fit:contain}p{font-size:12px}}
</style><aside><header><small>FASE 1 · VERSÃO 0.32</small><br>Estacionamento<br>Rotativo</header><nav>"""+nav+"""</nav></aside><main><div class="tools"><button onclick="zoom(-25)" aria-label="Reduzir">−</button><button onclick="zoom(25)" aria-label="Ampliar">+</button><button onclick="zoom(0)" id="scale">100%</button><button onclick="window.print()">Imprimir os oito</button></div><details><summary>Consultar os 29 casos de uso</summary><input type="search" placeholder="Buscar por código ou palavra" oninput="filterRows(this.value)"><ul>"""+options+"""</ul></details>"""+panels+"""</main><script>
let size=100;function show(n){document.querySelectorAll('article').forEach((el,i)=>el.classList.toggle('on',i===n-1));document.querySelectorAll('nav button').forEach((el,i)=>el.classList.toggle('active',i===n-1));document.querySelector('details').open=false;zoom(0);document.querySelector('.on .box').scrollTo(0,0)}
function zoom(v){size=v?Math.min(350,Math.max(50,size+v)):100;document.querySelector('.on img').style.width=size+'%';document.getElementById('scale').textContent=size+'%'}
function filterRows(v){document.querySelectorAll('li').forEach(el=>el.hidden=!el.textContent.toLowerCase().includes(v.toLowerCase()))}show(1)
</script></html>"""
(root/'index.html').write_text(page,encoding='utf8')
(root/'README.md').write_text('\n'.join(readme),encoding='utf8')
print('8 SVG e fontes, 29 casos verificados')
