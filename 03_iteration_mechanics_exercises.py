"""
ITERATION MECHANICS EXERCISES
=============================

Topic: How For Loops and Iteration Work Under the Hood

This explores the INTERNAL MECHANICS of iteration:
- How for loops work at the bytecode level
- The iter(callable, sentinel) form
- When computations happen in generators vs comprehensions
- Where the iterator protocol shows up implicitly in Python

Understanding these mechanics reveals Python's elegant design and
explains behaviors that seem mysterious until you understand the protocol.
"""


# ============================================================================
# EXERCISE 3.1: Deconstructing the For Loop
# ============================================================================
"""
CONCEPT: What happens inside a for loop (the actual implementation)
EUREKA MOMENT: "THAT'S what's happening behind the scenes!"

Problem:
--------
Every for loop follows this pattern:
1. Call iter() on the iterable to get an iterator
2. Repeatedly call next() on the iterator
3. Catch StopIteration to know when to stop

Understanding this mechanical process is key to mastering iteration.
You can replicate any for loop manually.
"""

print("=" * 70)
print("EXERCISE 3.1: Deconstructing the For Loop")
print("=" * 70)

# Example 1: Simple for loop and its manual equivalent
data = [1, 2, 3, 4, 5]

print("\n[STANDARD FOR LOOP]")
print("for item in data:")
print("    print(item)")
print("\nOutput:")
for item in data:
    print(item)

print("\n[MANUAL EQUIVALENT - What Python actually does]")
print("iterator = iter(data)")
print("while True:")
print("    try:")
print("        item = next(iterator)")
print("        print(item)")
print("    except StopIteration:")
print("        break")
print("\nOutput:")
iterator = iter(data)
while True:
    try:
        item = next(iterator)
        print(item)
    except StopIteration:
        break

# Example 2: Enumerate as manual iteration
print("\n\n[FOR LOOP WITH ENUMERATE]")
print("for i, value in enumerate(['a', 'b', 'c']):")
print("    print(f'{i}: {value}')")
print("\nOutput:")
for i, value in enumerate(['a', 'b', 'c']):
    print(f"{i}: {value}")

print("\n[MANUAL EQUIVALENT]")
print("iterator = iter(enumerate(['a', 'b', 'c']))")
print("while True:")
print("    try:")
print("        i, value = next(iterator)")
print("        print(f'{i}: {value}')")
print("    except StopIteration:")
print("        break")
print("\nOutput:")
iterator = iter(enumerate(['a', 'b', 'c']))
while True:
    try:
        i, value = next(iterator)
        print(f"{i}: {value}")
    except StopIteration:
        break

# Example 3: Nested for loops
print("\n\n[NESTED FOR LOOPS]")
print("for x in [1, 2]:")
print("    for y in ['a', 'b']:")
print("        print(f'{x}{y}')")
print("\nOutput:")
for x in [1, 2]:
    for y in ['a', 'b']:
        print(f"{x}{y}")

print("\n[MANUAL EQUIVALENT - Notice the nesting!]")
print("x_iterator = iter([1, 2])")
print("while True:")
print("    try:")
print("        x = next(x_iterator)")
print("        y_iterator = iter(['a', 'b'])")
print("        while True:")
print("            try:")
print("                y = next(y_iterator)")
print("                print(f'{x}{y}')")
print("            except StopIteration:")
print("                break")
print("    except StopIteration:")
print("        break")
print("\nOutput:")
x_iterator = iter([1, 2])
while True:
    try:
        x = next(x_iterator)
        y_iterator = iter(['a', 'b'])
        while True:
            try:
                y = next(y_iterator)
                print(f"{x}{y}")
            except StopIteration:
                break
    except StopIteration:
        break

# Challenge: What happens with exception in the loop?
print("\n\n[CHALLENGE: Exception Handling Inside Loop]")
def get_items():
    yield 1
    yield 2
    raise ValueError("Problem!")
    yield 3

print("for item in get_items():")
print("    print(item)")
print("\nOutput:")
try:
    for item in get_items():
        print(item)
except ValueError as e:
    print(f"(Exception caught outside loop: {e})")

print("\n[INSIGHT] A for loop is syntactic sugar for iter()/next().")
print("          Knowing the mechanics helps you understand edge cases")
print("          and write more efficient code.")


# ============================================================================
# EXERCISE 3.2: The iter() Two-Argument Mystery
# ============================================================================
"""
CONCEPT: iter(callable, sentinel) - creating iterators from functions
EUREKA MOMENT: "Wait, iter() can do THAT?!"

Problem:
--------
Most people only know iter(iterable). But iter() has a secret second form:
    iter(callable, sentinel)

This repeatedly calls callable() until it returns sentinel, then stops.
It's elegant, functional, and rarely used (which is why it surprises people).
"""

