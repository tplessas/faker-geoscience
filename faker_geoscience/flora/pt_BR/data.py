"""Dataset of native Brazilian flora (pt_BR).

Each entry of ``PLANTS`` is a tuple:

    (common_name, scientific_name, family, order, growth_habit, biomes, regions)

* ``biomes``  - biomes where the species occurs naturally.
* ``regions`` - Brazilian macro-regions where the species occurs naturally.
* ``order``/``family`` follow the APG IV classification.

The dataset is curated for generating realistic *test data*. For scientific
use, confirm every record against "Flora e Funga do Brasil"
(https://floradobrasil.jbrj.gov.br), which is the authoritative source.

Adding a species is just adding one line to ``PLANTS``.
"""

# Biomes
AMAZONIA = "Amazônia"
CAATINGA = "Caatinga"
CERRADO = "Cerrado"
MATA_ATLANTICA = "Mata Atlântica"
PAMPA = "Pampa"
PANTANAL = "Pantanal"

BIOMES = (AMAZONIA, CAATINGA, CERRADO, MATA_ATLANTICA, PAMPA, PANTANAL)

# Macro-regions
NORTE = "Norte"
NORDESTE = "Nordeste"
CENTRO_OESTE = "Centro-Oeste"
SUDESTE = "Sudeste"
SUL = "Sul"

REGIONS = (NORTE, NORDESTE, CENTRO_OESTE, SUDESTE, SUL)

_AM, _CA, _CE, _MA, _PA, _PN = (
    AMAZONIA, CAATINGA, CERRADO, MATA_ATLANTICA, PAMPA, PANTANAL,
)
_N, _NE, _CO, _SE, _S = NORTE, NORDESTE, CENTRO_OESTE, SUDESTE, SUL

