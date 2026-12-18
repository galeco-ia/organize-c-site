// Diagnóstico: monta a mensagem e abre o WhatsApp com as respostas. Nada é enviado ao site.
{
  const NUMERO = '5522998579990';

  function montarMensagem(nivel, situacao, contexto) {
    const linhas = [
      'Olá, Organize-c! Fiz o diagnóstico no site.',
      `Por onde quero começar: ${nivel}`,
      `O que mais pesa hoje: ${situacao}`,
    ];
    const extra = (contexto || '').trim();
    if (extra) linhas.push(`Contexto: ${extra}`);
    return linhas.join('\n');
  }

  function linkWhatsApp(msg) {
    return `https://wa.me/${NUMERO}?text=${encodeURIComponent(msg)}`;
  }

  window.OC = { montarMensagem, linkWhatsApp };

  const form = document.getElementById('diag');
  const botao = document.getElementById('diag-enviar');
  const erro = document.getElementById('diag-erro');
  const escolhido = nome => form.querySelector(`input[name="${nome}"]:checked`)?.value;

  function atualizar() {
    const nivel = escolhido('nivel'), situacao = escolhido('situacao');
    if (nivel && situacao) {
      botao.href = linkWhatsApp(montarMensagem(nivel, situacao, document.getElementById('diag-ctx').value));
      erro.hidden = true;
      return true;
    }
    botao.href = `https://wa.me/${NUMERO}`;
    return false;
  }

  form.addEventListener('input', atualizar);
  form.addEventListener('submit', e => e.preventDefault());
  botao.addEventListener('click', e => {
    if (!atualizar()) {
      e.preventDefault();
      erro.textContent = 'Escolha uma opção em cada pergunta.';
      erro.hidden = false;
    }
  });
}
