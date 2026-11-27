import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Musica

OBRIGATORIOS = ("titulo", "artista", "album", "ano", "genero")
CAMPOS_TEXTO = ("titulo", "artista", "album", "genero")


def musica_para_dict(musica):
    return {
        "id": musica.id,
        "titulo": musica.titulo,
        "artista": musica.artista,
        "album": musica.album,
        "ano": musica.ano,
        "genero": musica.genero,
        "favorita": musica.favorita,
    }


def ler_json(request):
    try:
        dados = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None, JsonResponse({"erro": "JSON inválido."}, status=400)
    if not isinstance(dados, dict):
        return None, JsonResponse({"erro": "Envie um objeto JSON."}, status=400)
    return dados, None


def validar(dados, parcial=False):
    for campo in OBRIGATORIOS:
        if not parcial or campo in dados:
            valor = dados.get(campo)
            if valor is None or (isinstance(valor, str) and not valor.strip()):
                return f"O campo {campo} é obrigatório."
    for campo in CAMPOS_TEXTO:
        if campo in dados and not isinstance(dados[campo], str):
            return f"O campo {campo} deve ser um texto."
    if "ano" in dados:
        ano = dados["ano"]
        if isinstance(ano, bool) or not isinstance(ano, int) or ano < 1 or ano > 9999:
            return "O campo ano deve ser um número inteiro entre 1 e 9999."
    if "favorita" in dados and not isinstance(dados["favorita"], bool):
        return "O campo favorita deve ser verdadeiro ou falso."
    return None


@csrf_exempt
def musicas(request):
    if request.method == "GET":
        return JsonResponse({"musicas": [musica_para_dict(m) for m in Musica.objects.all()]})
    if request.method == "POST":
        dados, erro = ler_json(request)
        if erro:
            return erro
        erro_validacao = validar(dados)
        if erro_validacao:
            return JsonResponse({"erro": erro_validacao}, status=400)
        musica = Musica.objects.create(**{campo: dados[campo] for campo in OBRIGATORIOS}, favorita=dados.get("favorita", False))
        return JsonResponse(musica_para_dict(musica), status=201)
    return JsonResponse({"erro": "Método não permitido."}, status=405)


@csrf_exempt
def musica_detalhe(request, id):
    if request.method not in ("GET", "PUT", "DELETE"):
        return JsonResponse({"erro": "Método não permitido."}, status=405)
    try:
        musica = Musica.objects.get(id=id)
    except Musica.DoesNotExist:
        return JsonResponse({"erro": "Música não encontrada."}, status=404)

    if request.method == "GET":
        return JsonResponse(musica_para_dict(musica))
    if request.method == "PUT":
        dados, erro = ler_json(request)
        if erro:
            return erro
        erro_validacao = validar(dados, parcial=True)
        if erro_validacao:
            return JsonResponse({"erro": erro_validacao}, status=400)
        for campo in (*OBRIGATORIOS, "favorita"):
            if campo in dados:
                setattr(musica, campo, dados[campo])
        musica.save()
        return JsonResponse(musica_para_dict(musica))
    musica.delete()
    return HttpResponse(status=204)


def pagina(request):
    return render(request, "musicas/index.html")
