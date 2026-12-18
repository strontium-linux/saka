import wikipediaapi

wiki_wiki = wikipediaapi.Wikipedia(user_agent="SakaVA/1.0", language="en")


def search_wikipedia(query: str) -> str | None:
    page = wiki_wiki.page(query)
    if not page.exists():
        return None
    return page.summary