PLANTS = (
    # ------------------------------------------------------------ Amazônia
    ("Castanheira-do-brasil", "Bertholletia excelsa", "Lecythidaceae", "Ericales", "árvore", (_AM,), (_N, _CO)),
    ("Seringueira", "Hevea brasiliensis", "Euphorbiaceae", "Malpighiales", "árvore", (_AM,), (_N, _CO)),
    ("Açaizeiro", "Euterpe oleracea", "Arecaceae", "Arecales", "palmeira", (_AM,), (_N, _NE)),
    ("Vitória-régia", "Victoria amazonica", "Nymphaeaceae", "Nymphaeales", "planta aquática", (_AM,), (_N,)),
    ("Guaraná", "Paullinia cupana", "Sapindaceae", "Sapindales", "trepadeira", (_AM,), (_N,)),
    ("Cupuaçuzeiro", "Theobroma grandiflorum", "Malvaceae", "Malvales", "árvore", (_AM,), (_N, _NE)),
    ("Sumaúma", "Ceiba pentandra", "Malvaceae", "Malvales", "árvore", (_AM, _MA), (_N, _NE, _SE, _CO)),
    ("Pau-rosa", "Aniba rosaeodora", "Lauraceae", "Laurales", "árvore", (_AM,), (_N,)),
    ("Mogno-brasileiro", "Swietenia macrophylla", "Meliaceae", "Sapindales", "árvore", (_AM,), (_N, _CO)),
    ("Andiroba", "Carapa guianensis", "Meliaceae", "Sapindales", "árvore", (_AM,), (_N,)),
    ("Ucuúba", "Virola surinamensis", "Myristicaceae", "Magnoliales", "árvore", (_AM,), (_N,)),
    ("Maçaranduba", "Manilkara huberi", "Sapotaceae", "Ericales", "árvore", (_AM,), (_N,)),
    ("Angelim-vermelho", "Dinizia excelsa", "Fabaceae", "Fabales", "árvore", (_AM,), (_N,)),
    ("Tucumã", "Astrocaryum aculeatum", "Arecaceae", "Arecales", "palmeira", (_AM,), (_N,)),
    ("Bacaba", "Oenocarpus bacaba", "Arecaceae", "Arecales", "palmeira", (_AM,), (_N,)),
    ("Jambu", "Acmella oleracea", "Asteraceae", "Asterales", "erva", (_AM,), (_N,)),
    ("Sapucaia", "Lecythis pisonis", "Lecythidaceae", "Ericales", "árvore", (_AM, _MA), (_N, _NE, _SE)),
    ("Buriti", "Mauritia flexuosa", "Arecaceae", "Arecales", "palmeira", (_AM, _CE), (_N, _NE, _CO, _SE)),
    ("Mangue-vermelho", "Rhizophora mangle", "Rhizophoraceae", "Malpighiales", "árvore", (_AM, _MA), (_N, _NE, _SE, _S)),
    ("Mangue-branco", "Laguncularia racemosa", "Combretaceae", "Myrtales", "árvore", (_AM, _MA), (_N, _NE, _SE, _S)),

    # ------------------------------------------------------------- Cerrado
    ("Pequizeiro", "Caryocar brasiliense", "Caryocaraceae", "Malpighiales", "árvore", (_CE,), (_CO, _SE, _NE, _N)),
    ("Baru", "Dipteryx alata", "Fabaceae", "Fabales", "árvore", (_CE,), (_CO, _SE)),
    ("Mangaba", "Hancornia speciosa", "Apocynaceae", "Gentianales", "árvore", (_CE, _CA, _MA), (_NE, _CO, _SE, _N)),
    ("Cagaita", "Eugenia dysenterica", "Myrtaceae", "Myrtales", "árvore", (_CE,), (_CO, _SE, _NE)),
    ("Barbatimão", "Stryphnodendron adstringens", "Fabaceae", "Fabales", "árvore", (_CE,), (_CO, _SE, _NE)),
    ("Lobeira", "Solanum lycocarpum", "Solanaceae", "Solanales", "arbusto", (_CE,), (_CO, _SE, _NE)),
    ("Pau-terra", "Qualea grandiflora", "Vochysiaceae", "Myrtales", "árvore", (_CE,), (_CO, _SE, _NE, _N)),
    ("Macaúba", "Acrocomia aculeata", "Arecaceae", "Arecales", "palmeira", (_CE, _PN, _MA, _CA), (_CO, _SE, _NE, _S)),
    ("Candeia", "Eremanthus erythropappus", "Asteraceae", "Asterales", "árvore", (_CE, _MA), (_SE,)),
    ("Canela-de-ema", "Vellozia squalida", "Velloziaceae", "Pandanales", "arbusto", (_CE,), (_CO, _SE)),
    ("Capim-dourado", "Syngonanthus nitens", "Eriocaulaceae", "Poales", "erva", (_CE,), (_N, _NE, _CO, _SE)),
    ("Ipê-do-cerrado", "Handroanthus ochraceus", "Bignoniaceae", "Lamiales", "árvore", (_CE,), (_CO, _SE, _NE, _N)),
    ("Pau-santo", "Kielmeyera coriacea", "Calophyllaceae", "Malpighiales", "árvore", (_CE,), (_CO, _SE, _NE)),
    ("Guariroba", "Syagrus oleracea", "Arecaceae", "Arecales", "palmeira", (_CE, _MA), (_CO, _SE, _NE)),
    ("Araticum", "Annona crassiflora", "Annonaceae", "Magnoliales", "árvore", (_CE,), (_CO, _SE, _NE, _N)),
    ("Cajuzinho-do-cerrado", "Anacardium humile", "Anacardiaceae", "Sapindales", "arbusto", (_CE,), (_CO, _SE, _NE)),
    ("Mama-cadela", "Brosimum gaudichaudii", "Moraceae", "Rosales", "arbusto", (_CE,), (_CO, _SE, _NE, _N)),
    ("Sucupira-preta", "Bowdichia virgilioides", "Fabaceae", "Fabales", "árvore", (_CE, _AM, _CA, _MA), (_CO, _SE, _NE, _N)),
    ("Copaíba", "Copaifera langsdorffii", "Fabaceae", "Fabales", "árvore", (_CE, _MA), (_CO, _SE, _NE, _S)),
    ("Cajueiro", "Anacardium occidentale", "Anacardiaceae", "Sapindales", "árvore", (_CA, _MA, _CE, _AM), (_N, _NE, _CO, _SE)),
    ("Jenipapeiro", "Genipa americana", "Rubiaceae", "Gentianales", "árvore", (_AM, _CE, _MA, _CA, _PN), (_N, _NE, _CO, _SE)),

    # ------------------------------------------------------ Mata Atlântica
    ("Pau-brasil", "Paubrasilia echinata", "Fabaceae", "Fabales", "árvore", (_MA,), (_NE, _SE)),
    ("Palmito-juçara", "Euterpe edulis", "Arecaceae", "Arecales", "palmeira", (_MA,), (_NE, _SE, _S)),
    ("Araucária", "Araucaria angustifolia", "Araucariaceae", "Araucariales", "árvore", (_MA,), (_S, _SE)),
    ("Jacarandá-da-bahia", "Dalbergia nigra", "Fabaceae", "Fabales", "árvore", (_MA,), (_NE, _SE)),
    ("Quaresmeira", "Tibouchina granulosa", "Melastomataceae", "Myrtales", "árvore", (_MA,), (_SE,)),
    ("Pitangueira", "Eugenia uniflora", "Myrtaceae", "Myrtales", "árvore", (_MA, _PA, _CE), (_S, _SE, _NE, _CO)),
    ("Jabuticabeira", "Plinia cauliflora", "Myrtaceae", "Myrtales", "árvore", (_MA,), (_SE,)),
    ("Grumixama", "Eugenia brasiliensis", "Myrtaceae", "Myrtales", "árvore", (_MA,), (_SE, _S)),
    ("Cambuci", "Campomanesia phaea", "Myrtaceae", "Myrtales", "árvore", (_MA,), (_SE,)),
    ("Guabiroba", "Campomanesia xanthocarpa", "Myrtaceae", "Myrtales", "árvore", (_MA, _PA), (_S, _SE)),
    ("Embaúba", "Cecropia pachystachya", "Urticaceae", "Rosales", "árvore", (_MA, _CE, _AM, _CA, _PN), (_N, _NE, _CO, _SE, _S)),
    ("Samambaiaçu", "Dicksonia sellowiana", "Dicksoniaceae", "Cyatheales", "samambaia arborescente", (_MA,), (_S, _SE)),
    ("Bromélia-imperial", "Alcantarea imperialis", "Bromeliaceae", "Poales", "erva", (_MA,), (_SE,)),
    ("Cattleya-labiata", "Cattleya labiata", "Orchidaceae", "Asparagales", "epífita", (_MA,), (_NE,)),
    ("Cedro-rosa", "Cedrela fissilis", "Meliaceae", "Sapindales", "árvore", (_MA, _CE, _AM, _CA), (_N, _NE, _CO, _SE, _S)),
    ("Peroba-rosa", "Aspidosperma polyneuron", "Apocynaceae", "Gentianales", "árvore", (_MA,), (_SE, _S, _CO)),
    ("Jatobá", "Hymenaea courbaril", "Fabaceae", "Fabales", "árvore", (_AM, _CE, _MA, _CA), (_N, _NE, _CO, _SE)),
    ("Guapuruvu", "Schizolobium parahyba", "Fabaceae", "Fabales", "árvore", (_MA,), (_NE, _SE, _S)),
    ("Cabreúva", "Myroxylon peruiferum", "Fabaceae", "Fabales", "árvore", (_MA,), (_SE, _NE)),
    ("Pau-d'alho", "Gallesia integrifolia", "Phytolaccaceae", "Caryophyllales", "árvore", (_MA, _CE), (_SE, _S, _CO, _NE)),
    ("Guanandi", "Calophyllum brasiliense", "Calophyllaceae", "Malpighiales", "árvore", (_MA, _AM, _CE), (_N, _NE, _CO, _SE, _S)),
    ("Aroeira-pimenteira", "Schinus terebinthifolia", "Anacardiaceae", "Sapindales", "árvore", (_MA, _PA, _CE, _CA), (_S, _SE, _NE, _CO)),
    ("Jerivá", "Syagrus romanzoffiana", "Arecaceae", "Arecales", "palmeira", (_MA, _CE, _PA, _PN), (_S, _SE, _CO, _NE)),
    ("Imbuia", "Ocotea porosa", "Lauraceae", "Laurales", "árvore", (_MA,), (_S,)),
    ("Brinco-de-princesa", "Fuchsia regia", "Onagraceae", "Myrtales", "arbusto", (_MA,), (_S, _SE)),
    ("Erva-mate", "Ilex paraguariensis", "Aquifoliaceae", "Aquifoliales", "árvore", (_MA,), (_S, _SE, _CO)),
    ("Ipê-amarelo", "Handroanthus albus", "Bignoniaceae", "Lamiales", "árvore", (_CE, _MA, _CA), (_NE, _CO, _SE, _S)),
    ("Ipê-roxo", "Handroanthus impetiginosus", "Bignoniaceae", "Lamiales", "árvore", (_AM, _CA, _CE, _MA, _PN), (_N, _NE, _CO, _SE)),
    ("Canafístula", "Peltophorum dubium", "Fabaceae", "Fabales", "árvore", (_MA, _CE, _PN), (_S, _SE, _CO, _NE)),

    # ------------------------------------------------------------ Caatinga
    ("Umbuzeiro", "Spondias tuberosa", "Anacardiaceae", "Sapindales", "árvore", (_CA,), (_NE, _SE)),
    ("Mandacaru", "Cereus jamacaru", "Cactaceae", "Caryophyllales", "cacto", (_CA,), (_NE, _SE)),
    ("Xique-xique", "Pilosocereus gounellei", "Cactaceae", "Caryophyllales", "cacto", (_CA,), (_NE, _SE)),
    ("Facheiro", "Pilosocereus pachycladus", "Cactaceae", "Caryophyllales", "cacto", (_CA,), (_NE, _SE)),
    ("Coroa-de-frade", "Melocactus bahiensis", "Cactaceae", "Caryophyllales", "cacto", (_CA,), (_NE,)),
    ("Juazeiro", "Sarcomphalus joazeiro", "Rhamnaceae", "Rosales", "árvore", (_CA,), (_NE, _SE)),
    ("Aroeira-do-sertão", "Myracrodruon urundeuva", "Anacardiaceae", "Sapindales", "árvore", (_CA, _CE, _MA, _PN), (_NE, _CO, _SE)),
    ("Baraúna", "Schinopsis brasiliensis", "Anacardiaceae", "Sapindales", "árvore", (_CA, _CE), (_NE, _SE)),
    ("Catingueira", "Cenostigma pyramidale", "Fabaceae", "Fabales", "árvore", (_CA,), (_NE,)),
    ("Amburana", "Amburana cearensis", "Fabaceae", "Fabales", "árvore", (_CA, _CE, _MA), (_NE, _SE, _CO)),
    ("Macambira", "Bromelia laciniosa", "Bromeliaceae", "Poales", "erva", (_CA,), (_NE,)),
    ("Carnaúba", "Copernicia prunifera", "Arecaceae", "Arecales", "palmeira", (_CA,), (_NE,)),
    ("Pereiro", "Aspidosperma pyrifolium", "Apocynaceae", "Gentianales", "árvore", (_CA,), (_NE, _SE)),
    ("Marmeleiro", "Croton blanchetianus", "Euphorbiaceae", "Malpighiales", "arbusto", (_CA,), (_NE,)),
    ("Jurema-preta", "Mimosa tenuiflora", "Fabaceae", "Fabales", "arbusto", (_CA,), (_NE,)),
    ("Quixabeira", "Sideroxylon obtusifolium", "Sapotaceae", "Ericales", "árvore", (_CA,), (_NE,)),
    ("Angico-vermelho", "Anadenanthera colubrina", "Fabaceae", "Fabales", "árvore", (_CA, _CE, _MA, _PN), (_NE, _CO, _SE)),
    ("Pau-ferro", "Libidibia ferrea", "Fabaceae", "Fabales", "árvore", (_CA, _MA), (_NE, _SE)),

    # --------------------------------------------------------------- Pampa
    ("Grama-forquilha", "Paspalum notatum", "Poaceae", "Poales", "erva", (_PA, _MA), (_S, _SE)),
    ("Capim-caninha", "Andropogon lateralis", "Poaceae", "Poales", "erva", (_PA, _CE, _MA), (_S, _SE, _CO)),
    ("Butiá", "Butia odorata", "Arecaceae", "Arecales", "palmeira", (_PA, _MA), (_S,)),
    ("Corticeira-do-banhado", "Erythrina crista-galli", "Fabaceae", "Fabales", "árvore", (_PA, _MA), (_S, _SE)),
    ("Espinilho", "Vachellia caven", "Fabaceae", "Fabales", "árvore", (_PA,), (_S,)),
    ("Maricá", "Mimosa bimucronata", "Fabaceae", "Fabales", "arbusto", (_PA, _MA), (_S, _SE, _CO)),
    ("Guajuvira", "Cordia americana", "Cordiaceae", "Boraginales", "árvore", (_PA, _MA), (_S, _SE, _CO)),
    ("Umbu", "Phytolacca dioica", "Phytolaccaceae", "Caryophyllales", "árvore", (_PA, _MA), (_S,)),

    # ------------------------------------------------------------ Pantanal
    ("Paratudo", "Tabebuia aurea", "Bignoniaceae", "Lamiales", "árvore", (_PN, _CE, _CA), (_CO, _NE, _SE, _N)),
    ("Aguapé", "Eichhornia crassipes", "Pontederiaceae", "Commelinales", "planta aquática", (_PN, _AM), (_N, _CO)),
    ("Camalote", "Eichhornia azurea", "Pontederiaceae", "Commelinales", "planta aquática", (_PN, _AM, _CE), (_N, _CO, _SE)),
    ("Carandá", "Copernicia alba", "Arecaceae", "Arecales", "palmeira", (_PN,), (_CO,)),
    ("Acuri", "Attalea phalerata", "Arecaceae", "Arecales", "palmeira", (_PN, _AM, _CE), (_CO, _N)),
    ("Cambará", "Vochysia divergens", "Vochysiaceae", "Myrtales", "árvore", (_PN, _AM, _CE), (_CO, _N)),
    ("Pau-de-novato", "Triplaris americana", "Polygonaceae", "Caryophyllales", "árvore", (_PN, _AM, _CE), (_CO, _N)),
    ("Tamboril", "Enterolobium contortisiliquum", "Fabaceae", "Fabales", "árvore", (_PN, _CE, _MA, _CA), (_CO, _SE, _S, _NE)),
)
