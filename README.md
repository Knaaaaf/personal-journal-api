# Personal Journal API

API RESTful de diário pessoal construída com **Django** + **Django REST Framework** + **SimpleJWT**.  
Cada usuário só pode visualizar, editar e excluir suas próprias entradas.

---

## Funcionalidades

- Cadastro e autenticação com JWT (access + refresh token)
- CRUD completo de entradas do diário
- Entradas públicas acessíveis sem login
- Logout com blacklist do refresh token
- Permissões por dono (`EhDono`) e por grupo (`Editor`)
- Perfil do usuário autenticado

---

## Endpoints

| Método | Rota | Descrição | Auth |
|--------|------|-----------|------|
| POST | `/api/auth/cadastro/` | Cria novo usuário | ❌ |
| POST | `/api/auth/login/` | Retorna access + refresh | ❌ |
| POST | `/api/auth/refresh/` | Renova o access token | ❌ |
| POST | `/api/auth/logout/` | Invalida o refresh token | ✅ |
| GET/PATCH | `/api/auth/perfil/` | Dados do usuário logado | ✅ |
| GET/POST | `/api/entradas/` | Lista/cria entradas do usuário | ✅ |
| GET/PUT/PATCH/DELETE | `/api/entradas/{id}/` | Detalhe da entrada | ✅ dono |
| GET | `/api/entradas/publicas/` | Lista entradas públicas | ❌ |

---

## Instalação e execução

### Pré-requisitos

- Python 3.10+
- pip

### Passos

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/personal-journal-api.git
cd personal-journal-api

# 2. Crie e ative o ambiente virtual
python -m venv venv

# Windows (PowerShell)
venv\Scripts\Activate.ps1

# Linux / macOS
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure as variáveis de ambiente
cp .env.example .env
# Edite o .env com sua SECRET_KEY e configurações

# 5. Aplique as migrações
python manage.py makemigrations
python manage.py migrate

# 6. Crie o superusuário
python manage.py createsuperuser

# 7. Inicie o servidor
python manage.py runserver
```

A API estará disponível em `http://127.0.0.1:8000`.

---

## Variáveis de ambiente (`.env`)

| Variável | Descrição | Exemplo |
|----------|-----------|---------|
| `SECRET_KEY` | Chave secreta do Django | `django-insecure-...` |
| `DEBUG` | Modo debug (False em produção) | `True` |
| `ALLOWED_HOSTS` | Hosts permitidos separados por vírgula | `127.0.0.1,localhost` |

> **Nunca commite o arquivo `.env`!** Ele já está no `.gitignore`.

Para gerar uma nova `SECRET_KEY`:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

---

## Testando no Postman

### 1. Cadastro
```
POST /api/auth/cadastro/
Content-Type: application/json

{
  "username": "maria",
  "email": "maria@email.com",
  "senha": "minhasenha123"
}
```

### 2. Login
```
POST /api/auth/login/
Content-Type: application/json

{
  "username": "maria",
  "password": "minhasenha123"
}
```
Guarde o `access` e o `refresh` retornados.

### 3. Usar o token nas próximas requisições
```
Authorization: Bearer <access_token>
```

### 4. Criar entrada
```
POST /api/entradas/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "titulo": "Meu primeiro dia",
  "conteudo": "Hoje foi um dia especial...",
  "humor": "feliz",
  "publico": false
}
```

### 5. Logout
```
POST /api/auth/logout/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "refresh": "<refresh_token>"
}
```

---

## Grupos de permissão

| Grupo | Permissões |
|-------|-----------|
| Leitor | Visualizar próprias entradas |
| Editor | Criar, editar e visualizar (leitura de qualquer entrada) |
| Admin | Acesso total via painel `/admin/` |

Para criar o grupo Editor via shell:

```bash
python manage.py shell
```

```python
from django.contrib.auth.models import Group, Permission

editor, _ = Group.objects.get_or_create(name='Editor')
perms = Permission.objects.filter(
    codename__in=['add_entradadiario', 'change_entradadiario', 'view_entradadiario']
)
editor.permissions.set(perms)
```

---

## Checklist de segurança para produção

- [ ] `SECRET_KEY` em variável de ambiente
- [ ] `DEBUG=False`
- [ ] `ALLOWED_HOSTS` restrito ao seu domínio
- [ ] HTTPS ativado
- [ ] Access token com vida curta (5–15 min)
- [ ] `python manage.py check --deploy` sem erros

---

## Tecnologias

- [Django 5](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [SimpleJWT](https://django-rest-framework-simplejwt.readthedocs.io/)
- [python-decouple](https://github.com/HBNetwork/python-decouple)
