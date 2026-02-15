"""
Version information
"""
__version__ = "1.0.0"
__author__ = "Tech With Tim"
__description__ = "Build an AI Agent From Scratch in Python"

def get_version():
    return __version__

def get_info():
    return {
        "version": __version__,
        "author": __author__,
        "description": __description__
    }
