import json

from django.test import TestCase

from .models import Serie


def criar(titulo, avaliacao, ano=2010):
    return Serie.objects.create(
        titulo=titulo, plataforma="Netflix", ano=ano, avaliacao=avaliacao
    )


class ResumoTests(TestCase):
    def test_colecao_vazia(self):
        dados = self.client.get("/api/series/resumo/").json()
        self.assertEqual(dados["total"], 0)

    def test_media_com_todas_notas_10(self):
        for i in range(9):
            criar(f"Serie {i}", 10)
        dados = self.client.get("/api/series/resumo/").json()
        self.assertEqual(dados["total"], 9)
        self.assertEqual(dados["media_avaliacao"], 10)

    def test_media_com_duas_casas(self):
        criar("A", 8.1)
        criar("B", 9.2)
        criar("C", 7.8)
        dados = self.client.get("/api/series/resumo/").json()
        self.assertEqual(dados["media_avaliacao"], 8.37)

    def test_melhor_nao_e_sempre_a_primeira(self):
        criar("The Walking Dead", 8.1)
        criar("Breaking Bad", 9.5)
        criar("Dark", 8.7)
        dados = self.client.get("/api/series/resumo/").json()
        self.assertEqual(dados["melhor"], "Breaking Bad")

    def test_empate_fica_com_a_primeira(self):
        criar("A", 9)
        criar("B", 9)
        dados = self.client.get("/api/series/resumo/").json()
        self.assertEqual(dados["melhor"], "A")


class CadastroTests(TestCase):
    def post(self, corpo):
        return self.client.post(
            "/api/series/", json.dumps(corpo), content_type="application/json"
        )

    def valido(self, **mudancas):
        corpo = {"titulo": "Dark", "plataforma": "Netflix", "ano": 2017, "avaliacao": 8.7}
        corpo.update(mudancas)
        return corpo

    def test_cadastro_ok_devolve_201_e_id(self):
        r = self.post(self.valido())
        self.assertEqual(r.status_code, 201)
        self.assertIn("id", r.json())
        self.assertEqual(Serie.objects.count(), 1)

    def test_avaliacao_fora_do_limite(self):
        for nota in (-0.1, 10.1, 100):
            r = self.post(self.valido(avaliacao=nota))
            self.assertEqual(r.status_code, 400)
            self.assertIn("erro", r.json())
        self.assertEqual(Serie.objects.count(), 0)

    def test_ano_fora_do_limite(self):
        for ano in (1899, 2027, 1850):
            r = self.post(self.valido(ano=ano))
            self.assertEqual(r.status_code, 400)
            self.assertIn("erro", r.json())
        self.assertEqual(Serie.objects.count(), 0)

    def test_limites_aceitos(self):
        self.assertEqual(self.post(self.valido(ano=1900, avaliacao=0)).status_code, 201)
        self.assertEqual(self.post(self.valido(ano=2026, avaliacao=10)).status_code, 201)

    def test_tipos_errados_nao_quebram(self):
        for corpo in (
            self.valido(avaliacao="dez"),
            self.valido(ano="2017"),
            self.valido(ano=2017.5),
            self.valido(titulo=123),
        ):
            self.assertEqual(self.post(corpo).status_code, 400)

    def test_campo_faltando_e_json_invalido(self):
        self.assertEqual(self.post({"titulo": "X"}).status_code, 400)
        r = self.client.post("/api/series/", "isso não é json", content_type="application/json")
        self.assertEqual(r.status_code, 400)

    def test_listar(self):
        criar("A", 5)
        r = self.client.get("/api/series/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.json()), 1)
