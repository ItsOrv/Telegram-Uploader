"""Migrate data from SQLite to MySQL."""
import sqlite3
import mysql.connector
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def migrate():
    print("migration not implemented yet")

if __name__ == '__main__':
    migrate()
