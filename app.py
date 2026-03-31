from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

pessoas= {
            "nome_1":"lara",
            "nome_2":"jon",
            "nome_3":"katrina"
        }


@app.get("/items", response_class=HTMLResponse)
async def read_item(request: Request ):
    
    return templates.TemplateResponse(
        request=request, name="index.html", context= {"pessoas":pessoas}
    )

@app.post("/add")
async def add_pessoa(request: Request):

    form = await request.form()   # 👈 pega dados do form
    nome = form.get("nome")

    pessoas[f"nome_{len(pessoas)+1}"] = nome

    return RedirectResponse(url="/items", status_code=303)