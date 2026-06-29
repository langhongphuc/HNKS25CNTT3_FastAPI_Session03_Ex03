from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True,
        "category": "Python"
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": True,
        "category": "API"
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True,
        "category": "DTB"
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False,
        "category": "CC"
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False,
        "category": "CN"
    }
]

@app.get("/books/statistics")
def get_statistics():
    total_books = 0
    available_books = 0
    borrowed_books = 0

    for book in books:
        total_books += 1

        if book["is_available"] == True:
            available_books += 1

        if book["is_available"] == False:
            borrowed_books += 1
    
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def get_categories_book():
    categories = []
    for book in books:
        if book["category"] not in categories:
            categories.append(book["category"])

    return categories

@app.get("/books/latest")
def get_latest_book():
    if books == []:
        return {
            "message": "No books available"
        }
    
    latest_book = books[0]

    for book in books:
        if book["year"] > latest_book["year"]:
            latest_book = book

    return latest_book