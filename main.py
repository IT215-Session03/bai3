from fastapi import FastAPI
app = FastAPI()
books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False  
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False
    }
]
@app.get("/books/statistics")
def get_statistics():
    total = len(books)
    available = 0
    borrowed = 0
    for book in books:
        if book.get("is_available") == True:
            available +=1
        elif book.get("is_available") == False:
            borrowed +=1

    return {
        "total_books":total,
        "available_books":available,
        "borrowed_books":borrowed
    }
@app.get("/books/categories")
def get_categories():
    unique_categories = []
    for book in books:
        cat = book.get("category")
        if cat not in unique_categories:
            unique_categories.append(cat)
    return{
        "categories": unique_categories
    }
@app.get("/books/latest")
def get_latest_books():
    if len(books) == 0:
        return{
            "message": "No books available"
        }
    latest_book = books[0]
    for book in books:
        if book.get("year") > latest_book.get("year"):
            latest_book = book
    return latest_book