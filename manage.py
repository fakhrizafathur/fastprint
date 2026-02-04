#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""

import sys
import os

# Must be done before any Django imports
import pymysql
pymysql.install_as_MySQLdb()

# Override MySQLdb version checks if using PyMySQL
try:
    import MySQLdb
    if not hasattr(MySQLdb, '_original_version'):
        MySQLdb._original_version = MySQLdb.__version__
        MySQLdb.__version__ = '2.2.1'
        MySQLdb.version_info = (2, 2, 1, 'final', 0)
except:
    pass


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fastprint_test.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
