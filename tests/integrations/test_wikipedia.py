from saka.integrations.wikipedia import search_wikipedia


def test_search_wikipedia():
    result = search_wikipedia("Sapporo Municipal Subway")
    print(f"Wiki result: {result}")
