"""Native flora of the United States (en_US).

Each entry of ``PLANTS`` is a tuple:

    (common_name, scientific_name, family, order, growth_habit, biomes, regions)

* ``biomes``  - EPA Level I ecoregions where the species occurs naturally.
* ``regions`` - US Census regions where the species occurs naturally.
* ``family``/``order`` follow APG IV (and Christenhusz for conifers).

Curated for generating realistic *test data*. For scientific use, confirm
against USDA PLANTS (https://plants.usda.gov) or Plants of the World Online.
"""

# Biomes (EPA Level I ecoregions, plus a Hawaiian tropical forest)
NORTHERN_FORESTS = "Northern Forests"
EASTERN_FORESTS = "Eastern Temperate Forests"
GREAT_PLAINS = "Great Plains"
DESERTS = "North American Deserts"
NW_MOUNTAINS = "Northwestern Forested Mountains"
MARINE_WEST_COAST = "Marine West Coast Forest"
MEDITERRANEAN_CA = "Mediterranean California"
TAIGA = "Taiga"
TUNDRA = "Tundra"
TROPICAL_FORESTS = "Tropical Wet Forests"

BIOMES = (
    NORTHERN_FORESTS, EASTERN_FORESTS, GREAT_PLAINS, DESERTS, NW_MOUNTAINS,
    MARINE_WEST_COAST, MEDITERRANEAN_CA, TAIGA, TUNDRA, TROPICAL_FORESTS,
)

# Census regions
NORTHEAST, MIDWEST, SOUTH, WEST = "Northeast", "Midwest", "South", "West"
REGIONS = (NORTHEAST, MIDWEST, SOUTH, WEST)

_NF, _EF, _GP, _DE, _NW, _MW, _MC, _TA, _TU, _TR = BIOMES
_NE, _MI, _S, _W = REGIONS

