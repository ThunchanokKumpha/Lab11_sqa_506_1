from flask import Flask, request
from flask_restful import Resource, Api
from flasgger import Swagger


app = Flask(__name__)
api = Api(app)
swagger = Swagger(app)

movie_portal = [
    {
        "playlist_id": 1,
        "playlist_name": "Date Night",
        "movie_list": ["The Notebook", "50 First Dates", "A Walk to Remember"]
    },
    {
        "playlist_id": 2,
        "playlist_name": "Action",
        "movie_list": ["Die Hard", "Mad Max: Fury Road", "John Wick"]
    },
    {
        "playlist_id": 3,
        "playlist_name": "Comedy",
        "movie_list": ["Superbad", "Step Brothers", "The Hangover"]
    },
]


class Playlists(Resource):
    def get(self):
        """
        Get a list of all playlists
        ---
        responses:
          200:
            description: A list of playlists
        """
        return movie_portal, 200

    def post(self):
        """
        Create a new playlist
        ---
        parameters:
          - in: body
            name: Playlist
            required: true
            schema: 
              type: object
              required: [playlist_name, movie_list]
              properties:
                playlist_name:
                  type: string
                  description: The name of the playlist
                movie_list:
                  type: array
                  items:
                    type: string
                  description: The movies in the playlist
        responses:
          201:
            description: A new playlist created
          400:
            description: Bad request
        """
        data = request.get_json()

        if not data or "playlist_name" not in data or "movie_list" not in data:
            return {"message": "Invalid data"}, 400

        new_id = (movie_portal[-1]["playlist_id"] + 1) if movie_portal else 1

        new_playlist = {
            "playlist_id": new_id,
            "playlist_name": data["playlist_name"],
            "movie_list": data["movie_list"]
        }
        movie_portal.append(new_playlist)

        return new_playlist, 201


api.add_resource(Playlists, "/playlists")

if __name__ == "__main__":
    app.run(debug=True)
