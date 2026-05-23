from __future__ import annotations

import argparse
from typing import List

from .kb_engine import Predicate, backward_chain, forward_chain, load_kb, parse_predicate


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AgroInsight knowledge base demo")
    parser.add_argument("--facts", default="data/knowledge_base.json", help="Path to KB JSON")
    parser.add_argument("--add", action="append", default=[], help="Add a fact, e.g. symptom(maize,yellow_leaves)")
    parser.add_argument("--forward", action="store_true", help="Run forward chaining")
    parser.add_argument("--backward", action="store_true", help="Run backward chaining")
    parser.add_argument("--query", help="Query predicate, e.g. diagnosis(maize,?issue)")
    parser.add_argument("--demo", action="store_true", help="Load a simple demo fact set")
    return parser.parse_args()


def demo_facts() -> List[Predicate]:
    return [
        parse_predicate("crop(maize)"),
        parse_predicate("symptom(maize,yellow_leaves)"),
        parse_predicate("symptom(maize,stunted_growth)"),
        parse_predicate("temperature(high)"),
        parse_predicate("soil_moisture(low)"),
    ]


def main() -> None:
    args = parse_args()
    facts, rules = load_kb(args.facts)

    if args.demo:
        facts.extend(demo_facts())

    for item in args.add:
        facts.append(parse_predicate(item))

    if args.forward:
        all_facts, trace = forward_chain(facts, rules)
        print("Derived facts:")
        for fact in sorted({str(f) for f in all_facts}):
            print(f"- {fact}")
        if trace:
            print("\nExplanations:")
            for rule_name, fact in trace:
                print(f"- {fact} via {rule_name}")

    if args.backward and args.query:
        goal = parse_predicate(args.query)
        solutions = backward_chain(goal, facts, rules)
        if not solutions:
            print("No proof found.")
            return
        print("Solutions:")
        for solution in solutions:
            if not solution:
                print("- proven with no bindings")
            else:
                bindings = ", ".join(f"{k}={v}" for k, v in solution.items())
                print(f"- {bindings}")

    if not args.forward and not (args.backward and args.query):
        print("No action requested. Use --forward or --backward with --query.")


if __name__ == "__main__":
    main()
