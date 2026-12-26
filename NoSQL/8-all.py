#!/usr/bin/env python3
"""Module that defines list_all function for PyMongo collections."""


def list_all(mongo_collection):
    """List all documents in a PyMongo collection."""
    return list(mongo_collection.find())
