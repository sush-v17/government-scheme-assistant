def filter_results(docs, query):
    q = query.lower()

    keywords = {
        "pregnant": "pregnancy",
        "girl": "girl",
        "child": "girl",
        "trans": "trans",
        "single": "single"
    }

    selected_category = None
    for key, value in keywords.items():
        if key in q:
            selected_category = value

    if not selected_category:
        return docs

    filtered = []

    for d in docs:
        if selected_category in d.page_content.lower():
            filtered.append(d)

    return filtered if filtered else docs