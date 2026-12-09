
import csv
from pathlib import Path


# pyrefly: ignore[missing-import]
from sqlalchemy import create_engine, select, func, desc
# pyrefly: ignore[missing-import]
from sqlalchemy.orm import Session

from modeles import (
    Artist,
    Album,
    Genre,
    Track,
    Playlist,
    PlaylistTrack,
    InvoiceLine, Base
)
DOSSIER_CSV = Path(__file__).parent / "data"
engine = create_engine("sqlite:///chinook.db", echo=False)
def afficher(titre, resultats):
    print("\n" + "=" * 50)
    print(titre)
    print("=" * 50)

    for resultat in resultats:
        print(resultat)

# QUESTION 1 : Afficher tous les artistes par ordre alphabétique
def question_1(session):
    resultat = session.scalars(
        select(Artist).order_by(Artist.name.asc())
    ).all()

    print("\n--- QUESTION 1 ---")
    for artiste in resultat:
        print(artiste.name)


# QUESTION 2 : Artistes dont le nom commence par A
def question_2(session):
    resultat = session.scalars(
        select(Artist).where(Artist.name.like("A%"))
    ).all()

    print("\n--- QUESTION 2 ---")
    for artiste in resultat:
        print(artiste.name)


# QUESTION 3 : Les 10 morceaux les plus longs
def question_3(session):
    resultat = session.execute(
        select(
            Track.name,
            (Track.milliseconds / 60000.0).label("duree_minutes")
        )
        .order_by(Track.milliseconds.desc())
        .limit(10)
    ).all()

    print("\n--- QUESTION 3 ---")
    for nom, duree in resultat:
        print(nom, round(duree, 2), "minutes")


# QUESTION 4 : Nombre de morceaux par genre
def question_4(session):
    resultat = session.execute(
        select(
            Genre.name,
            func.count(Track.track_id).label("nombre")
        )
        .outerjoin(Track, Genre.genre_id == Track.genre_id)
        .group_by(Genre.genre_id, Genre.name)
        .order_by(desc("nombre"))
    ).all()

    print("\n--- QUESTION 4 ---")
    for genre, nombre in resultat:
        print(genre, ":", nombre)


# QUESTION 5 : Durée moyenne des morceaux
def question_5(session):
    moyenne = session.scalar(
        select(func.avg(Track.milliseconds))
    )

    print("\n--- QUESTION 5 ---")
    print(round(moyenne / 60000, 2), "minutes")


# QUESTION 6 : Albums de Queen
def question_6(session):
    resultat = session.execute(
        select(Album.title)
        .join(Artist, Album.artist_id == Artist.artist_id)
        .where(Artist.name == "Queen")
    ).all()

    print("\n--- QUESTION 6 ---")
    for album, in resultat:
        print(album)


# QUESTION 7 : Top 10 des artistes par nombre d'albums
def question_7(session):
    resultat = session.execute(
        select(
            Artist.name,
            func.count(Album.album_id).label("nombre")
        )
        .outerjoin(Album, Artist.artist_id == Album.artist_id)
        .group_by(Artist.artist_id, Artist.name)
        .order_by(desc("nombre"))
        .limit(10)
    ).all()

    print("\n--- QUESTION 7 ---")
    for artiste, nombre in resultat:
        print(artiste, ":", nombre, "albums")


# QUESTION 8 : Les 5 albums les plus longs
def question_8(session):
    resultat = session.execute(
        select(
            Album.title,
            func.sum(Track.milliseconds).label("duree")
        )
        .join(Track, Album.album_id == Track.album_id)
        .group_by(Album.album_id, Album.title)
        .order_by(desc("duree"))
        .limit(5)
    ).all()

    print("\n--- QUESTION 8 ---")
    for album, duree in resultat:
        print(album, ":", round(duree / 60000, 2), "minutes")


# QUESTION 9 : Nombre de morceaux de Iron Maiden
def question_9(session):
    nombre = session.scalar(
        select(func.count(Track.track_id))
        .join(Album, Track.album_id == Album.album_id)
        .join(Artist, Album.artist_id == Artist.artist_id)
        .where(Artist.name == "Iron Maiden")
    )

    print("\n--- QUESTION 9 ---")
    print(nombre, "morceaux")


# QUESTION 10 : Morceaux de Brazilian Music
def question_10(session):
    resultat = session.execute(
        select(Track.name)
        .join(PlaylistTrack, Track.track_id == PlaylistTrack.track_id)
        .join(Playlist, PlaylistTrack.playlist_id == Playlist.playlist_id)
        .where(Playlist.name == "Brazilian Music")
        .order_by(Track.name)
    ).all()

    print("\n--- QUESTION 10 ---")
    for morceau, in resultat:
        print(morceau)


