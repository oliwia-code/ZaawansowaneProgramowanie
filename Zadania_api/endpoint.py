from flask import Flask
from flask_restful import Resource
import csv
from Modele.movie import Movie
from Modele.link import Link
from Modele.rating import Rating
from Modele.tag import Tag

data_path = "Dane/"


def read_csv(filename):
    with open(data_path + filename, newline='', encoding='utf-8') as file:
        return list(csv.DictReader(file))


class MoviesEndpoint(Resource):
    @staticmethod
    def get():
        rows = read_csv("movies.csv")
        movies = []

        for row in rows:
            movie = Movie(
                row["movieId"],
                row["title"],
                row["genres"]
            )
            movies.append(movie.__dict__)

        return movies


class LinksEndpoint(Resource):
    @staticmethod
    def get():
        rows = read_csv("links.csv")
        links = []

        for row in rows:
            link = Link(
                row["movieId"],
                row["imdbId"],
                row["tmdbId"]
            )
            links.append(link.__dict__)

        return links


class RatingsEndpoint(Resource):
    @staticmethod
    def get():
        rows = read_csv("ratings.csv")
        ratings = []

        for row in rows:
            rating = Rating(
                row["userId"],
                row["movieId"],
                row["rating"],
                row["timestamp"]
            )
            ratings.append(rating.__dict__)

        return ratings


class TagsEndpoint(Resource):
    @staticmethod
    def get():
        rows = read_csv("tags.csv")
        tags = []

        for row in rows:
            tag = Tag(
                row["userId"],
                row["movieId"],
                row["tag"],
                row["timestamp"]
            )
            tags.append(tag.__dict__)
        return tags
