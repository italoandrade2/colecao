import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Serie


def erro(mensagem):
    return JsonResponse({"erro": mensagem}, status=400)


def numero_valido(valor):
    return isinstance(valor, (int, float)) and not isinstance(valor, bool)


@csrf_exempt
def api_series(request):
    if request.method == "POST":
        try:
            dados = json.loads(request.body)
        except ValueError:
            return erro("JSON inválido.")

        if not isinstance(dados, dict):
            return erro("JSON inválido.")

        titulo = dados.get("titulo")
        plataforma = dados.get("plataforma")
        ano = dados.get("ano")
        avaliacao = dados.get("avaliacao")

        if not titulo or not plataforma or ano is None or avaliacao is None:
            return erro("Preencha todos os campos.")

        if not isinstance(titulo, str) or not isinstance(plataforma, str):
            return erro("Título e plataforma devem ser texto.")

        if len(titulo) > 100 or len(plataforma) > 100:
            return erro("Título e plataforma aceitam no máximo 100 caracteres.")

        if not numero_valido(avaliacao):
            return erro("A avaliação deve ser um número.")

        if not numero_valido(ano) or ano != int(ano):
            return erro("O ano deve ser um número inteiro.")

        if not 0 <= avaliacao <= 10:
            return erro("A avaliação deve estar entre 0 e 10.")

        if not 1900 <= ano <= 2026:
            return erro("O ano deve estar entre 1900 e 2026.")

        serie = Serie.objects.create(
            titulo=titulo,
            plataforma=plataforma,
            ano=int(ano),
            avaliacao=avaliacao,
        )
        return JsonResponse({"id": serie.id}, status=201)

    series = list(Serie.objects.values())
    return JsonResponse(series, safe=False)


def api_resumo(request):
    series = Serie.objects.all()

    total = len(series)

    if total == 0:
        return JsonResponse({
            "total": 0,
            "media_avaliacao": 0,
            "melhor": None,
        })

    soma = 0
    melhor = None
    maior_avaliacao = -1

    for serie in series:
        soma += serie.avaliacao

        if serie.avaliacao > maior_avaliacao:
            maior_avaliacao = serie.avaliacao
            melhor = serie.titulo

    media = round(soma / total, 2)

    return JsonResponse({
        "total": total,
        "media_avaliacao": media,
        "melhor": melhor,
    })
