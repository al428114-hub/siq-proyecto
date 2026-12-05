from datetime import date


def main() -> None:
    hoy = date.today()
    meses = (
        "enero",
        "febrero",
        "marzo",
        "abril",
        "mayo",
        "junio",
        "julio",
        "agosto",
        "septiembre",
        "octubre",
        "noviembre",
        "diciembre",
    )
    print(f"Hola, Santiago Blasco Vega. Hoy es {hoy.day} de {meses[hoy.month - 1]} de {hoy.year}.")