print("\n\n" + "=" * 70)
print("EXERCISE 3.2: The iter() Two-Argument Mystery")
print("=" * 70)

import random
random.seed(42)

# Example 1: Rolling a die until you get a 6
def roll_die():
    """Roll a die (1-6). Used with iter(callable, sentinel)."""
    result = random.randint(1, 6)
    return result

print("\n[EXAMPLE 1: Roll Until Six]")
print("rolls = iter(roll_die, 6)")
print("for roll in rolls:")
print("    print(f'Rolled: {roll}')")
print("\nOutput:")
rolls = iter(roll_die, 6)
for roll in rolls:
    print(f"Rolled: {roll}")
print("Got a 6! Iterator stopped.")

# Example 2: Reading lines until blank
print("\n\n[EXAMPLE 2: Read Until Blank Line]")

class LineReader:
    def __init__(self, lines):
        self.lines = lines
        self.index = 0

    def read_line(self):
        if self.index < len(self.lines):
            line = self.lines[self.index]
            self.index += 1
            return line
        return ''

print("Creating an iterator that reads until empty string:")
reader = LineReader(['Hello', 'World', 'Python', '', 'ignored', 'also ignored'])
line_iterator = iter(reader.read_line, '')
print("Lines read:")
for line in line_iterator:
    print(f"  {line}")
print("(Empty string triggered StopIteration)")

# Example 3: Comparing with traditional approaches
print("\n\n[COMPARISON: Different Approaches to Same Problem]")

def get_user_input():
    """Simulated user input."""
    inputs = ['apple', 'banana', 'quit']
    for item in inputs:
        return item

print("Approach 1: Traditional while loop")
print("while True:")
print("    item = get_item()")
print("    if item == sentinel:")
print("        break")
print("    process(item)")

print("\nApproach 2: Sentinel-based iteration (iter form)")
print("for item in iter(get_item, sentinel):")
print("    process(item)")

# Example 4: Creating a reusable counter with iter()
print("\n\n[EXAMPLE 3: Using iter() with a Class]")

class Counter:
    def __init__(self):
        self.count = 0

    def __call__(self):
        self.count += 1
        return self.count

print("count_to_5 = iter(Counter(), 5)")
counter = Counter()
count_to_5 = iter(counter, 5)
print(f"Values: {list(count_to_5)}")

# Example 5: File reading (classic use case)
print("\n\n[EXAMPLE 4: File Reading Pattern]")
print("# Real files have a read() method that returns '' at EOF")
print("# Iterator pattern:")
print("with open('file.txt') as f:")
print("    for line in iter(f.readline, ''):")
print("        process(line)")

# Example 6: Why this is functional and elegant
print("\n\n[WHY THIS IS ELEGANT]")
print("1. No need to write a custom iterator class")
print("2. Works with any callable")
print("3. Sentinel value is clear and explicit")
print("4. Integrates seamlessly with for loops")
print("5. More functional/declarative than while loops")

# Challenge: Create your own callable iterator
print("\n\n[CHALLENGE: Creating a Callable Iterator]")

class RandomWalker:
    """Generates a random walk (Brownian motion)."""
    def __init__(self, start=0):
        self.position = start

    def __call__(self):
        """Move randomly up or down."""
        self.position += random.choice([-1, 1])
        return self.position

walker = RandomWalker()
# Walk until we reach -5 or +5
walk = iter(walker, -5)  # Could also use 5
steps = list(walk)
print(f"Random walk: {steps}")
print(f"Final position: {steps[-1] if steps else 'stayed at 0'}")

print("\n[INSIGHT] iter(callable, sentinel) is a powerful but overlooked")
print("          feature that enables elegant functional programming")
print("          patterns in Python.")


# ============================================================================
# EXERCISE 3.3: Generator Expression Dissection
# ============================================================================
"""
CONCEPT: Lazy evaluation timing in generators vs comprehensions
EUREKA MOMENT: "When does this actually run?!"

Problem:
--------
Generator expressions (x for x in data) and list comprehensions [x for x in data]
look similar, but their evaluation timing is COMPLETELY different.

This has profound implications for:
- Memory usage
- Side effects and when they happen
- Debugging
- Performance
"""

print("\n\n" + "=" * 70)
print("EXERCISE 3.3: Generator Expression Dissection")
print("=" * 70)

# Track when functions are called
call_log = []

def process(x):
    """A function that logs when it's called."""
    call_log.append(x)
    print(f"Processing {x}...")
    return x * 2

