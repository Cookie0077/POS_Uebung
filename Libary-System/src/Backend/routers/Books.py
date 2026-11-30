from fastapi import APIRouter, HTTPException
from fastapi_utils.cbv import cbv
import json
from pydantic import BaseModel
from pathlib import Path

DB_FILE = Path("04-01_library_testdata_v2.json")

def getjsonData():
    with open(DB_FILE, "r") as f:
        data = json.load(f)
    return data

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)


class BookCreate(BaseModel):
    title: str
    isbn: str
    author: str
    publisher: str
    publishedYear: int
    isAvailable: bool

class BookResponse(BookCreate):
    id: int


router = APIRouter(prefix="/books", tags=["books"])

@cbv(router)
class BookAPI:
    @router.get("/", response_model=list[BookCreate])
    def get_books(self, q: str| None=None):
        data = getjsonData()
        books = data["books"]

        if q is not None:
            query_books = []
            for book in books:
                if q in book["title"]:
                    query_books.append(book)
                if q in book["author"]:
                    query_books.append(book)
                if q in book["isbn"]:
                    query_books.append(book)
            return query_books
        return books

    @router.get("/{id}", response_model=BookCreate)
    def get_book(self, id: int):
        data = getjsonData()
        return data["books"][id]


    @router.post("/", response_model=BookResponse)
    def create_book(self, item: BookCreate):
        data = getjsonData()
        new_id = max(
            (book["id"] for book in data["books"]),
            default=0) + 1

        book = BookResponse(
            id=new_id,
            isbn=item.isbn,
            author=item.author,
            publisher=item.publisher,
            publishedYear=item.publishedYear,
            isAvailable=item.isAvailable,
            title=item.title,

        )

        data["books"].append(book.model_dump())

        save_db(data)

        return book

    @router.delete("/{id}", response_model=BookResponse)
    def delete_book(self, id: int):
        data = getjsonData()

        for index, book in enumerate(data["books"]):
            if book["id"] == id:
                deleted_book = data["books"].pop(index)
                save_db(data)
                return deleted_book

        raise HTTPException(status_code=404, detail="Book not found")




