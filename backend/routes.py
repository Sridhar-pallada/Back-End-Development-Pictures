from . import app
import os
import json
from flask import jsonify, request, make_response, abort, url_for

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")

with open(json_url, encoding="utf-8") as file:
    data: list = json.load(file)


@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200


@app.route("/count")
def count():
    if data:
        return jsonify(length=len(data)), 200

    return {"message": "Internal server error"}, 500


@app.route("/picture", methods=["GET"])
def get_pictures():
    return jsonify(data), 200


@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    picture = next((p for p in data if p["id"] == id), None)

    if picture is None:
        abort(404)

    return jsonify(picture), 200


@app.route("/picture", methods=["POST"])
def create_picture():
    picture = request.get_json()

    for existing_picture in data:
        if existing_picture["id"] == picture["id"]:
            return make_response(
                jsonify(Message=f"picture with id {picture['id']} already present"),
                302
            )

    data.append(picture)
    return jsonify(picture), 201


@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    picture = next((p for p in data if p["id"] == id), None)

    if picture is None:
        abort(404)

    updated_picture = request.get_json()
    picture.update(updated_picture)

    return jsonify(picture), 200


@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    picture = next((p for p in data if p["id"] == id), None)

    if picture is None:
        abort(404)

    data.remove(picture)
    return "", 204
