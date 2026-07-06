from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
app = FastAPI()

tickets_db = [
    {"id": 1, "movie_name": "Doctor Strange 3", "room_code": "IMAX-01", "quantity": 2, "status": "confirmed", "created_at": "2026-07-01T19:00:00Z"},
    {"id": 2, "movie_name": "Avatar 3", "room_code": "PREMIUM-02", "quantity": 1, "status": "confirmed", "created_at": "2026-07-01T20:15:00Z"}
]

class TicketSchema(BaseModel):
    movie_name:str=Field(...)
    room_code:str=Field(...)
    quantity:int=Field(...,gt=0)
    status:str
    created_at:str

@app.get('/tickets')
def get_ticket():
    return{
        'status_code':200,
        'message':'Toàn bộ danh sách',
        'data': tickets_db
    }
@app.post('/tickets')
def add_ticket(ticket:TicketSchema):
    for i in range(0,len(tickets_db)):
        if ticket.room_code == tickets_db[i]['room_code']:
            raise HTTPException(
                status_code=400,
                detail='Lỗi.Vé xem phim tại phòng chiếu này đã được đã rồi'
            )
    if not ticket.quantity<=10:
        raise HTTPException(
            status_code=400,
            detail='Số lượng không hợp lệ'
        )
        
    new_ticket={
            'id':len(tickets_db)+1,
            'movie_name':ticket.movie_name,
            'room_code':ticket.room_code,
            'quantity':ticket.quantity,
            'status':ticket.status,
            'created_at':ticket.created_at
        }

    tickets_db.append(new_ticket)
    return{
            'status_code':201,
            'message':'Thêm thành công',
            'data': new_ticket
        }


@app.delete('/ticket/{ticket_id}')
def delete_ticket(ticket_id:int):
    flag=False
    for i in range(0,len(tickets_db)):
        if ticket_id == tickets_db[i]['id']:
            flag=True
            tickets_db.pop(i)
            return{
                'status_code':200,
                'message':'Hủy vé thành công',
            }
    
    if not flag:
        raise HTTPException(
            status_code=404,
            detail='Lỗi.Không tìm thấy mã vé yêu cầu'
        )



