from fastapi import APIRouter, Depends
from models import Usuario
from dependencies import pegar_sessao

auth_router = APIRouter(prefix="/auth", tags=["autenticação"])

@auth_router.get("/")
async def home():

    """
    Essa é a rota padrão de autenticação
    """    
    return {"mensagem": "você acessou a rota padrao de autenticação", "autenticado": False}

@auth_router.post("/criar_conta")
async def criar_conta(nome: str, email: str, senha: str, session = Depends(pegar_sessao)):
    usuario = session.query(Usuario).filter(Usuario.email==email).first()
    if usuario:
        #Ja existe um usuário
        return {"mensagem": "já existe um usuário com este email", "status": False}
    else:
        novo_usuario = Usuario(nome, email, senha)
        session.add(novo_usuario)
        session.commit()
        return {"mensagem": "usuário cadastrado com sucesso", "status": True}
