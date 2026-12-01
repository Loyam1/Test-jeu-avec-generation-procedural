import pytest
from jeu.capitalisme_poo import Logique

def test_init () :
    logique = Logique()
    assert logique.running == True
    