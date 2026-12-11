import sys

# Django 4.2.7's BaseContext.__copy__ uses `copy(super())`, which fails on
# Python 3.14+ because `super()` objects no longer delegate attribute writes
# to the copied instance. Patch it cleanly when running on Python 3.14+.
if sys.version_info >= (3, 14):
    from django.template.context import BaseContext

    def _py314_base_context_copy(self):
        duplicate = object.__new__(self.__class__)
        duplicate.__dict__.update(self.__dict__)
        duplicate.dicts = self.dicts[:]
        return duplicate

    BaseContext.__copy__ = _py314_base_context_copy
