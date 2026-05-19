import pytest
from app.contador import ContadorColonias

def test_calculo_ufc_individual():
    lab = ContadorColonias(100, 1000, 1.0)
    assert lab.obter_ufc_final() == 100000.0

def test_calculo_media_triplicata():
    # Media de 3 placas (100, 200, 300) com fator 10 e volume 1.0
    # UFCs serao: 1000, 2000, 3000. Media esperada = 2000.0
    media = ContadorColonias.calcular_media_multiplas_placas([100, 200, 300], 10, 1.0)
    assert media == 2000.0

def test_excecao_microbiologica():
    with pytest.raises(ValueError):
        lab = ContadorColonias(-10, 100, 1.0)
        lab.obter_ufc_final()