PLANTS = (
    # --------------------------------------------- Eastern Temperate Forests
    ("White oak", "Quercus alba", "Fagaceae", "Fagales", "tree", (_EF,), (_NE, _MI, _S)),
    ("Northern red oak", "Quercus rubra", "Fagaceae", "Fagales", "tree", (_EF, _NF), (_NE, _MI, _S)),
    ("Live oak", "Quercus virginiana", "Fagaceae", "Fagales", "tree", (_EF,), (_S,)),
    ("Sugar maple", "Acer saccharum", "Sapindaceae", "Sapindales", "tree", (_NF, _EF), (_NE, _MI, _S)),
    ("Red maple", "Acer rubrum", "Sapindaceae", "Sapindales", "tree", (_EF, _NF), (_NE, _MI, _S)),
    ("American beech", "Fagus grandifolia", "Fagaceae", "Fagales", "tree", (_EF, _NF), (_NE, _MI, _S)),
    ("Tulip tree", "Liriodendron tulipifera", "Magnoliaceae", "Magnoliales", "tree", (_EF,), (_NE, _MI, _S)),
    ("Southern magnolia", "Magnolia grandiflora", "Magnoliaceae", "Magnoliales", "tree", (_EF,), (_S,)),
    ("Flowering dogwood", "Cornus florida", "Cornaceae", "Cornales", "tree", (_EF,), (_NE, _MI, _S)),
    ("Eastern redbud", "Cercis canadensis", "Fabaceae", "Fabales", "tree", (_EF, _GP), (_NE, _MI, _S)),
    ("Sassafras", "Sassafras albidum", "Lauraceae", "Laurales", "tree", (_EF,), (_NE, _MI, _S)),
    ("American sycamore", "Platanus occidentalis", "Platanaceae", "Proteales", "tree", (_EF,), (_NE, _MI, _S)),
    ("American holly", "Ilex opaca", "Aquifoliaceae", "Aquifoliales", "tree", (_EF,), (_NE, _S)),
    ("Pawpaw", "Asimina triloba", "Annonaceae", "Magnoliales", "tree", (_EF,), (_NE, _MI, _S)),
    ("Eastern white pine", "Pinus strobus", "Pinaceae", "Pinales", "tree", (_NF, _EF), (_NE, _MI, _S)),
    ("Longleaf pine", "Pinus palustris", "Pinaceae", "Pinales", "tree", (_EF,), (_S,)),
    ("Eastern hemlock", "Tsuga canadensis", "Pinaceae", "Pinales", "tree", (_NF, _EF), (_NE, _MI, _S)),
    ("Bald cypress", "Taxodium distichum", "Cupressaceae", "Cupressales", "tree", (_EF,), (_S, _MI)),
    ("Mountain laurel", "Kalmia latifolia", "Ericaceae", "Ericales", "shrub", (_EF,), (_NE, _S)),
    ("Eastern purple coneflower", "Echinacea purpurea", "Asteraceae", "Asterales", "herb", (_EF, _GP), (_MI, _S)),
    ("Black-eyed Susan", "Rudbeckia hirta", "Asteraceae", "Asterales", "herb", (_EF, _GP, _NF), (_NE, _MI, _S)),
    ("Common milkweed", "Asclepias syriaca", "Apocynaceae", "Gentianales", "herb", (_EF, _GP, _NF), (_NE, _MI, _S)),
    ("Virginia creeper", "Parthenocissus quinquefolia", "Vitaceae", "Vitales", "vine", (_EF,), (_NE, _MI, _S)),
    ("Spanish moss", "Tillandsia usneoides", "Bromeliaceae", "Poales", "epiphyte", (_EF,), (_S,)),
    ("Venus flytrap", "Dionaea muscipula", "Droseraceae", "Caryophyllales", "herb", (_EF,), (_S,)),
    ("Purple pitcher plant", "Sarracenia purpurea", "Sarraceniaceae", "Ericales", "herb", (_NF, _EF), (_NE, _MI, _S)),
    ("Eastern prickly pear", "Opuntia humifusa", "Cactaceae", "Caryophyllales", "cactus", (_EF, _GP), (_NE, _MI, _S)),

    # ------------------------------------------------------ Northern Forests
    ("Paper birch", "Betula papyrifera", "Betulaceae", "Fagales", "tree", (_NF, _TA, _NW), (_NE, _MI, _W)),
    ("Balsam fir", "Abies balsamea", "Pinaceae", "Pinales", "tree", (_NF, _TA), (_NE, _MI)),
    ("Northern white cedar", "Thuja occidentalis", "Cupressaceae", "Cupressales", "tree", (_NF,), (_NE, _MI)),

    # ---------------------------------------------------------- Great Plains
    ("Big bluestem", "Andropogon gerardii", "Poaceae", "Poales", "grass", (_GP, _EF), (_NE, _MI, _S, _W)),
    ("Little bluestem", "Schizachyrium scoparium", "Poaceae", "Poales", "grass", (_GP, _EF), (_NE, _MI, _S, _W)),
    ("Switchgrass", "Panicum virgatum", "Poaceae", "Poales", "grass", (_GP, _EF), (_NE, _MI, _S, _W)),
    ("Buffalograss", "Bouteloua dactyloides", "Poaceae", "Poales", "grass", (_GP,), (_MI, _S, _W)),
    ("Blue grama", "Bouteloua gracilis", "Poaceae", "Poales", "grass", (_GP, _DE), (_MI, _S, _W)),
    ("Prairie coneflower", "Ratibida columnifera", "Asteraceae", "Asterales", "herb", (_GP,), (_MI, _S, _W)),
    ("Purple prairie clover", "Dalea purpurea", "Fabaceae", "Fabales", "herb", (_GP,), (_MI, _S, _W)),
    ("Prairie smoke", "Geum triflorum", "Rosaceae", "Rosales", "herb", (_GP, _NF), (_NE, _MI, _W)),
    ("Eastern cottonwood", "Populus deltoides", "Salicaceae", "Malpighiales", "tree", (_GP, _EF), (_NE, _MI, _S, _W)),
    ("Common sunflower", "Helianthus annuus", "Asteraceae", "Asterales", "herb", (_GP, _DE), (_MI, _S, _W)),
    ("Texas bluebonnet", "Lupinus texensis", "Fabaceae", "Fabales", "herb", (_GP, _EF), (_S,)),
    ("Indian blanket", "Gaillardia pulchella", "Asteraceae", "Asterales", "herb", (_GP, _EF), (_S,)),
    ("Soapweed yucca", "Yucca glauca", "Asparagaceae", "Asparagales", "shrub", (_GP,), (_MI, _S, _W)),

    # ------------------------------------------------ North American Deserts
    ("Saguaro", "Carnegiea gigantea", "Cactaceae", "Caryophyllales", "cactus", (_DE,), (_W,)),
    ("Joshua tree", "Yucca brevifolia", "Asparagaceae", "Asparagales", "tree", (_DE,), (_W,)),
    ("Creosote bush", "Larrea tridentata", "Zygophyllaceae", "Zygophyllales", "shrub", (_DE,), (_W, _S)),
    ("Ocotillo", "Fouquieria splendens", "Fouquieriaceae", "Ericales", "shrub", (_DE,), (_W, _S)),
    ("Compass barrel cactus", "Ferocactus wislizeni", "Cactaceae", "Caryophyllales", "cactus", (_DE,), (_W, _S)),
    ("Desert marigold", "Baileya multiradiata", "Asteraceae", "Asterales", "herb", (_DE,), (_W, _S)),
    ("Big sagebrush", "Artemisia tridentata", "Asteraceae", "Asterales", "shrub", (_DE, _NW, _GP), (_W,)),
    ("Honey mesquite", "Prosopis glandulosa", "Fabaceae", "Fabales", "tree", (_DE, _GP), (_W, _S)),
    ("Engelmann's prickly pear", "Opuntia engelmannii", "Cactaceae", "Caryophyllales", "cactus", (_DE,), (_W, _S)),
    ("Brittlebush", "Encelia farinosa", "Asteraceae", "Asterales", "shrub", (_DE,), (_W,)),
    ("Blue palo verde", "Parkinsonia florida", "Fabaceae", "Fabales", "tree", (_DE,), (_W,)),
    ("Teddy bear cholla", "Cylindropuntia bigelovii", "Cactaceae", "Caryophyllales", "cactus", (_DE,), (_W,)),

    # --------------------------------------- Northwestern Forested Mountains
    ("Douglas fir", "Pseudotsuga menziesii", "Pinaceae", "Pinales", "tree", (_NW, _MW), (_W,)),
    ("Ponderosa pine", "Pinus ponderosa", "Pinaceae", "Pinales", "tree", (_NW,), (_W, _MI)),
    ("Lodgepole pine", "Pinus contorta", "Pinaceae", "Pinales", "tree", (_NW,), (_W,)),
    ("Engelmann spruce", "Picea engelmannii", "Pinaceae", "Pinales", "tree", (_NW,), (_W,)),
    ("Subalpine fir", "Abies lasiocarpa", "Pinaceae", "Pinales", "tree", (_NW,), (_W,)),
    ("Whitebark pine", "Pinus albicaulis", "Pinaceae", "Pinales", "tree", (_NW,), (_W,)),
    ("Western larch", "Larix occidentalis", "Pinaceae", "Pinales", "tree", (_NW,), (_W,)),
    ("Giant sequoia", "Sequoiadendron giganteum", "Cupressaceae", "Cupressales", "tree", (_NW,), (_W,)),
    ("Quaking aspen", "Populus tremuloides", "Salicaceae", "Malpighiales", "tree", (_NW, _NF, _TA), (_W, _MI, _NE)),
    ("Colorado blue columbine", "Aquilegia coerulea", "Ranunculaceae", "Ranunculales", "herb", (_NW,), (_W,)),
    ("Wyoming paintbrush", "Castilleja linariifolia", "Orobanchaceae", "Lamiales", "herb", (_NW, _DE), (_W,)),
    ("Glacier lily", "Erythronium grandiflorum", "Liliaceae", "Liliales", "herb", (_NW,), (_W,)),
    ("Bitterroot", "Lewisia rediviva", "Montiaceae", "Caryophyllales", "herb", (_NW,), (_W,)),
    ("Beargrass", "Xerophyllum tenax", "Melanthiaceae", "Liliales", "herb", (_NW, _MW), (_W,)),

    # --------------------------------------------- Marine West Coast Forest
    ("Coast redwood", "Sequoia sempervirens", "Cupressaceae", "Cupressales", "tree", (_MW, _MC), (_W,)),
    ("Sitka spruce", "Picea sitchensis", "Pinaceae", "Pinales", "tree", (_MW, _TA), (_W,)),
    ("Western hemlock", "Tsuga heterophylla", "Pinaceae", "Pinales", "tree", (_MW,), (_W,)),
    ("Western red cedar", "Thuja plicata", "Cupressaceae", "Cupressales", "tree", (_MW, _NW), (_W,)),
    ("Bigleaf maple", "Acer macrophyllum", "Sapindaceae", "Sapindales", "tree", (_MW, _MC), (_W,)),
    ("Vine maple", "Acer circinatum", "Sapindaceae", "Sapindales", "tree", (_MW,), (_W,)),
    ("Red alder", "Alnus rubra", "Betulaceae", "Fagales", "tree", (_MW,), (_W,)),
    ("Pacific dogwood", "Cornus nuttallii", "Cornaceae", "Cornales", "tree", (_MW, _MC), (_W,)),
    ("Oregon grape", "Mahonia aquifolium", "Berberidaceae", "Ranunculales", "shrub", (_MW, _NW), (_W,)),
    ("Salal", "Gaultheria shallon", "Ericaceae", "Ericales", "shrub", (_MW,), (_W,)),
    ("Western sword fern", "Polystichum munitum", "Dryopteridaceae", "Polypodiales", "fern", (_MW,), (_W,)),

    # ------------------------------------------------ Mediterranean California
    ("California poppy", "Eschscholzia californica", "Papaveraceae", "Ranunculales", "herb", (_MC,), (_W,)),
    ("Coast live oak", "Quercus agrifolia", "Fagaceae", "Fagales", "tree", (_MC,), (_W,)),
    ("Valley oak", "Quercus lobata", "Fagaceae", "Fagales", "tree", (_MC,), (_W,)),
    ("Toyon", "Heteromeles arbutifolia", "Rosaceae", "Rosales", "shrub", (_MC,), (_W,)),
    ("California buckeye", "Aesculus californica", "Sapindaceae", "Sapindales", "tree", (_MC,), (_W,)),
    ("Common manzanita", "Arctostaphylos manzanita", "Ericaceae", "Ericales", "shrub", (_MC, _NW), (_W,)),
    ("California sagebrush", "Artemisia californica", "Asteraceae", "Asterales", "shrub", (_MC,), (_W,)),
    ("White sage", "Salvia apiana", "Lamiaceae", "Lamiales", "shrub", (_MC, _DE), (_W,)),
    ("Monterey cypress", "Hesperocyparis macrocarpa", "Cupressaceae", "Cupressales", "tree", (_MC,), (_W,)),
    ("Torrey pine", "Pinus torreyana", "Pinaceae", "Pinales", "tree", (_MC,), (_W,)),
    ("California bay laurel", "Umbellularia californica", "Lauraceae", "Laurales", "tree", (_MC, _MW), (_W,)),

    # ------------------------------------------------------- Taiga and Tundra
    ("Black spruce", "Picea mariana", "Pinaceae", "Pinales", "tree", (_TA, _NF), (_W, _NE, _MI)),
    ("White spruce", "Picea glauca", "Pinaceae", "Pinales", "tree", (_TA, _NF), (_W, _NE, _MI)),
    ("Tamarack", "Larix laricina", "Pinaceae", "Pinales", "tree", (_TA, _NF), (_NE, _MI, _W)),
    ("Fireweed", "Chamaenerion angustifolium", "Onagraceae", "Myrtales", "herb", (_TA, _TU, _NW, _NF), (_W, _NE, _MI)),
    ("Labrador tea", "Rhododendron groenlandicum", "Ericaceae", "Ericales", "shrub", (_TA, _TU, _NF), (_W, _NE, _MI)),
    ("Cloudberry", "Rubus chamaemorus", "Rosaceae", "Rosales", "herb", (_TU, _TA, _NF), (_W, _NE)),
    ("Arctic willow", "Salix arctica", "Salicaceae", "Malpighiales", "shrub", (_TU,), (_W,)),
    ("Mountain avens", "Dryas octopetala", "Rosaceae", "Rosales", "shrub", (_TU, _NW), (_W,)),
    ("White arctic mountain heather", "Cassiope tetragona", "Ericaceae", "Ericales", "shrub", (_TU,), (_W,)),
    ("Alpine forget-me-not", "Myosotis alpestris", "Boraginaceae", "Boraginales", "herb", (_TU, _NW), (_W,)),

    # ---------------------------------------------------------------- Hawaii
    ("Ohia lehua", "Metrosideros polymorpha", "Myrtaceae", "Myrtales", "tree", (_TR,), (_W,)),
    ("Koa", "Acacia koa", "Fabaceae", "Fabales", "tree", (_TR,), (_W,)),
    ("Hapuu", "Cibotium glaucum", "Cibotiaceae", "Cyatheales", "fern", (_TR,), (_W,)),
)
