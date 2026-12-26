from datetime import datetime, timezone
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi import Response
from database import get_connection
from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import Literal
from fastapi.exceptions import RequestValidationError
from fastapi import Path
from typing import Annotated



app = FastAPI()

class ArticleInput(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=5000)
    author: str = Field(min_length=1, max_length=30)
    category: Literal["TECH", "SOCIETY", "CULTURE"]

    @field_validator("title", "content", "author")
    @classmethod
    def check_blank(cls, value):
        if not value.strip():
            raise ValueError("공백만 입력할 수 없습니다.")
        return value

@app.exception_handler(RequestValidationError)
async def validation_error_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={
            "error": "VALIDATION_ERROR",
            "message": "유효하지 않은 입력입니다."
        }
    )

@app.post("/api/articles", status_code=201)
def create_article(article: ArticleInput):
    now = datetime.now(timezone.utc).isoformat()
    connection = get_connection()

    cursor = connection.execute("""
        INSERT INTO articles
        (title, content, author, category, createdAt, updatedAt)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        article.title,
        article.content,
        article.author,
        article.category,
        now,
        now
    ))

    connection.commit()

    row = connection.execute(
        "SELECT * FROM articles WHERE id = ?",
        (cursor.lastrowid,)
    ).fetchone()

    connection.close()
    return dict(row)

@app.get("/api/articles/{id}")
def get_article(id: Annotated[int, Path(ge=1)]):
    connection = get_connection()

    row = connection.execute(
        "SELECT * FROM articles WHERE id = ?",
        (id,)
    ).fetchone()

    connection.close()

    if row is None:
        return not_found()

    return dict(row)

@app.get("/api/articles")
def get_articles():
    connection = get_connection()

    rows = connection.execute(
        "SELECT * FROM articles ORDER BY id DESC"
    ).fetchall()

    articles = [dict(row) for row in rows]
    connection.close()

    return {"articles": articles, "total": len(articles)}

@app.put("/api/articles/{id}")
def update_article(id: Annotated[int, Path(ge=1)], data: ArticleInput):
    connection = get_connection()

    cursor = connection.execute("""
        UPDATE articles
        SET title = ?, content = ?, author = ?,
            category = ?, updatedAt = ?
        WHERE id = ?
    """, (
        data.title,
        data.content,
        data.author,
        data.category,
        datetime.now(timezone.utc).isoformat(),
        id
    ))

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        return not_found()

    return get_article(id)

@app.delete("/api/articles/{id}")
def delete_article(id: Annotated[int, Path(ge=1)]):
    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM articles WHERE id = ?",
        (id,)
    )

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        return not_found()

    return Response(status_code=204)

def not_found():
    return JSONResponse(
        status_code=404,
        content={
            "error": "ARTICLE_NOT_FOUND",
            "message": "해당 기사를 찾을 수 없습니다."
        }
    )