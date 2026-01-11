import math

def bugunku_deger(nakit_akisi, faiz_orani, donem):
    """
    Gelecekteki bir nakit akışının bugünkü değerini hesaplar.
    """
    return nakit_akisi / ((1 + faiz_orani) ** donem)


def gelecekteki_deger(nakit_akisi, faiz_orani, donem):
    """
    Bugünkü bir nakit akışının gelecekteki değerini hesaplar.
    """
    return nakit_akisi * ((1 + faiz_orani) ** donem)


def annuite_bugunku_deger(taksit, faiz_orani, donem_sayisi):
    """
    Düz ödemeli anüitenin bugünkü değerini hesaplar.
    """
    return taksit * (1 - (1 + faiz_orani) ** (-donem_sayisi)) / faiz_orani


def annuite_gelecek_deger(taksit, faiz_orani, donem_sayisi):
    """
    Düz ödemeli anüitenin gelecekteki değerini hesaplar.
    """
    return taksit * ((1 + faiz_orani) ** donem_sayisi - 1) / faiz_orani


def net_tek_prim(olum_olasiligi, teminat_tutari, faiz_orani, sure):
    """
    Basit bir hayat sigortası için net tek prim hesaplar.
    """
    iskonto = 1 / ((1 + faiz_orani) ** sure)
    return olum_olasiligi * teminat_tutari * iskonto


def beklenen_deger(degerler, olasiliklar):
    """
    Rastgele değişkenin beklenen değerini hesaplar.
    """
    return sum(d * p for d, p in zip(degerler, olasiliklar))
