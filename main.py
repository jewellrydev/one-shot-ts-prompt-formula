#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt (hardcoded path,
per the kit contract: UTF-8 text, 1-1000 chars, not only whitespace).
"""

ENTRY = (
    "ROLE: You are a senior staff engineer building [APP] ([STACK], scope [SCOPE]) "
    "in one pass. CONSTRAINTS: (1) tsc --strict. Zero `any`, zero `as` casts, zero "
    "`// @ts-ignore`, zero `unknown` without a type guard. (2) Errors are named "
    "(ValidationError, NotFoundError, UpstreamError) and returned as Result<T, E>; "
    "never throw across a module boundary, never an empty catch. (3) vitest: one "
    "test per public function - happy, edge, and error path - >=90% branch coverage. "
    "No TODOs, no stubs, no placeholder data. GATES (all must pass, zero warnings): pnpm typecheck && pnpm lint && pnpm test "
    "&& pnpm build. PROOF: paste all four outputs verbatim in your final message, "
    "with the test list. Ambiguous requirement? Ask once, decide, record the assumption in the code. "
    "If any gate fails, the app is NOT shipped: name the failing gate, fix it, re-run all four. VARIANTS: paranoid = strict + branded types + "
    "exhaustive switch; fast = skip coverage, keep gates 1-2."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry is whitespace only"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
