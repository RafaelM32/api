from fastapi import APIRouter

order_router = APIRouter(prefix="/order", tags=["Pedidos"])

@order_router.get("/")
async def pedidos():

    """
    Essa é a rota padrão de pedidos
    """  
    return {"mensagem": "você acessou a rota de pedidos"}