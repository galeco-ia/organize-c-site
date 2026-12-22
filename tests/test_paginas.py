from urllib.parse import unquote
import pytest

PAGINAS = ["/teste/"]


def responder(page, respostas):
    for r in respostas:
        page.get_by_role("button", name=r, exact=True).click()


@pytest.mark.parametrize("path", PAGINAS)
def test_paginas_sem_erro_nem_rolagem_lateral(page_at, path):
    for w in (1280, 360):
        page = page_at(w, path)
        assert page.errors == []
        assert page.locator("h1").count() == 1
        assert page.evaluate("document.documentElement.scrollWidth") <= w


@pytest.mark.parametrize("path", ["/"] + PAGINAS)
def test_links_internos_existem(page_at, path):
    page = page_at(1280, path)
    urls = page.eval_on_selector_all("a[href]", "as=>as.map(a=>a.href).filter(h=>h.startsWith(location.origin))")
    for u in set(urls):
        assert page.request.get(u).ok, u


@pytest.mark.parametrize("sim,nivel", [(0, "No improviso"), (3, "No improviso"), (4, "No caminho"), (6, "No caminho"), (7, "Em ordem"), (8, "Em ordem")])
def test_nota_e_nivel(page_at, sim, nivel):
    page = page_at(390, "/teste/")
    responder(page, ["Sim"] * sim + ["Não"] * (8 - sim))
    t = page.locator(".placar").inner_text()
    assert t.startswith(str(sim)) and nivel in t
    assert page.locator(".comece li").count() == min(3, 8 - sim)


def test_whatsapp_leva_nota_pontos_e_origem(page_at):
    page = page_at(1280, "/teste/?de=instagram")
    responder(page, ["Não", "Não sei"] + ["Sim"] * 6)
    url = page.locator("#teste-zap").get_attribute("href")
    assert url.startswith("https://wa.me/5522998579990?text=")
    txt = unquote(url)
    assert "Minha nota: 6 de 8 (No caminho)" in txt
    assert "conta pessoal misturada com a da empresa; sem calendário de contas a pagar." in txt
    assert "Cheguei por: Instagram" in txt


def test_origem_desconhecida_e_ignorada(page_at):
    for de in ("qualquer", "constructor", ""):
        page = page_at(1280, f"/teste/?de={de}")
        responder(page, ["Sim"] * 8)
        assert "Cheguei" not in unquote(page.locator("#teste-zap").get_attribute("href"))


def test_voltar_troca_a_resposta_e_refazer_zera(page_at):
    page = page_at(1280, "/teste/")
    responder(page, ["Não", "Voltar"])
    assert "Pergunta 1 de 8" in page.locator("#teste-area").inner_text()
    responder(page, ["Sim"] * 8)
    assert page.locator(".placar strong").inner_text() == "8"
    page.get_by_role("button", name="Refazer o teste").click()
    assert "Pergunta 1 de 8" in page.locator("#teste-area").inner_text()


def test_sem_js_oferece_whatsapp(page_at):
    page = page_at(390, "/teste/", js=False)
    assert page.locator("noscript").count() == 1
