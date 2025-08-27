from fastapi import APIRouter, Depends,HTTPException
from models import Usuario
from dependencies import pegar_sessao
from main import bcrypt_context
from schema import UsuarioSchema

auth_router = APIRouter(prefix="/auth", tags=["autenticação"])

@auth_router.get("/")
async def home():

    """
    Essa é a rota padrão de autenticação
    """    
    return {"mensagem": "você acessou a rota padrao de autenticação", "autenticado": False}

@auth_router.post("/criar_conta")
async def criar_conta(usuario_schema: UsuarioSchema , session = Depends(pegar_sessao)):
    usuario = session.query(Usuario).filter(Usuario.email==usuario_schema.email).first()
    if usuario:
        #Ja existe um usuário
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    else:
        senha_cryptografada = bcrypt_context.hash(usuario_schema.senha)
        novo_usuario = Usuario(usuario_schema.nome, usuario_schema.email, senha_cryptografada, usuario_schema.ativo, usuario_schema.admin)
        session.add(novo_usuario)
        session.commit()
        return {"mensagem": f"usuário cadastrado com sucesso {usuario_schema.email}", "status": True}
