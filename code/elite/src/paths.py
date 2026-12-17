"""Расположение частей репозитория: код, данные, страница, история."""
import os
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
DATA = os.path.join(ROOT, "data", "elite"); HISTORY = os.path.join(ROOT, "history"); PAGE = os.path.join(ROOT, "code", "elite", "page"); DOCS = os.path.join(ROOT, "docs"); REPORTS = os.path.join(ROOT, "reports", "elite")
