def apply_guardrails(response: str) -> str:
    if not response.strip():
        return "No relevant schemes found."

    if len(response) > 1500:
        return response[:1500]

    return response