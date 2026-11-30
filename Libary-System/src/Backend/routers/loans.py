from datetime import datetime

from fastapi import APIRouter, HTTPException
from fastapi_utils.cbv import cbv
import json
from pydantic import BaseModel
from pathlib import Path


DB_FILE = Path("04-01_library_testdata_v2.json")
def getjsonData():
    with open("src/Backend/04-01_library_testdata_v2.json", "r") as f:
        data = json.load(f)
    return data

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)


class LoanResponse(BaseModel):
    id: int
    bookId: int
    userId: int
    borrowerAT: datetime
    dueDate: datetime
    returnAt: datetime | None = None
    status: str


router = APIRouter(prefix="/loans", tags=["loans"])



@cbv(router)
class LoanAPI:

    @router.post("/", response_model=LoanResponse)
    def create_loan(self, item: LoanResponse):
        data = getjsonData()

        loan = LoanResponse(
            id=data["loans"][-1]["id"] + 1,
            bookId=item.bookId,
            userId=item.userId,
            borrowerAT=item.borrowerAT,
            dueDate=item.dueDate,
            returnAt=item.returnAt,
            status=item.status
        )

        data["loans"].append(loan.model_dump(mode="json"))

        save_db(data)

        return loan


    @router.put("/", response_model=LoanResponse)
    def update_loan(self, item: LoanResponse):
        data = getjsonData()

        for index, loan in enumerate(data["loans"]):
            if loan["id"] == item.id:
                data["loans"][index] = item.model_dump(mode="json")
                save_db(data)
                return item

        raise HTTPException(status_code=404, detail="Loan not found")

