from fastapi import APIRouter

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuários"]
)


@router.get("/")
def listar_usuarios():
    return {"mensagem": "Lista de usuários funcionando"}