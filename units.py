def c_to_f(c):
    return round((c * 9/5) + 32, 1)

def f_to_c(f):
    return round((f - 32) * 5/9, 1)

def ms_to_kmh(ms):
    return round(ms * 3.6, 1)

def hpa_to_atm(hpa):
    return round(hpa / 1013.25, 3)
