# Design Patterns

| Pattern | What it means in one line | Idea for this app |
|---|---|---|
| **Strategy** | Swap one algorithm for another behind the same call. | `reports.py`: a text chart and an image chart as two interchangeable "renderers" used by `build_report` and `save_chart_image`. |
| **Factory Method** | One function decides which object to create. | `reports.py`: `make_chart(kind)` returns the right chart object, and `build_report` or `save_chart_image` uses it. |
| **Observer** | Objects subscribe and are told when something happens. | `habits.py`: a small event class. `mark_done` tells its listeners (for example a counter of marks) after every successful mark. |
| **Singleton** | Exactly one shared instance of a class. | `analytics.py`: one `Clock` object that returns today's date, and every analytics function asks it. (It must give the real date every time it is asked, because the checker works with dates relative to today.) Do **not** keep the file path in a Singleton: `load_data(path)` and `save_data(data, path)` get a different path in every call. |

> **Important note:** you will need to self-study this topic.

---

## Pattern 1: Observer

**Which pattern and where:** Observer. The class `MarkEvents` in `habits.py` (Role B) has `subscribe`, `unsubscribe` and `notify`. The shared object is `mark_events`. The contract function `mark_done` uses it: after a successful mark, it calls `mark_events.notify(habit_id, date)`.

**Problem it solves:** other parts of the app may want to react when a habit is marked done, for example to print a message or count marks. With Observer, they register a function with `subscribe`. `mark_done` calls `notify` after a successful mark and does not need to know who is listening. Currently, the unit and integration tests use their own listeners to check this behaviour.

**How it works:** 
- `subscribe` refuses listeners that are not callable or are already subscribed. 
- `unsubscribe` removes a listener and returns `False` if it was not added.
- `notify` calls every listener. If one listener raises an error, `notify` catches and prints it, so `mark_done` and the other listeners still work.
- A listener is called only after a real, successful mark. A failed mark (unknown id, bad date, future date, duplicate date) tells nobody.

**What would be harder without it:** `mark_done` would have to call each interested part directly. Every new reaction would mean editing `mark_done`, and `habits.py` would depend on the other modules, which the contract does not allow.

**Checker:** `python check_contract.py all full` still passes (result: 99 passed, 0 failed).

**Tests:** `test_habits.py` (27 tests) checks that a listener is called after a successful mark and not after a failed one, that `subscribe` refuses non-callable and duplicate listeners, and that a failing listener does not break `mark_done` or the other listeners. `test_integration_B.py` checks that a listener sees only real marks, not a duplicate.

---
## Pattern 2

**Which pattern and where:** Strategy Pattern in `reports.py` by Role D, implemented using `ChartStrategy`, `TextChartStrategy`, and `ImageChartStrategy`.

**Problem it solves:** It separates chart-rendering methods from the main report logic. This allows the application to generate charts in different formats, such as text-based charts and PNG images, without mixing their implementation.

**What would be harder without it:** The chart-rendering code would be more tightly connected to the report functions. Adding or modifying a chart format would require changing existing code, making it harder to maintain and test.

**Checker:** `python check_contract.py all full` still passes (result: **All test cases passed**)

