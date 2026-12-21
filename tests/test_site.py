import re
from urllib.parse import unquote

IDS = ["inicio", "servicos", "diagnostico", "como-funciona", "sobre", "conversa", "clientes"]


def test_carrega_sem_erros(page_at):
    for w in (1280, 390):
        page = page_at(w)
        assert page.errors == []


def test_ids_de_secao(page_at):
    page = page_at(1280)
    for i in IDS:
        assert page.locator(f"#{i}").count() == 1, i


def test_meta_seo(page_at):
    page = page_at(1280)
    assert page.locator('link[rel=canonical][href="https://organizec.com/"]').count() == 1
    assert page.locator('meta[property="og:image"][content="https://organizec.com/og-image.png"]').count() == 1
    assert "Organize-c" in page.title()


def test_sem_rolagem_horizontal(page_at):
    page = page_at(360)
    h = page.evaluate("document.documentElement.scrollHeight")
    for y in range(0, h, 400):
        page.evaluate(f"scrollTo(0,{y})")
        page.wait_for_timeout(30)
        assert page.evaluate("document.documentElement.scrollWidth") <= 360, y


def test_links_contato(page_at):
    page = page_at(1280)
    assert page.locator('a[href^="https://wa.me/5522998579990"]').count() >= 2
    assert page.locator('a[href^="mailto:contato@organizec.com"]').count() >= 1


def test_titulo_e_estilo_novos(page_at):
    page = page_at(1280)
    assert page.title() == "Organize-c | Sua empresa em ordem"
    assert page.locator('link[rel=stylesheet][href="css/site.css"]').count() == 1
    assert page.locator("header.topo nav a[href='#servicos']").count() == 1


def _visivel(page, sel):
    return page.evaluate(
        """s=>[...document.querySelectorAll(s)].map(e=>{const c=getComputedStyle(e),r=e.getBoundingClientRect();
        let o=1,n=e;while(n&&n.nodeType===1){o*=+getComputedStyle(n).opacity;n=n.parentElement}
        return c.visibility!=='hidden'&&c.display!=='none'&&r.width>0&&r.height>0&&o>0.95})""",
        sel,
    )


def _fim_da_abertura(page):
    page.evaluate("""()=>{const s=document.getElementById('inicio');
      scrollTo(0,s.offsetTop+s.offsetHeight-innerHeight-2)}""")
    page.wait_for_timeout(700)


def test_abertura_termina_organizada(page_at):
    for w in (1280, 390):
        page = page_at(w)
        _fim_da_abertura(page)
        assert _visivel(page, "#h-ordem") == [True], w
        assert _visivel(page, "#mesa .t") == [True] * 6, w


def test_abertura_comeca_baguncada(page_at):
    page = page_at(1280)
    assert _visivel(page, "#h-bagunca") == [True]
    assert _visivel(page, "#mesa .m") == [True] * 6


def test_movimento_reduzido(page_at):
    page = page_at(390, reduced=True)
    assert _visivel(page, "#h-ordem") == [True]
    assert _visivel(page, "#mesa .t") == [True] * 6


def test_sem_js(page_at):
    page = page_at(390, js=False)
    assert _visivel(page, "#mesa .t") == [True] * 6
    assert _visivel(page, "#h-ordem") == [True]


def test_ancora_direta(page_at):
    page = page_at(390, "/#diagnostico")
    page.wait_for_timeout(500)
    top = page.evaluate("document.getElementById('diagnostico').getBoundingClientRect().top")
    assert 0 <= top <= 120, top


def test_dois_niveis(page_at):
    page = page_at(1280)
    assert page.locator("#servicos h3").all_inner_texts() == ["Financeiro em dia", "Assessoria completa"]


def test_passos(page_at):
    page = page_at(1280)
    nomes = page.locator("#como-funciona ol > li h3").all_inner_texts()
    assert [re.sub(r"^\d+\.\s*", "", n) for n in nomes] == ["Diagnóstico", "Implantação", "Acompanhamento"]


def test_fotos_carregam(page_at):
    page = page_at(1280)
    page.locator("#sobre").scroll_into_view_if_needed()
    page.wait_for_timeout(600)
    imgs = page.locator("#sobre img")
    assert imgs.count() == 2
    alts = [imgs.nth(i).get_attribute("alt") for i in range(2)]
    assert any("Gabriel Corrêa" in a for a in alts) and any("Adriana Corrêa" in a for a in alts)
    for i in range(2):
        el = imgs.nth(i)
        assert el.get_attribute("width") and el.get_attribute("height")
        assert el.evaluate("e=>e.complete && e.naturalWidth>0")