# Experiment 1: List comprehension (eager evaluation)
print("\n[LIST COMPREHENSION - All at once (eager)]")
print("[process(x) for x in [1, 2, 3]]")
call_log = []
print("Creating list comprehension...")
result_list = [process(x) for x in [1, 2, 3]]
print(f"After creation: {len(call_log)} calls logged")
print(f"Result: {result_list}")

# Experiment 2: Generator expression (lazy evaluation)
print("\n\n[GENERATOR EXPRESSION - On demand (lazy)]")
print("(process(x) for x in [1, 2, 3])")
call_log = []
print("Creating generator expression...")
result_gen = (process(x) for x in [1, 2, 3])
print(f"After creation: {len(call_log)} calls logged")
print(f"Generator type: {type(result_gen)}")

print("\nGetting first item...")
first = next(result_gen)
print(f"After first next(): {len(call_log)} calls logged")
print(f"First item: {first}")

print("\nGetting remaining items...")
remaining = list(result_gen)
print(f"After consuming rest: {len(call_log)} calls logged")
print(f"Remaining: {remaining}")

# Experiment 3: The hidden evaluation order issue
print("\n\n[GOTCHA: Late Binding in Comprehensions]")

# List comprehension - evaluates lazily in unusual ways
funcs = [lambda: x for x in range(5)]
print(f"List of lambdas: {[f() for f in funcs]}")
print("^ All lambdas reference the SAME x (last value = 4)")

# Generator expression - same issue!
gen_funcs = (lambda: x for x in range(5))
print(f"Generator of lambdas: {[f() for f in gen_funcs]}")
print("^ Same issue! All reference x=4")

# The fix: Use default arguments
def make_func(x):
    return lambda: x

better_funcs = [make_func(x) for x in range(5)]
print(f"Fixed version: {[f() for f in better_funcs]}")
print("^ Now each lambda has its own x value")

# Experiment 4: Generator efficiency with large datasets
print("\n\n[MEMORY EFFICIENCY]")
print("Suppose we have 1,000,000 numbers:")
print()
print("List comprehension: [x*x for x in range(1000000)]")
print("  - Computes ALL 1 million squares")
print("  - Stores all in memory simultaneously")
print("  - ~40MB of memory")
print()
print("Generator expression: (x*x for x in range(1000000))")
print("  - Computes squares on demand")
print("  - Only ONE square in memory at a time")
print("  - ~40 bytes of memory")

# Experiment 5: When generator expressions are consumed
print("\n\n[WHEN GENERATORS ARE CONSUMED]")

call_log = []
gen = (process(x) for x in [10, 20, 30])

print("Created generator - no processing yet")
print(f"Processing log: {call_log}")

print("\nConvert to list (forces evaluation):")
result = list(gen)
print(f"Processing log: {call_log}")

print("\nTry to iterate again:")
result2 = list(gen)
print(f"Result: {result2}")
print(f"(Generator was already exhausted!)")

# Experiment 6: Nested generators
print("\n\n[NESTED GENERATORS]")

def outer_gen():
    """Generator that yields from inner generators."""
    for i in range(2):
        print(f"  Outer: creating inner for i={i}")
        inner = (f"{i}-{j}" for j in range(2))
        for item in inner:
            print(f"    Yielding: {item}")
            yield item

print("Creating nested generator structure:")
nested = outer_gen()
print("\nConsuming items:")
for item in nested:
    print(f"Got: {item}")

print("\n[INSIGHT] Generator expressions are lazy. Comprehensions are eager.")
print("          Understanding this distinction is critical for:")
print("          - Writing efficient code")
print("          - Debugging unexpected behavior")
print("          - Understanding when side effects occur")


# ============================================================================
# EXERCISE 3.4: The Hidden Iterator Protocol
# ============================================================================
"""
CONCEPT: The iterator protocol appears everywhere in Python
EUREKA MOMENT: "It's ALL iterators everywhere!"

Problem:
--------
The iterator protocol doesn't just apply to for loops.
It's used (often invisibly) in:
- Unpacking (a, b, c = iterable)
- Extended unpacking (first, *rest = iterable)
- Function arguments (*args unpacking)
- Comprehensions and generator expressions
- Membership testing (x in iterable)
- Built-in functions (any(), all(), sum(), max(), etc.)
"""

print("\n\n" + "=" * 70)
print("EXERCISE 3.4: The Hidden Iterator Protocol")
print("=" * 70)

class VerboseIterator:
    """Iterator that logs every call."""
    def __init__(self, data, name=""):
        self.data = data
        self.index = 0
        self.name = name

    def __iter__(self):
        print(f"[{self.name}] __iter__() called")
        return self

    def __next__(self):
        print(f"[{self.name}] __next__() called (index={self.index})")
        if self.index < len(self.data):
            result = self.data[self.index]
            self.index += 1
            return result
        print(f"[{self.name}] Raising StopIteration")
        raise StopIteration

