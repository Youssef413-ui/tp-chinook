"""Modèles ORM SQLAlchemy pour la base Chinook."""
# pyrefly: ignore[missing-import]
from sqlalchemy import ForeignKey, Integer, Numeric, String
# pyrefly: ignore[missing-import]
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Artist(Base):
    __tablename__ = "artists"
    artist_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    albums: Mapped[list["Album"]] = relationship(back_populates="artist")


class Album(Base):
    __tablename__ = "albums"
    album_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    artist_id: Mapped[int] = mapped_column(ForeignKey("artists.artist_id"), nullable=False)
    artist: Mapped[Artist] = relationship(back_populates="albums")
    tracks: Mapped[list["Track"]] = relationship(back_populates="album")


class Genre(Base):
    __tablename__ = "genres"
    genre_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    tracks: Mapped[list["Track"]] = relationship(back_populates="genre")


class Track(Base):
    __tablename__ = "tracks"
    track_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    album_id: Mapped[int | None] = mapped_column(ForeignKey("albums.album_id"), nullable=True)
    genre_id: Mapped[int | None] = mapped_column(ForeignKey("genres.genre_id"), nullable=True)
    composer: Mapped[str | None] = mapped_column(String(255), nullable=True)
    milliseconds: Mapped[int] = mapped_column(Integer, nullable=False)
    unit_price: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    album: Mapped[Album | None] = relationship(back_populates="tracks")
    genre: Mapped[Genre | None] = relationship(back_populates="tracks")


class Playlist(Base):
    __tablename__ = "playlists"
    playlist_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)


class PlaylistTrack(Base):
    __tablename__ = "playlist_track"
    playlist_id: Mapped[int] = mapped_column(ForeignKey("playlists.playlist_id"), primary_key=True)
    track_id: Mapped[int] = mapped_column(ForeignKey("tracks.track_id"), primary_key=True)


class InvoiceLine(Base):
    __tablename__ = "invoice_line"
    invoice_line_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    invoice_id: Mapped[int] = mapped_column(Integer, nullable=False)
    track_id: Mapped[int] = mapped_column(ForeignKey("tracks.track_id"), nullable=False)
    unit_price: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    track: Mapped[Track] = relationship()
