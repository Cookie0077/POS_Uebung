from fastapi import FastAPI
from routers.Books import router as BooksRouter
from routers.loans import router as LoanRouter
import models


#models.Base.metadata.create_all(bind=engine)

app = FastAPI(title='Libary', description='mYaPP', version='1.0.0')
app.include_router(BooksRouter)
app.include_router(LoanRouter)

@app.get("/")
def root():
    return {"Message": "Hello World\n Besuche /docs für die API"}

