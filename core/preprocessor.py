class Preprocessor:
    def clean(self, input_data: str) -> str:
        # Basic cleaning, can be extended with NLP
        return input_data.strip().replace("\n", " ")