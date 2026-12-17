"""Spanish names and rubrical vocabulary for the shared iCalendar resolver."""
from __future__ import annotations

from dataclasses import replace
from datetime import date
import re

WORKS = {
    "work.luis-de-leon.de-los-nombres-de-cristo":
        ("Fray Luis de León", "De los nombres de Cristo", "Spiritual Author"),
    "work.augustine.de-civitate-dei":
        ("San Agustín de Hipona", "La ciudad de Dios", "Church Father and Doctor of the Church"),
    "work.teresa-of-avila.libro-de-la-vida":
        ("Santa Teresa de Jesús", "Libro de la vida", "Doctor of the Church"),
}
EDITIONS = {
    "roman-1962": "Misal Romano, edición típica de 1962",
    "postconciliar": "Misal Romano, tercera edición típica de 2002, reimpresión enmendada de 2008",
}
RIGHTS = (
    " Guía del Calendario Romano General. Consulten el Ordo anual de su diócesis. "
    "Notas biográficas de Triptych (CC BY 4.0). Textos históricos de dominio público."
)


def profile_in_spanish(profile):
    if profile.calendar == "roman-1962":
        name = "Misal Romano de 1962"
        suffix = "Calendario Romano General"
        description = (
            "La Epifanía se celebra el 6 de enero. La Ascensión y el Corpus Christi se celebran "
            "en jueves. Incluye la celebración principal, las conmemoraciones y las Misas adicionales."
        )
    else:
        epiphany, ascension, corpus = profile.territory
        dates = (
            "Epifanía en domingo" if epiphany.endswith("sunday") else "Epifanía el 6 de enero",
            "Ascensión en domingo" if ascension.endswith("sunday") else "Ascensión en jueves",
            "Corpus Christi en domingo" if corpus.endswith("sunday") else "Corpus Christi en jueves",
        )
        rule = {
            "postconciliar-universal": "fechas universales",
            "postconciliar-sunday-transfers": "traslados al domingo",
        }.get(profile.id, ", ".join(dates))
        name = f"Misal Romano posconciliar — {rule}"
        suffix = f"Calendario Romano General ({rule})"
        description = (
            f"{dates[0]}, {dates[1]} y {dates[2]}. Incluye la celebración principal, las memorias "
            "libres, las conmemoraciones de Cuaresma y las Misas adicionales."
        )
    return replace(profile, language="es-US", label=name, calname_suffix=suffix, description=description)


CATEGORIES = {
    "PRIMARY,LITURGICAL-DAY": "PRINCIPAL,DÍA LITÚRGICO",
    "SECONDARY,COMMEMORATION": "SECUNDARIA,CONMEMORACIÓN",
    "SECONDARY,OPTIONAL-MEMORIAL": "SECUNDARIA,MEMORIA LIBRE",
    "SECONDARY,ADDITIONAL-MASS": "SECUNDARIA,MISA ADICIONAL",
    "SECONDARY,REDUCED-MEMORIAL": "SECUNDARIA,CONMEMORACIÓN DE CUARESMA",
}
RANKS = {
    **{f"Class {n}": f"{n} clase" for n in ("I", "II", "III", "IV")},
    "Commemoration of All the Faithful Departed": "Conmemoración de todos los fieles difuntos",
    "Feast": "Fiesta",
    "Feast of the Lord": "Fiesta del Señor",
    "Lenten Commemoration": "Conmemoración de Cuaresma",
    "Obligatory Memorial": "Memoria obligatoria",
    "Ordinary Commemoration": "Conmemoración ordinaria",
    "Privileged Commemoration": "Conmemoración privilegiada",
    "Privileged Weekday": "Feria privilegiada",
    "Sacred Paschal Triduum": "Triduo Pascual",
    "Solemnity": "Solemnidad",
    "Sunday": "Domingo",
    "Weekday": "Feria",
    "Additional Mass": "Misa adicional",
    "Attached Commemoration": "Conmemoración inseparable",
    "Commemoration": "Conmemoración",
    "Optional Commemoration (Lent)": "Conmemoración libre en Cuaresma",
    "Optional Memorial": "Memoria libre",
}
SEASONS = {
    "advent": "Adviento",
    "christmas": "Navidad",
    "christmastide": "Navidad",
    "epiphanytide": "Tiempo de Epifanía",
    "septuagesima": "Septuagésima",
    "lent": "Cuaresma",
    "passiontide": "Tiempo de Pasión",
    "holy-week": "Semana Santa",
    "triduum": "Triduo Pascual",
    "easter": "Tiempo pascual",
    "paschaltide": "Tiempo pascual",
    "after-pentecost": "Tiempo después de Pentecostés",
    "ordinary-time": "Tiempo Ordinario",
    "solemnities-of-the-lord": "Solemnidades del Señor",
}

