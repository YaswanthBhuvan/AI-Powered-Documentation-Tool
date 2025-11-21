class Formatter:
    def format(self, text: str) -> str:
        return (
            "=== Documentation ===\n"
            f"{text}\n"
            "====================="
        )