def test_quem_somos_texto(page_at):
    page = page_at(1280)
    txt = page.locator("#sobre").inner_text()
    assert page.locator("#sobre h2").inner_text() == "Quem somos"
    assert "A Organize-c nasceu dentro de um restaurante." in txt
    assert "Somos donos de empresa também" not in txt
    assert "Mané" not in txt and "Sócia, operações" in txt
    assert "Toshiba" in txt and "HP" in txt
    assert "experiência internacional" in txt and "Buenos Aires" not in txt
    assert "olhar de quem também é dono" not in txt
    assert "Petrobras" not in txt


def _texto_wa(href):
    assert href.startswith("https://wa.me/5522998579990?text="), href
    return unquote(href.split("?text=", 1)[1])


def test_diagnostico_abre_whatsapp(page_at):
    page = page_at(1280, "/#diagnostico")
    page.get_by_label("Financeiro em dia", exact=True).check()
    page.get_by_label("Documentos e informações estão espalhados").check()
    with page.expect_popup() as pop:
        page.locator("#diag-enviar").click()
    txt = _texto_wa(pop.value.url)
    assert "Financeiro em dia" in txt
    assert "Documentos e informações estão espalhados" in txt


def test_diagnostico_exige_escolhas(page_at):
    page = page_at(1280, "/#diagnostico")
    popups = []
    page.on("popup", lambda p: popups.append(p))
    page.locator("#diag-enviar").click()
    page.wait_for_timeout(300)
    assert popups == []
    assert page.locator("#diag-erro").inner_text() == "Escolha uma opção em cada pergunta."
    assert page.locator("#diag-erro").is_visible()


def test_diagnostico_codifica_texto(page_at):
    page = page_at(390, "/#diagnostico")
    msg = page.evaluate(
        "OC.montarMensagem('Assessoria completa','A empresa está crescendo','Faturamento & caixa?\\nMuito confuso')"
    )
    url = page.evaluate("m=>OC.linkWhatsApp(m)", msg)
    txt = _texto_wa(url)
    assert "Faturamento & caixa?\nMuito confuso" in txt
    assert "Assessoria completa" in txt and "A empresa está crescendo" in txt


def test_conversa_final(page_at):
    page = page_at(1280)
    sec = page.locator("#conversa")
    assert "Sua empresa em ordem. Vamos conversar?" in sec.inner_text().replace("\n", " ")
    assert sec.locator('a[href^="https://wa.me/5522998579990"]').count() == 1
    assert "contato@organizec.com" in sec.inner_text()


def test_lista_legivel_em_tela_baixa(page_at):
    for w, h in ((375, 548), (667, 375), (360, 480)):
        page = page_at(w, height=h)
        _fim_da_abertura(page)
        alturas = page.evaluate("[...document.querySelectorAll('#mesa .t')].map(e=>e.getBoundingClientRect().height)")
        assert min(alturas) >= 38, (w, h, alturas)
        assert _visivel(page, "#mesa .t") == [True] * 6, (w, h)


def test_botoes_da_abertura_visiveis_com_foco(page_at):
    page = page_at(390)
    page.locator(".abertura .cta .btn").focus()
    page.wait_for_timeout(600)  # transição de .4s
    assert page.evaluate("+getComputedStyle(document.querySelector('.abertura .cta')).opacity") == 1


def test_contorno_de_foco_contrasta(page_at):
    page = page_at(1280)
    btn = page.locator("#conversa .btn")
    btn.focus()
    page.keyboard.press("Shift+Tab"); page.keyboard.press("Tab")
    cor = btn.evaluate("e=>getComputedStyle(e).outlineColor")
    assert cor == "rgb(14, 31, 71)", cor
    t = page.locator(".topo nav a").first
    t.focus(); page.keyboard.press("Shift+Tab"); page.keyboard.press("Tab")
    assert t.evaluate("e=>getComputedStyle(e).outlineColor") == "rgb(34, 220, 180)"


def test_nao_promete_app(page_at):
    page = page_at(1280)
    assert "pelo celular" not in page.locator("body").inner_text()


def test_whatsapp_novo(page_at):
    page = page_at(1280)
    html = page.content()
    assert "5521981943536" not in html and "98194-3536" not in html
    assert "(22) 99857-9990" in page.locator("footer").inner_text()


def test_logo_oficial(page_at):
    page = page_at(1280)
    assert page.locator(".topo .logo svg .marca-c").count() == 1
    assert page.locator(".topo .logo svg .marca-barras line").count() == 3
