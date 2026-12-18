from ddgs import DDGS


def search_web(query: str) -> str:
    try:
        results = DDGS(timeout=5).text(query, region="us-en", safesearch="off")

        result = results[0]
        if result is None:
            return "Sorry, I couldn't find any information on the web for that"

        title = result["title"]
        body = result["body"]
        final_response = f"Here's what i found for {title} on the web. {body}"

        return final_response
    except Exception as e:
        print(e)
        return "Sorry, I couldn't find any information on the web for that"
