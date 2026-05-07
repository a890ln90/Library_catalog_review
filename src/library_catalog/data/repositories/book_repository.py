from typing import Generic, TypeVar, Type
from uuid import UUID
from library_catalog.data.models.book import Book
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from .base_repository import BaseRepository


class BookRepository(BaseRepository[Book]):
    """Репозиторий для работы с моделью Book."""

    def __init__(self, session: AsyncSession):
        super().__init__(session, Book)

    async def find_by_filters(
            self,
            title: str | None = None,
            author: str | None = None,
            genre: str | None = None,
            year: int | None = None,
            available: bool | None = None,
            limit: int = 20,
            offset: int = 0,
    ) -> list[Book]:
        """Поиск книг с фильтрацией."""
        where_clauses = []
        stmt = select(Book)

        if title is not None:
            where_clauses.append(Book.title.ilike(f'%{title}%'))

        if author is not None:
            where_clauses.append(Book.author.ilike(f'%{author}%'))

        if genre is not None:
            where_clauses.append(Book.genre.ilike(f'%{genre}%'))

        if year is not None:
            where_clauses.append(Book.year == year)

        if available is not None:
            where_clauses.append(Book.available == available)

        if where_clauses:
            stmt = stmt.where(*where_clauses)

        stmt = stmt.offset(offset).limit(limit)

        result = await self.session.execute(stmt)

        return list(result.scalars().all())

    async def find_by_isbn(self, isbn: str) -> Book | None:
        """Найти книгу по ISBN."""

        tmp = select(Book).where(Book.isbn == isbn)

        result = await self.session.execute(tmp)

        return result.scalar_one_or_none()

    async def count_by_filters(
            self,
            title: str | None = None,
            author: str | None = None,
            genre: str | None = None,
            year: int | None = None,
            available: bool | None = None,

    ) -> int:
        """Подсчитать количество книг по фильтрам."""

        where_clauses = []
        stmt = select(func.count(Book.book_id))

        if title is not None:
            where_clauses.append(Book.title.ilike(f'%{title}%'))

        if author is not None:
            where_clauses.append(Book.author.ilike(f'%{author}%'))

        if genre is not None:
            where_clauses.append(Book.genre.ilike(f'%{genre}%'))

        if year is not None:
            where_clauses.append(Book.year == year)

        if available is not None:
            where_clauses.append(Book.available == available)

        if where_clauses:
            stmt = stmt.where(*where_clauses)

        result = await self.session.execute(stmt)
        count = result.scalar()

        return count if count is not None else 0