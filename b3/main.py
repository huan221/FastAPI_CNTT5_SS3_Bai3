from fastapi import FastAPI

app = FastAPI(
    title="Thống kê dữ liệu sách trong thư viện",
    description="Bui Duy Hoang",
    version="1.0.0"
)
books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022 ,
        "status" : "available_books",
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "status" : "available_books"
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "status" : "available_books"
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "status" : "borrowed_books"
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "status" : "borrowed_books"
    }
]

@app.get("/books/statistics")
def get_static():
    a = 0
    b = 0
    for i in books :
        if i['status'] == "available_books" :
            a += 1
        else :
            b += 1
    return{
    "total_books": len(books),
    "available_books": a,
    "borrowed_books": b
    }

@app.get('/books/categories')
def get_ca():
    lst = []
    for i in books :
        if i['categories'] not in lst :
            lst.append(i["categories"])
    return {
        'categories' : lst
    }

@app.get('/books/latest')
def get_latest():
    if not books :
        return {
  "message": "No books available"
}
    max = 0 
    flag = None
    for i in books :
        if i['year'] > max :
            max = i['year'] 
            flag = i
    return flag