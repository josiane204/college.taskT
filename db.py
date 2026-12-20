"""(SQLite or SQL Server)"""

import db
import os
import sqlite3
import config


class DatabaseError(Exception):
    """A user-friendly error message that is shown in the interface."""


def _connect():
    try:
        if config.DB_BACKEND == "sqlserver":
            try:
                from importlib import import_module
                pyodbc = import_module("pyodbc")
            except ImportError as exc:
                raise DatabaseError(
                    "SQL Server support requires the pyodbc package"
                ) from exc
            return pyodbc.connect(config.SQLSERVER_CONN, timeout=5)
        if not os.path.exists(config.SQLITE_PATH):
            raise DatabaseError("File not found: " + config.SQLITE_PATH)
        con = sqlite3.connect(config.SQLITE_PATH)
        con.execute("PRAGMA foreign_keys = ON")
        return con
    except DatabaseError:
        raise
    except Exception as exc:
        message = f"Unable to connect to the database: {exc}"
        raise DatabaseError(message) from exc


def query(sql, params=()):
    """SELECT -> list of dict"""
    con = _connect()
    try:
        cur = con.cursor()
        cur.execute(sql, tuple(params))
        cols = [c[0] for c in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]
    except Exception as exc:
        raise DatabaseError(f"Error while reading data : {exc}") from exc
    finally:
        con.close()


def execute(sql, params=()):
    """INSERT / UPDATE / DELETE -> number of affected rows"""
    con = _connect()
    try:
        cur = con.cursor()
        cur.execute(sql, tuple(params))
        con.commit()
        return cur.rowcount
    except Exception as exc:
        con.rollback()
        raise DatabaseError(f"Error while saving data : {exc}") from exc
    finally:
        con.close()
