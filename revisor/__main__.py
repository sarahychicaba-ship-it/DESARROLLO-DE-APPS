"""Permite ejecutar el revisor con: python -m revisor archivo.py"""
import sys

from revisor.cli import main

sys.exit(main(sys.argv[1:]))
