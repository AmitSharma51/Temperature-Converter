def celcius_to_fehrenheit(c):
    return (c * 9/5) + 32


def celcius_to_kelvin(c):
    return c + 273.15


def fahrenheit_to_celcius(f):
    return 5/9*(f-32)


def fahrenheit_to_kelvin(f):
    return 5/9 * (f-32) + 273.15


def kelvin_to_celsius(k):
    return k - 273.15


def kelvin_to_fahrenite(k):
    return (9/5 * (k-273.15)) + 32
