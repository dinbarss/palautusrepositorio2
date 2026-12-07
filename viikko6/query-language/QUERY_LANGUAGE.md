# Query language

The query-language project can filter players either with `QueryBuilder` calls
or by parsing a query string. A parsed query is a matcher accepted by
`Statistics.matches()`.

## Syntax

A query consists of one or more conditions. Conditions can be joined with the
lowercase keywords `and` and `or`; `and` has higher precedence than `or`.

```text
query        ::= conjunction ("or" conjunction)*
conjunction  ::= condition ("and" condition)*
condition    ::= "team" "=" identifier
               | identifier ">=" integer
               | identifier "<" integer
```

Examples of conditions:

```text
team = NYR
goals >= 10
goals < 20
```

Use `and` to require every condition in a group:

```text
team = NYR and goals >= 10 and goals < 20
```

Use `or` for alternatives. Each side can contain its own `and` conditions:

```text
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

This is interpreted as `(team = PHI and assists >= 10 and goals < 10) or
(team = EDM and points >= 50)`. Parentheses are explanatory here; they are not
part of the supported query syntax.

Identifiers start with an ASCII letter or underscore and may contain letters,
digits, or underscores. Team names use identifier syntax. Numeric values are
non-negative integers. Whitespace may separate tokens. Operators are limited
to `=`, `>=`, and `<` in the forms shown above; the keywords are lowercase.
Malformed or unsupported query syntax raises `ValueError`.

Attribute names are passed to the existing matchers, which read them from each
player with `getattr`. For example, `points` is provided by the `Player` model
as goals plus assists. Parsing does not check whether an attribute exists on a
player.

## Using `parse`

Import `parse` from `parser.py`, then pass its result to `Statistics.matches`:

```python
from parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")

for player in stats.matches(matcher):
    print(player)
```

For the example NHL data, the result is:

```text
Alexis Lafrenière    NYR          17 + 28 = 45
Jonny Brodzinski     NYR          12 + 7  = 19
Adam Fox             NYR          10 + 51 = 61
```

## How parsing is structured

`parse(query)` creates a small `_Parser` in `parser.py`. The parser tokenizes
the input, parses each condition, and builds one `QueryBuilder` per conjunction
group. If the query contains `or`, it combines those groups with
`QueryBuilder.one_of()`. The builder creates the existing matcher objects;
matching behavior remains in `matchers.py`.

The precedence for the two-branch example is:

```mermaid
flowchart TD
    Q["Query"] --> OR["OR: alternatives"]
    OR --> LEFT["AND group"]
    OR --> RIGHT["AND group"]
    LEFT --> L1["team = PHI"]
    LEFT --> L2["assists >= 10"]
    LEFT --> L3["goals < 10"]
    RIGHT --> R1["team = EDM"]
    RIGHT --> R2["points >= 50"]
```

The components involved in evaluating a string query are:

```mermaid
flowchart LR
    S["parse(query)"] --> P["_Parser: tokenize and parse"]
    P --> QB["QueryBuilder: compose conditions"]
    QB --> M["Matcher tree"]
    M --> SM["Statistics.matches(matcher)"]
    SM --> T["matcher.test(player)"]
    T --> PLAYER["Matching player results"]
```

The matcher tree uses `And` for conditions within a group and `Or` for
alternative groups. Leaf matchers such as `PlaysIn`, `HasAtLeast`, and
`HasFewerThan` implement the individual comparisons. `Statistics.matches()`
iterates over players and keeps those for which the matcher returns `True`.