# QUESTION 11 : Top 5 des genres par revenu
def question_11(session):
    resultat = session.execute(
        select(
            Genre.name,
            func.sum(
                InvoiceLine.unit_price * InvoiceLine.quantity
            ).label("revenu")
        )
        .join(Track, Genre.genre_id == Track.genre_id)
        .join(InvoiceLine, Track.track_id == InvoiceLine.track_id)
        .group_by(Genre.genre_id, Genre.name)
        .order_by(desc("revenu"))
        .limit(5)
    ).all()

    print("\n--- QUESTION 11 ---")
    for genre, revenu in resultat:
        print(genre, ":", round(revenu, 2), "€")


# QUESTION 12 : Top 5 des artistes par revenu
def question_12(session):
    resultat = session.execute(
        select(
            Artist.name,
            func.sum(
                InvoiceLine.unit_price * InvoiceLine.quantity
            ).label("revenu")
        )
        .join(Album, Artist.artist_id == Album.artist_id)
        .join(Track, Album.album_id == Track.album_id)
        .join(InvoiceLine, Track.track_id == InvoiceLine.track_id)
        .group_by(Artist.artist_id, Artist.name)
        .order_by(desc("revenu"))
        .limit(5)
    ).all()

    print("\n--- QUESTION 12 ---")
    for artiste, revenu in resultat:
        print(artiste, ":", round(revenu, 2), "€")




def lire_csv(nom):
    chemin = DOSSIER_CSV / nom

    with open(chemin, "r", encoding="utf-8-sig", newline="") as fichier:
        return list(csv.DictReader(fichier))


def valeur(ligne, *noms):
    donnees = {
        cle.lower().replace("_", ""): val
        for cle, val in ligne.items()
    }

    for nom in noms:
        resultat = donnees.get(nom.lower().replace("_", ""))
        if resultat is not None:
            return resultat

    return None


def importer_csv(session):
    # Éviter de réimporter les données à chaque lancement
    if session.scalar(select(func.count()).select_from(Artist)) > 0:
        print("Les données sont déjà importées.")
        return

    print("Importation des fichiers CSV...")

 
    for ligne in lire_csv("artists.csv"):
        session.add(Artist(
            artist_id=int(valeur(ligne, "ArtistId", "artist_id")),
            name=valeur(ligne, "Name", "name")
        ))

   
    for ligne in lire_csv("albums.csv"):
        session.add(Album(
            album_id=int(valeur(ligne, "AlbumId", "album_id")),
            title=valeur(ligne, "Title", "title"),
            artist_id=int(valeur(ligne, "ArtistId", "artist_id"))
        ))

   
    for ligne in lire_csv("genres.csv"):
        session.add(Genre(
            genre_id=int(valeur(ligne, "GenreId", "genre_id")),
            name=valeur(ligne, "Name", "name")
        ))

    
    for ligne in lire_csv("tracks.csv"):
        album_id = valeur(ligne, "AlbumId", "album_id")
        genre_id = valeur(ligne, "GenreId", "genre_id")
        composer = valeur(ligne, "Composer", "composer")

        session.add(Track(
            track_id=int(valeur(ligne, "TrackId", "track_id")),
            name=valeur(ligne, "Name", "name"),
            album_id=int(album_id) if album_id else None,
            genre_id=int(genre_id) if genre_id else None,
            composer=composer or None,
            milliseconds=int(valeur(ligne, "Milliseconds", "milliseconds")),
            unit_price=float(valeur(ligne, "UnitPrice", "unit_price"))
        ))


    for ligne in lire_csv("playlists.csv"):
        session.add(Playlist(
            playlist_id=int(valeur(ligne, "PlaylistId", "playlist_id")),
            name=valeur(ligne, "Name", "name")
        ))

    for ligne in lire_csv("playlist_track.csv"):
        session.add(PlaylistTrack(
            playlist_id=int(valeur(ligne, "PlaylistId", "playlist_id")),
            track_id=int(valeur(ligne, "TrackId", "track_id"))
        ))

    for ligne in lire_csv("invoice_line.csv"):
        session.add(InvoiceLine(
            invoice_line_id=int(valeur(ligne, "InvoiceLineId", "invoice_line_id")),
            invoice_id=int(valeur(ligne, "InvoiceId", "invoice_id")),
            track_id=int(valeur(ligne, "TrackId", "track_id")),
            unit_price=float(valeur(ligne, "UnitPrice", "unit_price")),
            quantity=int(valeur(ligne, "Quantity", "quantity"))
        ))

    session.commit()
    print("Importation terminée avec succès !")
def main():
 
    Base.metadata.create_all(engine)

    
    with Session(engine) as session:

        importer_csv(session)

        fonctions = [
            question_1, question_2, question_3, question_4,
            question_5, question_6, question_7, question_8,
            question_9, question_10, question_11, question_12
        ]

        for numero, fonction in enumerate(fonctions, start=1):
            print("\n" + "=" * 50)
            print(f"QUESTION {numero}")
            print("=" * 50)

            fonction(session)


if __name__ == "__main__":
    main()