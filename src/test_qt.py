# coding: utf-8
import pytest

qt_modules = [
    "Qt",
    "QtCore",
    "QtGui",
    "QtWidgets",
    "QtWebChannel",
    "QtWebEngineCore",
    "QtWebEngineWidgets",
]


@pytest.mark.parametrize("module_name", qt_modules)
def test_import(module_name):
    exec(f"from PySide6 import {module_name}")

def test_subclasses():
    from PySide6.QtCore import QObject
    class MyObject(QObject):
        def __init__(self):
            super().__init__()
    obj = MyObject()
    assert isinstance(obj, QObject)

def test_subclass_generic():
    from typing import Generic, TypeVar
    from PySide6.QtCore import QObject
    PropVal = TypeVar("PropVal")

    class MyProperty(QObject, Generic[PropVal]):
        pass

    property = MyProperty[int]()

