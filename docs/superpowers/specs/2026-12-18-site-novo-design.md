# Site novo da Organize-c — design

Data: 2026-12-18 · Repositório: galeco-ia/organize-c-site (GitHub Pages, domínio organizec.com) · Branch de trabalho: `site-novo`

## Intenção e porquê

Substituir o site atual por um novo, do zero, com conceito mais moderno, atrativo e criativo. O site atual (e uma tentativa feita no Claude Duet) foi considerado correto mas genérico, "cara de modelo de SaaS".

O site existe para que um dono de empresa, **de qualquer setor**, se reconheça na bagunça do financeiro e chame a Organize-c para conversar (WhatsApp). A prospecção ativa começa por restaurantes, mas apenas porque os fundadores têm restaurante e conhecem outros donos; o site **não** fala de nenhum setor específico.

A referência de tom e visual é o vídeo de marketing exibido na TV de uma academia parceira (30 s, 1920×1080): fundos chapados em azul-marinho, verde-menta e creme trocando como cortes de cena; tipografia grossa (Montserrat ExtraBold); frases curtas em tom de conversa ("E o financeiro da sua empresa, quem cuida?", "Carregar tudo isso sozinho pesa.", "Deixe esse peso com a gente.", "Sua empresa em ordem. Vamos conversar?"); tarefas desenhadas como pílulas azul-marinho que viram verde com check.

## Objetivos

- Conceito escolhido pelo Gabriel: **B — "Da bagunça à ordem"** (esboço aprovado: artefato "Organize-c esboços A e B").
- Abertura memorável: papéis soltos que todo dono de empresa reconhece (boleto, extrato, nota fiscal, mensagem de WhatsApp, comprovante de maquininha, planilha "caixa_dez_FINAL(2).xlsx") espalhados e inclinados; conforme a pessoa rola, cada um vira uma linha organizada azul-marinho com check verde; o título passa de "Boleto, extrato, nota, mensagem. Tudo solto." para "Sua empresa em ordem." — mesma frase de fechamento do vídeo, amarrando site e campanha.
- Visual e voz do vídeo: paleta navy/mint/creme, Montserrat grossa, frases curtas, perguntas diretas.
- Levar o visitante a conversar pelo WhatsApp.

## Não-objetivos

- Cursos / organização pessoal (ficam para depois).
- Falar de um setor específico (restaurantes) ou de sistemas específicos de restaurante.
- Área do cliente, login, app ou plataforma própria (em construção em outro repositório; não anunciar como pronta).
- Preços.

## Anti-objetivos (seria fracasso mesmo funcionando)

- Parecer template de SaaS: grade de cartões idênticos, sombras cinzas, rótulos em caixa alta acima de cada título, numeração decorativa.
- Depoimentos, números de clientes ou resultados inventados.
- Animação pesada que trave no celular ou esconda o conteúdo de quem não rola / usa movimento reduzido.

## Restrições

- Hospedagem: GitHub Pages servindo a raiz da branch `main`, com `CNAME` = organizec.com e `.nojekyll`. Site estático, sem build.
- Manter os arquivos existentes: `CNAME`, `.nojekyll`, `favicon.ico`, `favicon-32.png`, `apple-touch-icon.png`, `organize-c-mark.png` (marca), `og-image.png`, `robots.txt`, `sitemap.xml`.
- Manter metadados de SEO/compartilhamento do site atual (canonical, Open Graph, twitter card), atualizando título/descrição ao novo texto.
- Contatos reais: WhatsApp comercial `wa.me/5522998579990` ((22) 99857-9990; o número antigo era pessoal); e-mail contato@organizec.com.
- Português do Brasil.
- Funcionar bem no celular (a maior parte do público vai chegar pelo celular, inclusive via QR code do vídeo).
- Publicar na `main` (= ir ao ar) só com o "pode publicar" do Gabriel.

## Abordagens consideradas

**Conceito visual** (decidido pelo Gabriel após ver esboço de A e B):
- A — "Tira esse peso": continua a metáfora do vídeo (tarefas empilhadas como peso numa plataforma, depois aliviadas). Forte reconhecimento para quem viu o vídeo, mas metáfora "de academia" para quem não viu.
- **B — "Da bagunça à ordem" (escolhido)**: universal para qualquer setor, explica o serviço sem texto, conversa com o nome da marca e com o fechamento do vídeo.
- C — Tipografia em cenas, sem metáfora animada: mais leve, menos impacto.

**Como construir** (decisão do Claude; Gabriel deixou a escolha):
- **HTML/CSS/JS estático à mão, reescrevendo o `index.html` no próprio repositório (escolhido)**: zero dependências, rápido, combina com o GitHub Pages atual, editável no VS Code.
- Framework (Astro/Next) com build: desnecessário para uma página só e adiciona etapa de build ao Pages.
- Construtor visual (Wix/WordPress): o site não está em nenhum; descartado.

