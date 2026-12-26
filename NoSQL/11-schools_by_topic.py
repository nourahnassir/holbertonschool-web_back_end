#!/usr/bin/env python3
"""Module that defines schools_by_topic function."""


def schools_by_topic(mongo_collection, topic):
    """Return the list of schools having a specific topic."""
    return list(mongo_collection.find({"topics": topic}))
    
