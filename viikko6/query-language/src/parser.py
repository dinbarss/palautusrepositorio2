import re

from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(r"\s*(>=|=|<|[A-Za-z_][A-Za-z_0-9]*|\d+)")


class _Parser:
    def __init__(self, query):
        self._tokens = self._tokenize(query)
        self._position = 0

    def parse(self):
        if not self._tokens:
            raise ValueError("Query cannot be empty")

        alternatives = [self._parse_conjunction()]
        while self._peek() == "or":
            self._take()
            alternatives.append(self._parse_conjunction())

        if self._position != len(self._tokens):
            raise ValueError(f"Unexpected token: {self._peek()}")

        if len(alternatives) == 1:
            return alternatives[0].build()
        return QueryBuilder().one_of(*alternatives).build()

    def _parse_conjunction(self):
        query = QueryBuilder()
        query = self._add_condition(query, self._parse_condition())

        while self._peek() == "and":
            self._take()
            query = self._add_condition(query, self._parse_condition())

        return query

    def _parse_condition(self):
        attribute = self._take_identifier()
        operator = self._take()

        if attribute == "team":
            if operator != "=":
                raise ValueError("Team conditions must use '='")
            return ("team", "=", self._take_identifier())

        if operator not in (">=", "<"):
            raise ValueError(f"Unsupported operator: {operator}")

        value = self._take()
        if not value.isdigit():
            raise ValueError(f"Expected an integer, got: {value}")

        return (attribute, operator, int(value))

    @staticmethod
    def _add_condition(query, condition):
        attribute, operator, value = condition
        if attribute == "team":
            return query.plays_in(value)
        if operator == ">=":
            return query.has_at_least(value, attribute)
        return query.has_fewer_than(value, attribute)

    def _take_identifier(self):
        token = self._take()
        if not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", token) or token in (
            "and",
            "or",
        ):
            raise ValueError(f"Expected an identifier, got: {token}")
        return token

    def _take(self):
        if self._position >= len(self._tokens):
            raise ValueError("Unexpected end of query")
        token = self._tokens[self._position]
        self._position += 1
        return token

    def _peek(self):
        if self._position >= len(self._tokens):
            return None
        return self._tokens[self._position]

    @staticmethod
    def _tokenize(query):
        tokens = []
        position = 0
        while position < len(query):
            if query[position:].isspace():
                break

            match = _TOKEN_PATTERN.match(query, position)
            if match is None:
                raise ValueError(f"Invalid query syntax at position {position}")

            tokens.append(match.group(1))
            position = match.end()

        return tokens


def parse(query):
    return _Parser(query).parse()
