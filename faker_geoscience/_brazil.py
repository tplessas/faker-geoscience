"""Brazilian states (UF) and macro-regions, shared by the pt_BR providers."""
from collections import OrderedDict

REGIONS = ("Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul")

# UF -> (state name, macro-region)
STATES = OrderedDict([
    ("AC", ("Acre", "Norte")), ("AP", ("Amapá", "Norte")),
    ("AM", ("Amazonas", "Norte")), ("PA", ("Pará", "Norte")),
    ("RO", ("Rondônia", "Norte")), ("RR", ("Roraima", "Norte")),
    ("TO", ("Tocantins", "Norte")),
    ("AL", ("Alagoas", "Nordeste")), ("BA", ("Bahia", "Nordeste")),
    ("CE", ("Ceará", "Nordeste")), ("MA", ("Maranhão", "Nordeste")),
    ("PB", ("Paraíba", "Nordeste")), ("PE", ("Pernambuco", "Nordeste")),
    ("PI", ("Piauí", "Nordeste")), ("RN", ("Rio Grande do Norte", "Nordeste")),
    ("SE", ("Sergipe", "Nordeste")),
    ("DF", ("Distrito Federal", "Centro-Oeste")),
    ("GO", ("Goiás", "Centro-Oeste")), ("MT", ("Mato Grosso", "Centro-Oeste")),
    ("MS", ("Mato Grosso do Sul", "Centro-Oeste")),
    ("ES", ("Espírito Santo", "Sudeste")), ("MG", ("Minas Gerais", "Sudeste")),
    ("RJ", ("Rio de Janeiro", "Sudeste")), ("SP", ("São Paulo", "Sudeste")),
    ("PR", ("Paraná", "Sul")), ("RS", ("Rio Grande do Sul", "Sul")),
    ("SC", ("Santa Catarina", "Sul")),
])


def regions_of(states):
    """Macro-regions covered by a sequence of UF codes, in canonical order."""
    found = {STATES[uf][1] for uf in states}
    return [r for r in REGIONS if r in found]
