#!/usr/bin/env python3
"""Module that defines update_topics function for PyMongo collections."""


def update_topics(mongo_collection, name, topics):
    """Change all topics of a school document based on the name."""
    mongo_collection.update_many(
        {"name": name},
        {"$set": {"topics": topics}}
    )
