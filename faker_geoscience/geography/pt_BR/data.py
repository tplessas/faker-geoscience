"""Brazilian mountains, peaks, ranges and plateaus (pt_BR).

Each entry of ``MOUNTAINS`` is ``(name, kind, states)`` where ``states`` are
UF codes. Regions are derived from the states (see ``faker_geoscience._brazil``).

Curated for generating realistic *test data*; confirm against IBGE before
using it for anything official.
"""

MOUNTAINS = (
    # Norte
    ("Pico da Neblina", "pico", ("AM",)),
    ("Pico 31 de Março", "pico", ("AM",)),
    ("Monte Roraima", "monte", ("RR",)),
    ("Serra Pacaraima", "serra", ("RR",)),
    ("Serra do Tumucumaque", "serra", ("AP", "PA")),
    ("Serra do Navio", "serra", ("AP",)),
    ("Serra dos Carajás", "serra", ("PA",)),
    ("Serra do Cachimbo", "serra", ("PA", "MT")),
    ("Serra Geral do Tocantins", "serra", ("TO", "BA")),
    # Nordeste
    ("Chapada Diamantina", "chapada", ("BA",)),
    ("Pico do Barbado", "pico", ("BA",)),
    ("Pico das Almas", "pico", ("BA",)),
    ("Serra da Capivara", "serra", ("PI",)),
    ("Serra da Ibiapaba", "serra", ("CE", "PI")),
    ("Chapada do Araripe", "chapada", ("CE", "PE", "PI")),
    ("Maciço de Baturité", "maciço", ("CE",)),
    ("Pico Alto", "pico", ("CE",)),
    ("Pedra da Galinha Choca", "monólito", ("CE",)),
    ("Serra da Meruoca", "serra", ("CE",)),
    ("Serra da Borborema", "serra", ("PB", "PE", "RN", "AL")),
    ("Pico do Jabre", "pico", ("PB",)),
    ("Pico do Cabugi", "pico", ("RN",)),
    ("Serra de Itabaiana", "serra", ("SE",)),
    # Centro-Oeste
    ("Chapada dos Veadeiros", "chapada", ("GO",)),
    ("Serra dos Pireneus", "serra", ("GO",)),
    ("Chapada dos Guimarães", "chapada", ("MT",)),
    ("Serra do Roncador", "serra", ("MT",)),
    ("Serra da Bodoquena", "serra", ("MS",)),
    # Sudeste
    ("Pico da Bandeira", "pico", ("MG", "ES")),
    ("Serra do Caparaó", "serra", ("MG", "ES")),
    ("Pico das Agulhas Negras", "pico", ("RJ", "MG")),
    ("Maciço do Itatiaia", "maciço", ("RJ", "MG")),
    ("Pico dos Marins", "pico", ("SP", "MG")),
    ("Serra da Mantiqueira", "serra", ("SP", "MG", "RJ")),
    ("Serra do Mar", "serra", ("PR", "SC", "SP", "RJ", "ES")),
    ("Serra dos Órgãos", "serra", ("RJ",)),
    ("Dedo de Deus", "pico", ("RJ",)),
    ("Pedra do Sino", "pico", ("RJ",)),
    ("Pedra da Gávea", "monólito", ("RJ",)),
    ("Pão de Açúcar", "morro", ("RJ",)),
    ("Morro do Corcovado", "morro", ("RJ",)),
    ("Pico da Tijuca", "pico", ("RJ",)),
    ("Serra da Bocaina", "serra", ("SP", "RJ")),
    ("Pico do Jaraguá", "pico", ("SP",)),
    ("Pedra do Baú", "monólito", ("SP",)),
    ("Serra de Paranapiacaba", "serra", ("SP",)),
    ("Serra do Espinhaço", "serra", ("MG", "BA")),
    ("Serra do Cipó", "serra", ("MG",)),
    ("Serra da Canastra", "serra", ("MG",)),
    ("Serra do Curral", "serra", ("MG",)),
    ("Serra da Piedade", "serra", ("MG",)),
    ("Pico do Itacolomi", "pico", ("MG",)),
    ("Pico do Itambé", "pico", ("MG",)),
    # Sul
    ("Pico Paraná", "pico", ("PR",)),
    ("Pico do Marumbi", "pico", ("PR",)),
    ("Serra Geral", "serra", ("RS", "SC")),
    ("Serra do Rio do Rastro", "serra", ("SC",)),
    ("Serra do Tabuleiro", "serra", ("SC",)),
    ("Serra Gaúcha", "serra", ("RS",)),
)
