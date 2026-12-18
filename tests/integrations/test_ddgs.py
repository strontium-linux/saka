from saka.integrations.ddgs import search_web


def test_search_web():
    result = search_web("sapporo city subway")
    print(result)
