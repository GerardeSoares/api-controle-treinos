from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Treino(BaseModel):
    nome: str
    grupo_muscular: str
    series: int
    repeticoes: int
    carga: float

treinos = []

@app.get("/")
def home():
    return {"message": "Bem-vindo à API de treinos!"}

@app.get("/treinos")
def listar_treinos():
    return treinos

@app.post("/treinos")
def criar_treino(treino: Treino):
    if treino.series <= 0 or treino.repeticoes <= 0 or treino.carga < 0:
        raise HTTPException(status_code=400, detail="Valores inválidos para o treino")
    novo_treino = treino.dict()
    novo_treino["id"] = len(treinos) + 1
    novo_treino["volume_total"] = treino.series * treino.repeticoes * treino.carga
    treinos.append(novo_treino)
    return novo_treino

@app.get("/treinos")
def listar_treinos():
    return treinos

@app.get("/treinos)/{treino_id}")
def deletar_treino(treino_id: int):
    for treino in treinos:
        if treino["id"] == treino_id:
            treinos.remove(treino)
            return {"mensagem": "Treino deletado com sucesso!"}
    raise HTTPException(status_code=404, detail="Treino não encontrado")