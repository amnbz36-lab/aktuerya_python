from src.aktuerya import annuite_bugunku_deger, bugunku_deger

def test_annuite():
    sonuc = annuite_bugunku_deger(1000, 0.10, 5)
    assert round(sonuc, 2) == 3790.79

def test_bugunku_deger():
    sonuc = bugunku_deger(1000, 0.10, 2)
    assert round(sonuc, 2) == 826.45
