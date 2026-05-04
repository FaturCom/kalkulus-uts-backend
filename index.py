from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sympy as sp

app = FastAPI()

origins = [
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class turunan(BaseModel):
    fungsi: str
    variabel: str
    jumlah: int
    
class diferensiasi(BaseModel):
    fungsi: str
    variabel1: str
    variabel2: str
    
class nilai_ekstream(BaseModel):
    fungsi: str
    variabel: str

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/turunan")
def hitung_turunan(data: turunan):
    var = sp.symbols(data.variabel)
    fungsi = sp.sympify(data.fungsi)
    hasil_turunan = sp.diff(fungsi, var, data.jumlah)
    return {"hasil": str(hasil_turunan)}

@app.post("/diferensiasi")
def hitung_diferensiasi(data: diferensiasi):
    var1 = sp.symbols(data.variabel1)
    var2 = sp.symbols(data.variabel2)
    fungsi = sp.sympify(data.fungsi)
    hasil_diferensiasi = sp.idiff(fungsi, var2, var1)
    return {"hasil": str(hasil_diferensiasi)}

@app.post("/nilai_ekstream")
def hitung_nilai_ekstream(data: nilai_ekstream):
    var = sp.symbols(data.variabel)
    fungsi = sp.sympify(data.fungsi)
    f1 = sp.diff(fungsi, var)
    f2 = sp.diff(f1, var)
    titik_kritis = sp.solve(f1, var)
    for t in titik_kritis:
        nilai = f2.subs(var, t)
        if nilai > 0:
            maksimum = f"({nilai}) (maksimum)"
        elif nilai < 0:
            minimum = f"({nilai}) (minimum)"
    
    return {"titik_kritis": str(titik_kritis), "nilai_f2": str(nilai), "hasil": f"{maksimum} {minimum}"}

@app.post("/implementasi")
def hitung_implementasi(data: nilai_ekstream):
    var = sp.symbols(data.variabel)
    fungsi = sp.sympify(data.fungsi)
    L1 = sp.diff(fungsi, var)
    p_opt = sp.solve(L1, var)
    for val in p_opt:
        l = 10 - val
        return { "fungsi" : str(fungsi), "L1" : str(L1), "p_opt" : str(p_opt), "l" : str(l), "p" : str(val)}