**Organização dos serviços** (decidido pelo Gabriel): **dois níveis** em vez das três frentes do site atual.
- Três frentes (BPO financeiro / processos / organização empresarial): mostra amplitude, mas o visitante não sabe por onde começar.
- **Dois níveis (escolhido)**: mais fácil de entender; processos e organização entram dentro da assessoria.

## Decisões do Gabriel

- Conceito B.
- Público: empresas de qualquer setor.
- Dois níveis de serviço:
  1. **Financeiro (básico)**: contas a pagar e a receber, conciliação; o cliente envia a documentação.
  2. **Assessoria (completa, mais cara)**: tudo do básico + interface com a contabilidade, fechamento da folha, e organização de processos / gestão.
- Estrutura proposta e aprovada ("excelentes ideias"): abertura animada → serviços em dois níveis → como começa (3 passos) → "quem somos" contando que os fundadores também são donos de empresa (no lugar de depoimentos) → chamada final para o WhatsApp.
- Construir do zero (não reaproveitar layout do site atual nem da versão do Duet).
- Trabalho no GitHub com prévia antes de ir ao ar.

## Decisões do Claude (o Gabriel pode corrigir)

- Manter do site atual o **diagnóstico inicial**: duas perguntas de múltipla escolha + campo opcional que abrem o WhatsApp com a mensagem pronta, sem guardar nada no site. Posição: logo após os serviços (ou junto da chamada final). Perguntas reescritas para os dois níveis + situação atual.
- Nomes provisórios dos níveis: "Financeiro em dia" e "Assessoria completa" (curtos, na voz do vídeo).
- "Como começa" em 3 passos reais: Conversa → Organização (conectar bancos e sistemas, montar a rotina) → Rotina (dia conferido, mês fechado).
- "Quem somos": texto curto em primeira pessoa do plural sobre terem sido donos de empresa e sentido a bagunça na pele; sem fotos até o Gabriel enviar.
- Movimento reduzido (`prefers-reduced-motion`) e leitores de tela: mostrar o estado final organizado, com o mesmo texto, sem depender da rolagem.
- Prévia: publicar a página como artefato do Claude para o Gabriel ver no computador e no celular antes do merge.

## "Quem somos" — fatos aprovados pelo Gabriel

Pode citar os dois pelo nome, com foto (fotos enviadas: Gabriel em P&B fundo escuro; Adriana colorida fundo claro). Fonte: currículos enviados em 2026-12-18. Usar só os fatos abaixo; nada de telefone, endereço ou e-mail pessoal.

- **Gabriel Corrêa** — comercial, marketing e tecnologia da Organize-c. Empreendedor desde 2014: fundou e geriu empresas de serviços industriais e tecnologia (Rope Tech 2014–2021, sócio da Net Trends 2021–2024, Akanto Offshore 2024–2026), na linha de frente de operação, compras, documentação e relacionamento com clientes; sócio de um restaurante. Cursa Administração.
- **Adriana Corrêa** — operação da Organize-c. Mais de 20 anos em operações e melhoria de processos; Gerente Geral de Compras (All Nations), Country Sales Manager (Toshiba), passagens por HP e EDS, cinco anos em Buenos Aires. Bacharel em Administração, pós-graduada em Gestão Estratégica e Qualidade. De 2022 a 2025 empreendeu num restaurante.
- Pode contar que a experiência de dono vem também de um restaurante (sem citar o nome, pedido do Gabriel em 2026-12-20), desde que o texto deixe claro que a Organize-c atende qualquer setor.

Rascunho proposto pelo Claude:
> **Somos donos de empresa também.** A Organize-c nasceu de quem viveu a bagunça do outro lado do balcão. Tocando nossas próprias empresas — de serviços industriais a um restaurante, o Mané — a gente sentiu na pele o que é fechar o mês com boleto, extrato e maquininha espalhados pela mesa. Hoje levamos esse método para empresas de qualquer ramo.

Decisões do Claude: tratar as duas fotos no mesmo estilo (preto e branco, recorte quadrado, fundo do site) para ficarem coerentes; não listar clientes das empresas anteriores do Gabriel (marcas de terceiros); citar as empresas em que a Adriana trabalhou (Toshiba, HP) como credencial.

## Endereços preservados

O QR code do vídeo aponta para https://organizec.com (raiz). Manter os ids de seção do site atual quando a seção existir no novo (#inicio, #sobre, #servicos, #diagnostico, #como-funciona, #conversa) para não quebrar links já divulgados; #clientes pode apontar para a seção mais próxima.

## Deixado ao construtor

- Copy final de cada seção (dentro da voz acima; nada de números ou depoimentos inventados).
- Detalhes da animação de rolagem (tempo, curvas, quantidade exata de papéis), responsividade, tamanhos.
- Navegação do topo (curta: Serviços, Como começa, Quem somos, WhatsApp).
- Atualizar `sitemap.xml` (lastmod) se fizer sentido.
- Nova `og-image.png` no estilo novo: opcional.