# Scenario 1: Unpacking
print("\n[SCENARIO 1: UNPACKING]")
print("Code: a, b, c = iterator")
vi1 = VerboseIterator([1, 2, 3], "unpack")
a, b, c = vi1
print(f"Result: a={a}, b={b}, c={c}")
print("(Note: Stops after getting exactly 3 items)")

# Scenario 2: Extended unpacking
print("\n\n[SCENARIO 2: EXTENDED UNPACKING]")
print("Code: first, *rest, last = iterator")
vi2 = VerboseIterator([10, 20, 30, 40], "extended")
first, *rest, last = vi2
print(f"Result: first={first}, rest={rest}, last={last}")
print("(Note: Needs to scan to the end to find last)")

# Scenario 3: Function unpacking
print("\n\n[SCENARIO 3: FUNCTION ARGUMENT UNPACKING]")
print("Code: function(*iterator)")

def takes_three(x, y, z):
    return f"{x}+{y}+{z}"

vi3 = VerboseIterator([100, 200, 300], "funcargs")
result = takes_three(*vi3)
print(f"Result: {result}")

# Scenario 4: Membership testing
print("\n\n[SCENARIO 4: MEMBERSHIP TESTING]")
print("Code: 2 in iterator")
vi4 = VerboseIterator([1, 2, 3, 4], "membership")
is_present = 2 in vi4
print(f"Result: {is_present}")
print("(Note: Stops early when found!)")

# Scenario 5: any() function (short-circuit)
print("\n\n[SCENARIO 5: any() - SHORT CIRCUIT]")
print("Code: any(iterator)")
vi5 = VerboseIterator([False, False, True, False], "any")
result = any(vi5)
print(f"Result: {result}")
print("(Note: Stops as soon as it finds True!)")

# Scenario 6: all() function (short-circuit)
print("\n\n[SCENARIO 6: all() - SHORT CIRCUIT]")
print("Code: all(iterator)")
vi6 = VerboseIterator([True, True, False, True], "all")
result = all(vi6)
print(f"Result: {result}")
print("(Note: Stops as soon as it finds False!)")

# Scenario 7: max() function
print("\n\n[SCENARIO 7: max() - CONSUMES ALL]")
print("Code: max(iterator)")
vi7 = VerboseIterator([3, 1, 4, 1, 5], "max")
result = max(vi7)
print(f"Result: {result}")
print("(Note: Must see all items to find max)")

# Scenario 8: List comprehension
print("\n\n[SCENARIO 8: LIST COMPREHENSION]")
print("Code: [x*2 for x in iterator]")
vi8 = VerboseIterator([1, 2, 3], "comprehension")
result = [x*2 for x in vi8]
print(f"Result: {result}")

# Scenario 9: zip with multiple iterators
print("\n\n[SCENARIO 9: zip() WITH MULTIPLE ITERATORS]")
print("Code: zip(iter1, iter2)")
vi9a = VerboseIterator([1, 2, 3], "zip_a")
vi9b = VerboseIterator(['a', 'b'], "zip_b")
result = list(zip(vi9a, vi9b))
print(f"Result: {result}")
print("(Note: Stops when shortest iterator is exhausted)")

# Scenario 10: enumerate()
print("\n\n[SCENARIO 10: enumerate()]")
print("Code: enumerate(iterator)")
vi10 = VerboseIterator(['x', 'y', 'z'], "enumerate")
for idx, val in vi10:
    print(f"  [{idx}]: {val}")
    if idx == 1:  # Early break
        break

print("\n[INSIGHT] The iterator protocol is EVERYWHERE.")
print("          Understanding when and how iteration happens")
print("          is key to mastering Python.")
print()
print("Remember: Most Python operations that take sequences")
print("          actually use the iterator protocol internally.")


# ============================================================================
# OPTIONAL CHALLENGES
# ============================================================================
"""
Challenge Problems (Try These After Understanding the Exercises)

1. Write a for loop using iter() and next() that mimics enumerate().
   Why does enumerate need to know when to stop?

2. Create a generator expression that uses the two-argument iter() form.
   Can you mix lazy and functional programming?

3. Explain what happens if __next__() raises an exception other than
   StopIteration. How does Python handle it?

4. Create a generator that tracks how many times next() was called.
   Can you use this to understand where the protocol is called implicitly?
"""

print("\n\n" + "=" * 70)
print("END OF EXERCISE SET 3: Iteration Mechanics")
print("=" * 70)
