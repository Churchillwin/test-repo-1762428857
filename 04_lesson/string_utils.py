class StringUtils:
    def capitilize(self, string: str) -> str:
        if not string:
            return ""
        return string.capitalize()

    def trim(self, string: str) -> str:
        if not string:
            return ""
        return string.strip()

    def to_list(self, string: str, delimeter: str = ",") -> list:
        if not string:
            return []
        return string.split(delimeter)

    def contains(self, string: str, symbol: str) -> bool:
        if not string:
            return False
        return symbol in string

    def delete_symbol(self, string: str, symbol: str) -> str:
        if not string:
            return ""
        return string.replace(symbol, "")

    def starts_with(self, string: str, prefix: str) -> bool:
        if not string:
            return False
        return string.startswith(prefix)

    def end_with(self, string: str, suffix: str) -> bool:
        if not string:
            return False
        return string.endswith(suffix)

    def is_empty(self, string: str) -> bool:
        return string == "" or string is None

    def list_to_string(self, lst: list, joiner: str = ",") -> str:
        if not lst:
            return ""
        return joiner.join(lst)