DAYS = dict(zip(
    ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"),
    ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"),
))
WEEKS = (
    "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII "
    "XXIV XXV XXVI XXVII XXVIII XXIX XXX XXXI XXXII XXXIII XXXIV"
).split()
FIXED = {
    "sunday-within-octave-of-nativity": "Domingo dentro de la octava de Navidad",
    "second-sunday-after-nativity": "II domingo después de Navidad",
    "mass-of-the-first-sunday-after-epiphany": "I domingo después de la Epifanía",
    "mass-of-the-first-sunday-after-pentecost": "I domingo después de Pentecostés",
    "last-sunday-after-pentecost": "XXIV y último domingo después de Pentecostés",
    "septuagesima": "Domingo de Septuagésima",
    "sexagesima": "Domingo de Sexagésima",
    "quinquagesima": "Domingo de Quincuagésima",
    "low-sunday": "Domingo in albis (Cuasimodo)",
    "implied:advent-feria-early": "Feria de Adviento",
    "implied:advent-feria-late": "Feria mayor de Adviento",
    "implied:christmas-octave-day": "Octava de la Natividad del Señor",
    "commemoration:greater-litanies": "Letanías mayores",
}


def seasonal_title(key: str, profile) -> str:
    """Name the selected formulary. Its key and transfer option come from calendar-days."""
    if key in FIXED:
        return FIXED[key]
    if key.startswith("advent-december-"):
        return f"{key.split('-')[2]} de diciembre" + (", Misa de la mañana" if key.endswith("-24") else "")
    if key.startswith("christmas-december-"):
        ordinal = {"29": "Quinto", "30": "Sexto", "31": "Séptimo"}[key[-2:]]
        return f"{ordinal} día de la octava de Navidad"
    if key.startswith("christmas-january-"):
        day = int(key.split("-")[2])
        if day < 7 or key.endswith("-transferred-epiphany"):
            return f"{day} de enero (feria de Navidad)"
        if "epiphany-transferred-to-sunday" in profile.territory:
            return f"{tuple(DAYS.values())[day - 7]} después de la Epifanía"
        return f"{day} de enero (feria después de la Epifanía)"
    if key.endswith("-after-ash-wednesday"):
        return DAYS[key.split("-")[0]] + " después de Ceniza"
    if "-ember-" in key:
        season, weekday = key.split("-ember-")
        name = {"advent": "Adviento", "lent-1": "Cuaresma", "pentecost": "Pentecostés",
                "september": "septiembre"}[season]
        return f"{DAYS[weekday]} de las témporas de {name}"
    if key.startswith("resumed-epiphany-"):
        return f"{WEEKS[int(key[-1]) - 1]} domingo después de la Epifanía, trasladado después de Pentecostés"
    match = re.fullmatch(r"(ot|advent|lent|easter|epiphany|pentecost)-(\d+)(?:-([a-z]+))?", key)
    if match:
        season, number, weekday = match.groups()
        week = WEEKS[int(number) - 1]
        period = {
            "ot": "del Tiempo Ordinario", "advent": "de Adviento", "lent": "de Cuaresma",
            "easter": "después de Pascua" if profile.calendar == "roman-1962" else "de Pascua",
            "epiphany": "después de la Epifanía", "pentecost": "después de Pentecostés",
        }[season]
        if weekday:
            return f"{DAYS[weekday]} de la {week} semana {period}"
        if key in ("ot-1", "ot-34"):
            return f"{week} semana {period}"
        name = f"{week} domingo {period}"
        if key == "easter-2" and profile.calendar == "postconciliar":
            name += " o de la Divina Misericordia"
        if key in ("advent-3", "lent-4"):
            name += " (Gaudete)" if key == "advent-3" else " (Laetare)"
        return name
    season, _, weekday = key.partition("-")
    if weekday in DAYS:
        suffix = {"passion": "de la semana de Pasión", "holy": "Santo",
                  "easter": "de la octava de Pascua", "pentecost": "de la octava de Pentecostés"}
        return f"{DAYS[weekday]} {suffix[season]}"
    raise ValueError(f"No Spanish calendar title for {profile.id}: {key}")


def implied_feria(day: date, key: str, title: str) -> tuple[str, str]:
    weekday = tuple(DAYS.values())[day.weekday()]
    special = {
        "octava-nativitatis-domini": "del tiempo de Navidad (Misa del 1 de enero)",
        "epiphania-domini": "después de la Epifanía",
        "ascension": "del tiempo de la Ascensión (Misa de la Ascensión)",
    }
    sunday = re.sub("^Domingo ", "domingo ", title)
    suffix = special.get(key, f"después del {sunday}")
    label = "Misa del día" if key in special else "Misa del domingo anterior"
    return f"{weekday} {suffix}", f"{label}: {title} (Rúbricas generales del Misal Romano, n. 299)."
