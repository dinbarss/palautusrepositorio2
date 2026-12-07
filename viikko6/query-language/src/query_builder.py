from matchers import All, And, HasAtLeast, HasFewerThan, Or, PlaysIn


class QueryBuilder:
    def __init__(self, matchers=()):
        self._matchers = matchers

    def _with_matcher(self, matcher):
        return QueryBuilder((*self._matchers, matcher))

    def plays_in(self, team):
        return self._with_matcher(PlaysIn(team))

    def has_at_least(self, value, attribute):
        return self._with_matcher(HasAtLeast(value, attribute))

    def has_fewer_than(self, value, attribute):
        return self._with_matcher(HasFewerThan(value, attribute))

    def one_of(self, *queries):
        alternatives = (query.build() for query in queries)
        return self._with_matcher(Or(*alternatives))

    def build(self):
        if not self._matchers:
            return All()
        return And(*self._matchers)
