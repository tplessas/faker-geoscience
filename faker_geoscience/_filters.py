"""Helpers shared by the locale providers to resolve optional filters."""
import unicodedata


def normalize(text):
    """Lowercase, strip accents and unify separators.

    'Mata Atlântica', 'mata_atlantica' and 'MATA-ATLANTICA' are all
    normalized to 'mata atlantica'.
    """
    decomposed = unicodedata.normalize("NFKD", str(text))
    stripped = "".join(c for c in decomposed if not unicodedata.combining(c))
    lowered = stripped.lower().replace("_", " ").replace("-", " ")
    return " ".join(lowered.split())


def build_lookup(canonical_values, aliases=None):
    """Map normalized spellings to the canonical value.

    ``aliases`` is an optional ``{canonical: [other spellings]}`` dict.
    """
    lookup = {normalize(v): v for v in canonical_values}
    for canonical, others in (aliases or {}).items():
        for other in others:
            lookup[normalize(other)] = canonical
    return lookup


def resolve(value, lookup, kind):
    """Turn a user supplied str (or iterable of str) into a set of canonical
    names. ``None`` means "no filter" and is returned as is.
    """
    if value is None:
        return None
    values = [value] if isinstance(value, str) else list(value)
    resolved = set()
    for item in values:
        try:
            resolved.add(lookup[normalize(item)])
        except KeyError:
            raise ValueError(
                "Unknown {} {!r}. Valid options: {}".format(
                    kind, item, ", ".join(sorted(set(lookup.values())))
                )
            )
    return resolved
