class AssertUtils:
    @staticmethod
    def assert_equals(actual, expected, context: str = "") -> None:
        assert actual == expected, (
            f"[{context}] Expected '{expected}', but got '{actual}'"
        )

    @staticmethod
    def assert_contains(substring: str, full_text: str, context: str = "") -> None:
        assert substring in full_text, (
            f"[{context}] Expected '{substring}' to be contained in '{full_text}'"
        )

    @staticmethod
    def assert_true(condition: bool, message: str) -> None:
        assert condition, f"Assertion failed: {message}"
