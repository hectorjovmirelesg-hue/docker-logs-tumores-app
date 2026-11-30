import numpy as np
from sklearn.datasets import load_breast_cancer




def test_dataset_no_vacio():
    datos = load_breast_cancer()
    assert len(datos.data) > 0




def test_numero_caracteristicas():
    datos = load_breast_cancer()
    assert datos.data.shape[1] == 30




def test_sin_valores_nulos():
    datos = load_breast_cancer()
    assert np.isfinite(datos.data).all()




def test_etiquetas_validas():
    datos = load_breast_cancer()
    assert set(np.unique(datos.target)) == {0, 1}




def test_cantidad_registros():
    datos = load_breast_cancer()
    assert datos.data.shape[0] == 569