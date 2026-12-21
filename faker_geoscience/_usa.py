"""US states and Census regions, shared by the en_US providers."""
from collections import OrderedDict

REGIONS = ("Northeast", "Midwest", "South", "West")

# USPS code -> (state name, Census region)
STATES = OrderedDict([
    ("CT", ("Connecticut", "Northeast")), ("ME", ("Maine", "Northeast")),
    ("MA", ("Massachusetts", "Northeast")),
    ("NH", ("New Hampshire", "Northeast")),
    ("NJ", ("New Jersey", "Northeast")), ("NY", ("New York", "Northeast")),
    ("PA", ("Pennsylvania", "Northeast")),
    ("RI", ("Rhode Island", "Northeast")), ("VT", ("Vermont", "Northeast")),
    ("IL", ("Illinois", "Midwest")), ("IN", ("Indiana", "Midwest")),
    ("IA", ("Iowa", "Midwest")), ("KS", ("Kansas", "Midwest")),
    ("MI", ("Michigan", "Midwest")), ("MN", ("Minnesota", "Midwest")),
    ("MO", ("Missouri", "Midwest")), ("NE", ("Nebraska", "Midwest")),
    ("ND", ("North Dakota", "Midwest")), ("OH", ("Ohio", "Midwest")),
    ("SD", ("South Dakota", "Midwest")), ("WI", ("Wisconsin", "Midwest")),
    ("AL", ("Alabama", "South")), ("AR", ("Arkansas", "South")),
    ("DE", ("Delaware", "South")),
    ("DC", ("District of Columbia", "South")),
    ("FL", ("Florida", "South")), ("GA", ("Georgia", "South")),
    ("KY", ("Kentucky", "South")), ("LA", ("Louisiana", "South")),
    ("MD", ("Maryland", "South")), ("MS", ("Mississippi", "South")),
    ("NC", ("North Carolina", "South")), ("OK", ("Oklahoma", "South")),
    ("SC", ("South Carolina", "South")), ("TN", ("Tennessee", "South")),
    ("TX", ("Texas", "South")), ("VA", ("Virginia", "South")),
    ("WV", ("West Virginia", "South")),
    ("AK", ("Alaska", "West")), ("AZ", ("Arizona", "West")),
    ("CA", ("California", "West")), ("CO", ("Colorado", "West")),
    ("HI", ("Hawaii", "West")), ("ID", ("Idaho", "West")),
    ("MT", ("Montana", "West")), ("NV", ("Nevada", "West")),
    ("NM", ("New Mexico", "West")), ("OR", ("Oregon", "West")),
    ("UT", ("Utah", "West")), ("WA", ("Washington", "West")),
    ("WY", ("Wyoming", "West")),
])


def regions_of(states):
    """Census regions covered by a sequence of state codes, in order."""
    found = {STATES[code][1] for code in states}
    return [r for r in REGIONS if r in found]
