// Teste do Financeiro: 8 perguntas, nota na hora e mensagem pronta para o WhatsApp. Nada é guardado nem enviado ao site.
{
  const NUMERO = '5522998579990';
  const PERGUNTAS = [
    { p: 'A conta da empresa é separada da sua conta pessoal?', faca: 'Separar a conta pessoal da conta da empresa', falta: 'conta pessoal misturada com a da empresa' },
    { p: 'Você sabe quanto tem a pagar nos próximos 7 dias?', faca: 'Montar um calendário de contas a pagar', falta: 'sem calendário de contas a pagar' },
    { p: 'O extrato do banco é conferido toda semana?', faca: 'Conferir o banco pelo menos uma vez por semana', falta: 'banco sem conferência semanal' },
    { p: 'Você confere se o que vendeu caiu na conta com o valor certo?', faca: 'Comparar as vendas com o que entrou no banco', falta: 'vendas sem conferência com o banco' },
    { p: 'Você sabe se a empresa deu lucro no mês passado?', faca: 'Fechar o mês com um resultado simples', falta: 'sem resultado do mês' },
    { p: 'Notas e comprovantes ficam todos num só lugar?', faca: 'Escolher um único lugar para guardar documentos', falta: 'documentos espalhados' },
    { p: 'Você retira um valor fixo por mês para você?', faca: 'Definir um valor fixo de retirada por mês', falta: 'retirada sem valor fixo' },
    { p: 'Se você parar por uma semana, as contas são pagas em dia?', faca: 'Criar uma rotina que não dependa só de você', falta: 'financeiro depende só do dono' },
  ];
  // ?de=... no link diz de onde a pessoa veio; só valores desta lista entram na mensagem
  const ORIGENS = { instagram: 'Instagram', blog: 'blog', academia: 'TV da academia', associacao: 'associação', google: 'Google' };

  function avaliar(respostas) {
    const nota = respostas.filter(r => r === 'Sim').length;
    const faltas = PERGUNTAS.filter((_, k) => respostas[k] !== 'Sim');
    const nivel = nota <= 3 ? 'No improviso' : nota <= 6 ? 'No caminho' : 'Em ordem';
    return { nota, nivel, faltas };
  }

  function montarMensagem({ nota, nivel, faltas }, de) {
    const linhas = ['Olá, Organize-c! Fiz o Teste do Financeiro.', `Minha nota: ${nota} de 8 (${nivel})`];
    if (faltas.length) linhas.push(`O que precisa de atenção: ${faltas.map(f => f.falta).join('; ')}.`);
    if (Object.hasOwn(ORIGENS, de || '')) linhas.push(`Cheguei por: ${ORIGENS[de]}`);
    return linhas.join('\n');
  }

  window.OCTeste = { avaliar, montarMensagem };

  const area = document.getElementById('teste-area');
  const respostas = [];
  let i = 0;

  function el(tag, classe, texto) {
    const e = document.createElement(tag);
    if (classe) e.className = classe;
    if (texto) e.textContent = texto;
    return e;
  }
  function botao(classe, texto, acao) {
    const b = el('button', classe, texto);
    b.type = 'button';
    b.addEventListener('click', acao);
    return b;
  }

  function mostrarPergunta(focar) {
    const anda = el('div', 'anda');
    anda.append(el('span', '', `Pergunta ${i + 1} de 8`));
    if (i) anda.append(botao('volta', 'Voltar', () => { i--; mostrarPergunta(true); }));
    const pontos = el('div', 'pontos');
    pontos.setAttribute('aria-hidden', 'true');
    PERGUNTAS.forEach((_, k) => pontos.append(el('i', k < i ? 'feito' : k === i ? 'agora' : '')));
    const titulo = el('h2', 'pergunta', PERGUNTAS[i].p);
    titulo.tabIndex = -1;
    const resp = el('div', 'resp');
    for (const r of ['Sim', 'Não', 'Não sei']) {
      resp.append(botao('', r, () => {
        respostas[i] = r;
        i++;
        i < 8 ? mostrarPergunta(true) : mostrarResultado();
      }));
    }
    area.replaceChildren(anda, pontos, titulo, resp);
    if (focar) titulo.focus({ preventScroll: true });
  }

  function mostrarResultado() {
    const r = avaliar(respostas);
    const placar = el('h2', 'placar');
    placar.tabIndex = -1;
    const lado = el('span', '', ' de 8 no seu financeiro ');
    lado.prepend(el('b', '', r.nivel));
    placar.append(el('strong', '', String(r.nota)), lado);
    area.replaceChildren(placar);
    if (r.faltas.length) {
      area.append(el('h3', '', r.faltas.length === 1 ? 'Falta só isto:' : 'Comece por aqui:'));
      const lista = el('ol', 'comece');
      r.faltas.slice(0, 3).forEach(f => lista.append(el('li', '', f.faca)));
      area.append(lista);
    } else {
      area.append(el('p', 'sub', 'O básico está em dia. O próximo passo é usar esses números para decidir melhor.'));
    }
    const zap = el('a', 'btn dark', r.faltas.length ? 'Quero ajuda para organizar isso' : 'Quero conversar sobre o próximo passo');
    zap.id = 'teste-zap';
    zap.target = '_blank';
    zap.rel = 'noopener';
    zap.href = `https://wa.me/${NUMERO}?text=${encodeURIComponent(montarMensagem(r, new URLSearchParams(location.search).get('de')))}`;
    area.append(zap,
      el('p', 'aviso', 'O WhatsApp abre com a sua nota preenchida. O site não guarda suas respostas.'),
      botao('volta', 'Refazer o teste', () => { i = 0; respostas.length = 0; mostrarPergunta(true); }));
    placar.focus({ preventScroll: true });
    const topo = area.getBoundingClientRect().top;
    if (topo < 0) area.scrollIntoView();
  }

  mostrarPergunta(false);
}
