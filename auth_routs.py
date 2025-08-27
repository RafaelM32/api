from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["autenticação"])

@auth_router.get("/")
async def autenticacao():

    """
    Essa é a rota padrão de autenticação
    """    
    return {"mensagem": "você acessou a rota padrao de autenticação", "autenticado": False}