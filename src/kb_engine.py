from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


@dataclass(frozen=True)
class Predicate:
    name: str
    args: Tuple[str, ...]

    def __str__(self) -> str:
        return f"{self.name}({','.join(self.args)})"


def parse_predicate(text: str) -> Predicate:
    text = text.strip()
    if "(" not in text or not text.endswith(")"):
        raise ValueError(f"Invalid predicate: {text}")
    name, arg_text = text[:-1].split("(", 1)
    name = name.strip()
    args = tuple(a.strip() for a in arg_text.split(",") if a.strip())
    if not name or any(" " in a for a in args):
        raise ValueError(f"Invalid predicate: {text}")
    return Predicate(name=name, args=args)


def is_var(token: str) -> bool:
    return token.startswith("?")


def unify(pattern: Predicate, fact: Predicate, bindings: Dict[str, str]) -> Optional[Dict[str, str]]:
    if pattern.name != fact.name or len(pattern.args) != len(fact.args):
        return None
    new_bindings = dict(bindings)
    for p_arg, f_arg in zip(pattern.args, fact.args):
        if is_var(p_arg):
            bound = new_bindings.get(p_arg)
            if bound is None:
                new_bindings[p_arg] = f_arg
            elif bound != f_arg:
                return None
        else:
            if p_arg != f_arg:
                return None
    return new_bindings


def apply_bindings(pred: Predicate, bindings: Dict[str, str]) -> Predicate:
    args = tuple(bindings.get(a, a) for a in pred.args)
    return Predicate(pred.name, args)


def load_kb(path: str) -> Tuple[List[Predicate], List[Dict[str, object]]]:
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    facts = [parse_predicate(p) for p in data.get("facts", [])]
    rules = []
    for rule in data.get("rules", []):
        rules.append(
            {
                "name": rule.get("name", "rule"),
                "if": [parse_predicate(p) for p in rule.get("if", [])],
                "then": parse_predicate(rule.get("then", "")),
            }
        )
    return facts, rules


def forward_chain(
    facts: Iterable[Predicate], rules: Sequence[Dict[str, object]]
) -> Tuple[List[Predicate], List[Tuple[str, Predicate]]]:
    known = set(facts)
    added = True
    trace: List[Tuple[str, Predicate]] = []
    while added:
        added = False
        for rule in rules:
            if_preds: List[Predicate] = rule["if"]  # type: ignore[assignment]
            then_pred: Predicate = rule["then"]  # type: ignore[assignment]
            for bindings in _match_all(if_preds, list(known)):
                candidate = apply_bindings(then_pred, bindings)
                if candidate not in known:
                    known.add(candidate)
                    trace.append((rule.get("name", "rule"), candidate))
                    added = True
    return list(known), trace


def _match_all(
    patterns: Sequence[Predicate], facts: Sequence[Predicate]
) -> List[Dict[str, str]]:
    bindings_list = [dict()]
    for pattern in patterns:
        next_bindings: List[Dict[str, str]] = []
        for bindings in bindings_list:
            for fact in facts:
                unified = unify(pattern, fact, bindings)
                if unified is not None:
                    next_bindings.append(unified)
        bindings_list = next_bindings
    return bindings_list


def backward_chain(
    goal: Predicate,
    facts: Sequence[Predicate],
    rules: Sequence[Dict[str, object]],
    max_depth: int = 10,
) -> List[Dict[str, str]]:
    return _bc_or(goal, facts, rules, dict(), 0, max_depth)


def _bc_or(
    goal: Predicate,
    facts: Sequence[Predicate],
    rules: Sequence[Dict[str, object]],
    bindings: Dict[str, str],
    depth: int,
    max_depth: int,
) -> List[Dict[str, str]]:
    if depth > max_depth:
        return []
    solutions: List[Dict[str, str]] = []

    grounded_goal = apply_bindings(goal, bindings)
    for fact in facts:
        unified = unify(grounded_goal, fact, bindings)
        if unified is not None:
            solutions.append(unified)

    for rule in rules:
        then_pred: Predicate = rule["then"]  # type: ignore[assignment]
        unified = unify(then_pred, grounded_goal, bindings)
        if unified is None:
            continue
        for result in _bc_and(rule["if"], facts, rules, unified, depth + 1, max_depth):  # type: ignore[arg-type]
            solutions.append(result)
    return solutions


def _bc_and(
    goals: Sequence[Predicate],
    facts: Sequence[Predicate],
    rules: Sequence[Dict[str, object]],
    bindings: Dict[str, str],
    depth: int,
    max_depth: int,
) -> List[Dict[str, str]]:
    if not goals:
        return [bindings]
    first, rest = goals[0], goals[1:]
    solutions: List[Dict[str, str]] = []
    for b in _bc_or(first, facts, rules, bindings, depth, max_depth):
        solutions.extend(_bc_and(rest, facts, rules, b, depth, max_depth))
    return solutions
