from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey, Column, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List

db = SQLAlchemy()

association_table = Table(
    "association_table",
    db.Model.metadata,
    Column("films_id", ForeignKey("films_table.id"), primary_key=True),
    Column("actor_id", ForeignKey("actors_table.id"), primary_key=True),
)


class User(db.Model):
    __tablename__ = "directors_table"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    country: Mapped[str] = mapped_column(String(20), nullable=False)

    films_director: Mapped[List["Film"]] = relationship(back_populates="director")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "country": self.country,
            "films": [f.title for f in self.films_director]
        }


class Film(db.Model):
    __tablename__ = "films_table"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(20), nullable=False)
    year: Mapped[int] = mapped_column(nullable=False)
    long: Mapped[int] = mapped_column(nullable=False)

    director_union_id: Mapped[int] = mapped_column(ForeignKey("directors_table.id"))
    director: Mapped["User"] = relationship(back_populates="films_director")
    actors: Mapped[List["Actor"]] = relationship(secondary=association_table, back_populates="films")


    def serialize(self):
        return {
            "id": self.id,
            "title": self.title,
            "year": self.year,
            "long": self.long,
            "actors": [a.name for a in self.actors],
            "director": self.director.name if self.director else None
            
        }

class Actor(db.Model):
    __tablename__ = "actors_table"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    age: Mapped[int] = mapped_column(nullable=False)

    films: Mapped[List["Film"]] = relationship(secondary=association_table, back_populates="actors")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "films": [f.title for f in self.films]
        }