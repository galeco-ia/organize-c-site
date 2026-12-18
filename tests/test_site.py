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
    assert page.locator('a[href^="https://wa.me/5521981943536"]').count() >= 2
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
