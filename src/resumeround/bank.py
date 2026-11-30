# Each entry is (question, what a good answer covers).
Entry = tuple[str, str]

TECHNICAL: dict[str, list[Entry]] = {
    "Python": [
        (
            "What is the difference between a list, a tuple and a set, and when would you "
            "pick each?",
            "Lists are ordered and mutable, tuples ordered and immutable, sets unordered and "
            "unique. Mentions fast membership tests and tuples as dictionary keys.",
        ),
        (
            "What is a generator, and why use one instead of building a list?",
            "Lazy evaluation with yield, low memory for large data, one pass only.",
        ),
    ],
    "SQL": [
        (
            "What is the difference between an INNER JOIN and a LEFT JOIN? Give an example.",
            "Inner keeps only matching rows; left keeps every left row with NULLs when there "
            "is no match. A concrete two-table example.",
        ),
        (
            "How does an index speed up a query, and what does it cost?",
            "Avoids scanning the whole table; costs storage and slows writes. Index columns "
            "used often in filters and joins.",
        ),
    ],
    "JavaScript": [
        (
            "What does `this` refer to in a regular function compared with an arrow function?",
            "Regular functions get `this` from how they are called; arrow functions capture it "
            "from the surrounding scope.",
        ),
        (
            "How do promises and async/await help with asynchronous code?",
            "Avoids callback nesting, clearer error handling with try/catch, the event loop "
            "keeps running while waiting.",
        ),
    ],
    "React": [
        (
            "When does a React component re-render, and how can you avoid unnecessary renders?",
            "State or prop changes and parent renders; memoisation, stable keys, lifting or "
            "splitting state.",
        ),
        (
            "What is the difference between state and props?",
            "Props are inputs from the parent and read-only; state is owned by the component "
            "and changes over time.",
        ),
    ],
    "FastAPI": [
        (
            "How does FastAPI validate request data, and what do Pydantic models do?",
            "Type hints plus Pydantic models validate and parse input, return clear 422 "
            "errors, and generate the API docs.",
        ),
        (
            "When does it matter whether an endpoint is sync or async?",
            "Async helps with waiting on I/O; blocking calls inside async endpoints stall the "
            "event loop.",
        ),
    ],
    "Docker": [
        (
            "What is the difference between a Docker image and a container?",
            "An image is a read-only template; a container is a running instance of it.",
        ),
        (
            "Why would you use a multi-stage build?",
            "Keeps build tools out of the final image, giving smaller and safer images.",
        ),
    ],
    "Git": [
        (
            "What is the difference between merge and rebase?",
            "Merge keeps history and adds a merge commit; rebase rewrites commits onto a new "
            "base for a linear history. Avoid rebasing shared branches.",
        ),
        (
            "How do you undo a commit that has already been pushed?",
            "Revert creates a new commit that undoes it and is safe on shared branches; reset "
            "rewrites history.",
        ),
    ],
    "PostgreSQL": [
        (
            "What is a transaction, and what do the ACID properties guarantee?",
            "Atomicity, consistency, isolation and durability, with an example such as a money "
            "transfer.",
        ),
        (
            "How would you find out why a query is slow?",
            "EXPLAIN ANALYZE, spotting sequential scans, adding the right index, checking "
            "row counts.",
        ),
    ],
    "REST APIs": [
        (
            "What makes an API RESTful, and how do you choose HTTP status codes?",
            "Resources and URLs, standard methods, statelessness; 2xx success, 4xx client "
            "errors, 5xx server errors.",
        ),
        (
            "How would you design pagination for a list endpoint?",
            "Limit and offset or cursor-based, stable ordering, trade-offs on large tables.",
        ),
    ],
    "Machine learning": [
        (
            "What is overfitting, and how do you detect and reduce it?",
            "Good on training data but poor on new data; a validation split, regularisation, "
            "more data, simpler models.",
        ),
        (
            "Why can accuracy be a misleading metric?",
            "Class imbalance; precision, recall, F1, or error measures that match the real "
            "cost of mistakes.",
        ),
    ],
    "Java": [
        (
            "What is the difference between an interface and an abstract class?",
            "Interfaces define a contract with multiple inheritance; abstract classes can hold "
            "state and shared code.",
        ),
        (
            "How does garbage collection work at a high level?",
            "Unreachable objects are reclaimed automatically; generations; why you cannot rely "
            "on exact timing.",
        ),
    ],
    "Data structures": [
        (
            "When would you use a hash map instead of an array?",
            "Fast lookup by key in about O(1), versus index access or scanning; the cost is "
            "memory and no ordering.",
        ),
        (
            "How does searching a sorted array differ from an unsorted one?",
            "Binary search in O(log n) versus a linear O(n) scan; sorting has its own cost.",
        ),
    ],
}

GENERIC_TECHNICAL: Entry = (
    "You list {skill}. Describe a task where you used it and one problem you ran into.",
    "A specific task, what went wrong, how it was debugged, and what was learned.",
)

PROJECT: list[Entry] = [
    (
        "Walk me through {title}: what problem did it solve, and what was your part?",
        "A clear problem and user, the person's own contribution compared with the team's, "
        "and one concrete result.",
    ),
    (
        "What was the hardest technical decision in {title}, and what would you change if you "
        "built it again?",
        "A real trade-off with the options considered, why one was chosen, and honest reflection.",
    ),
]

BEHAVIOURAL: list[Entry] = [
    (
        "Tell me about a time you had to learn something quickly to finish a task.",
        "Situation, what they did to learn, and the result. Shows how they learn, not just "
        "that they did.",
    ),
    (
        "Describe a disagreement in a team and how it was resolved.",
        "Listens to the other view, uses facts, reaches an outcome, and does not blame anyone.",
    ),
    (
        "Tell me about a bug or mistake you caused and what you did about it.",
        "Owns it, fixes it, and says what changed so it does not happen again.",
    ),
]
