from markupsafe import Markup


def render(fragment: str) -> str:
    return str(Markup(fragment))
