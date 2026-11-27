# Som da Casa — API de Músicas

Projeto individual de Programação para Internet: catálogo musical feito com Django. A página inicial consome a API com `fetch` para listar, cadastrar, editar título, favoritar e excluir músicas sem recarregar.

## Como instalar e rodar

No Windows, dentro da pasta do projeto:

1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `python manage.py migrate`
5. `python manage.py runserver`

Acesse `http://127.0.0.1:8000/` para usar o catálogo e `http://127.0.0.1:8000/admin/` para abrir o painel administrativo.

## Admin

- Usuário: `admin`
- Senha de teste: `AdminMusica2026!`

Troque essas credenciais antes de usar o projeto em qualquer ambiente compartilhado.

## Model e dados de demonstração

O model `Musica` contém título, artista, álbum, ano, gênero e indicação de favorita. O banco SQLite `db.sqlite3` acompanha o repositório com três registros de demonstração e o usuário de teste do admin.

## Rotas da API

| Método | URL | Descrição | Respostas |
|--------|-----|-----------|-----------|
| GET | `/api/musicas/` | Lista as músicas | 200 |
| POST | `/api/musicas/` | Cadastra uma música | 201, 400 |
| GET | `/api/musicas/<id>/` | Busca uma música | 200, 404 |
| PUT | `/api/musicas/<id>/` | Altera dados da música | 200, 400, 404 |
| DELETE | `/api/musicas/<id>/` | Exclui uma música | 204, 404 |

O POST exige `titulo`, `artista`, `album`, `ano` e `genero`. O campo `favorita` é opcional e começa como `false`. As respostas da API são JSON, exceto o DELETE bem-sucedido, que retorna 204 sem conteúdo.

### Exemplo de JSON

```json
{
  "titulo": "Nome da música",
  "artista": "Nome do artista",
  "album": "Nome do álbum",
  "ano": 2024,
  "genero": "Pop",
  "favorita": false
}
```
