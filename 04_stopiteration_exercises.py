"""
STOPITERATION EXERCISES
=======================

Topic: Exception-Based Termination and Edge Cases

This explores the final piece of the iteration puzzle: StopIteration.

Key concepts:
- StopIteration is not an error - it's a control flow signal
- It must be raised to signal iteration completion
- It can carry return values (used by generators)
- There are subtle protocol violations that break iteration
- Some iterators are infinite and never raise StopIteration

This is where the iterator protocol gets interesting and where
most edge cases and design decisions become apparent.
"""


# ============================================================================
# EXERCISE 4.1: The StopIteration Boundary
# ============================================================================
"""
CONCEPT: StopIteration is control flow, not an error
EUREKA MOMENT: "Exceptions aren't always errors!"

Problem:
--------
StopIteration is the only way to signal that an iterator is exhausted.
This uses Python's exception system for control flow, which is elegant
but sometimes surprising.

Key insight: For loops EXPECT StopIteration and handle it gracefully.
It's normal and expected, not an error condition.
"""

print("=" * 70)
print("EXERCISE 4.1: The StopIteration Boundary")
print("=" * 70)

class SimpleIterator:
    """A basic iterator that counts down."""
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration  # Signal completion
        self.current -= 1
        return self.current + 1

# Experiment 1: The for loop catches StopIteration
print("\n[FOR LOOP - StopIteration is hidden]")
print("for item in SimpleIterator(3):")
print("    print(item)")
print("\nOutput:")
for item in SimpleIterator(3):
    print(item)
print("(No exception visible - for loop caught StopIteration)")

# Experiment 2: Manual iteration shows the exception
print("\n\n[MANUAL ITERATION - StopIteration is visible]")
print("iterator = SimpleIterator(2)")
print("print(next(iterator))")
print("print(next(iterator))")
print("print(next(iterator))  # This raises StopIteration")
print("\nOutput:")
it = SimpleIterator(2)
print(next(it))
print(next(it))
try:
    print(next(it))
except StopIteration as e:
    print(f"(StopIteration exception caught: {e})")

# Experiment 3: What happens if you call next() after exhaustion?
print("\n\n[CALLING next() MULTIPLE TIMES AFTER EXHAUSTION]")
it2 = SimpleIterator(1)
print(f"First next(): {next(it2)}")
for attempt in range(3):
    try:
        result = next(it2)
        print(f"Attempt {attempt + 1}: {result}")
    except StopIteration:
        print(f"Attempt {attempt + 1}: StopIteration raised")

print("\n(Multiple calls to exhausted iterator keep raising StopIteration)")

# Experiment 4: The iterator contract
print("\n\n[THE ITERATOR CONTRACT]")
print("Once __next__() raises StopIteration:")
print("1. All subsequent calls MUST raise StopIteration")
print("2. It should never yield values again")
print("3. The state is permanently exhausted")

class CountingIterator:
    """Shows when the iterator becomes invalid."""
    def __init__(self, max_val):
        self.current = 0
        self.max_val = max_val
        self.exhausted = False

    def __iter__(self):
        return self

    def __next__(self):
        if self.exhausted or self.current >= self.max_val:
            self.exhausted = True
            raise StopIteration
        self.current += 1
        return self.current

# Experiment 5: Exception handling patterns
print("\n\n[EXCEPTION HANDLING PATTERNS]")
print("\nPattern 1: Try-Except (dangerous - hides real errors)")
iterator = CountingIterator(2)
try:
    while True:
        print(next(iterator))
except StopIteration:
    print("(Iteration complete)")

print("\nPattern 2: Sentinel value (safer)")
iterator = CountingIterator(2)
sentinel = object()  # Unique sentinel
value = next(iterator, sentinel)
while value is not sentinel:
    print(value)
    value = next(iterator, sentinel)
print("(Iteration complete)")

print("\n[INSIGHT] StopIteration is a signal, not an error.")
print("          The for loop elegantly handles it, but manual")
print("          iteration requires explicit exception handling.")


# ============================================================================
# EXERCISE 4.2: The StopIteration Value Secret
# ============================================================================
"""
CONCEPT: StopIteration can carry a return value
EUREKA MOMENT: "It can carry data?!"

Problem:
--------
Few people know that StopIteration can be raised with a value:
    raise StopIteration(return_value)

This value is captured and can be retrieved from the exception.
Generators use this feature when you use 'return' in a generator function.
"""

print("\n\n" + "=" * 70)
print("EXERCISE 4.2: The StopIteration Value Secret")
print("=" * 70)

class SummingIterator:
    """An iterator that also calculates the sum."""
    def __init__(self, data):
        self.data = data
        self.index = 0
        self.total = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            # Raise StopIteration WITH a value
            raise StopIteration(self.total)

        value = self.data[self.index]
        self.total += value
        self.index += 1
        return value

# Experiment 1: The value is lost in a for loop
print("\n[FOR LOOP - StopIteration value is discarded]")
iterator = SummingIterator([1, 2, 3, 4])
for item in iterator:
    print(item)
print("(The sum value is lost!)")

# Experiment 2: Capturing the value manually
print("\n\n[MANUAL ITERATION - Capturing StopIteration.value]")
iterator = SummingIterator([10, 20, 30])
try:
    while True:
        print(next(iterator))
except StopIteration as e:
    print(f"(StopIteration raised with value: {e.value})")

# Experiment 3: Using the two-argument next()
print("\n\n[TWO-ARGUMENT next() - Getting default value]")
iterator = SummingIterator([100, 200])
print(f"First: {next(iterator)}")
print(f"Second: {next(iterator)}")
print(f"Third (returns default): {next(iterator, 'EXHAUSTED')}")
print("(Default value prevents StopIteration exception)")

# Experiment 4: Generators with return values
print("\n\n[GENERATOR WITH RETURN VALUE]")

def generator_with_return():
    """A generator that returns a value."""
    yield 1
    yield 2
    yield 3
    return "Final result"  # This becomes StopIteration.value

print("Code: def gen(): yield 1; yield 2; yield 3; return 'Final'")
print("\nConsuming generator:")
gen = generator_with_return()
try:
    while True:
        print(f"  Got: {next(gen)}")
except StopIteration as e:
    print(f"  Generator returned: {e.value}")

# Experiment 5: Why this matters for async code
print("\n\n[PRACTICAL USE CASE: PEP 380 - yield from]")

def generator_with_return_value():
    """Demonstrates delegation."""
    result = yield from [1, 2, 3]
    return f"Got: {result}"

print("yield from syntax:")
gen = generator_with_return_value()
values = list(gen)
print(f"Values: {values}")

# Experiment 6: Task results pattern
print("\n\n[PATTERN: Using StopIteration Value for Results]")

class TaskIterator:
    """An iterator that returns a task result via StopIteration."""
    def __init__(self, task_id, steps):
        self.task_id = task_id
        self.steps = steps
        self.current_step = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current_step >= self.steps:
            result = {
                'task_id': self.task_id,
                'completed_steps': self.steps,
                'status': 'complete'
            }
            raise StopIteration(result)

        self.current_step += 1
        return f"Step {self.current_step}/{self.steps}"

print("Running task:")
task = TaskIterator(task_id=42, steps=3)
try:
    for progress in task:
        print(f"  {progress}")
except StopIteration as e:
    print(f"Task complete: {e.value}")

print("\n[INSIGHT] StopIteration can carry a return value, which is")
print("          useful for passing results from iterators and for")
print("          generator delegation with 'yield from'.")


# ============================================================================
# EXERCISE 4.3: The Premature StopIteration Problem
# ============================================================================
"""
CONCEPT: What goes wrong with improper StopIteration handling
EUREKA MOMENT: "The protocol has strict rules!"

Problem:
--------
There are subtle ways to violate the iterator protocol by:
1. Raising StopIteration in the wrong place
2. Not raising StopIteration when you should
3. Violating the "never yield after exhaustion" rule
4. Letting StopIteration escape from generators (PEP 479)

These violations cause subtle, hard-to-debug errors.
"""

print("\n\n" + "=" * 70)
print("EXERCISE 4.3: The Premature StopIteration Problem")
print("=" * 70)

# Problem 1: StopIteration in __iter__
print("\n[PROBLEM 1: StopIteration in __iter__()]")

class DangerousIterator:
    """Raises StopIteration in __iter__ - bad!"""
    def __init__(self, data):
        self.data = data
        if not data:
            raise StopIteration  # WRONG PLACE!

    def __iter__(self):
        return self

    def __next__(self):
        if not self.data:
            raise StopIteration
        return self.data.pop(0)

print("Code: DangerousIterator([1, 2, 3])")
try:
    for item in DangerousIterator([1, 2, 3]):
        print(item)
except StopIteration:
    print("^ StopIteration escaped! (shouldn't happen in normal iteration)")

# Problem 2: Not raising StopIteration
print("\n\n[PROBLEM 2: Not Raising StopIteration]")

class BrokenIterator:
    """Doesn't raise StopIteration - infinite loop!"""
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            return None  # WRONG! Should raise StopIteration
        result = self.data[self.index]
        self.index += 1
        return result

print("Code: for item in BrokenIterator([1, 2, 3]):")
print("(This creates an infinite loop!)")
# We won't actually run it to avoid hanging
print("Iterator would return: 1, 2, 3, None, None, None, ...")

# Problem 3: The PEP 479 issue
print("\n\n[PROBLEM 3: StopIteration Leaking from Generators]")

def problematic_generator():
    """In Python 3.7+, this raises RuntimeError instead of StopIteration."""
    numbers = iter([1, 2, 3])
    for _ in range(5):  # Try to get 5 items from 3-item iterator
        yield next(numbers)  # StopIteration leaks!

print("Code: def gen(): numbers = iter([1,2,3]); ...")
print("       for _ in range(5): yield next(numbers)")
print("\nOutput:")
try:
    for item in problematic_generator():
        print(f"  {item}")
except (StopIteration, RuntimeError) as e:
    print(f"  {type(e).__name__}: {e}")
    print(f"  (PEP 479 converts StopIteration to RuntimeError)")

# Problem 4: The correct way to use next() in generators
print("\n\n[SOLUTION: Correct Way to Use next() in Generators]")

def correct_generator():
    """The right way to handle next() in generators."""
    numbers = iter([1, 2, 3])
    for _ in range(5):
        try:
            yield next(numbers)
        except StopIteration:
            return  # Convert to generator return

print("Fixed code: try: yield next(); except StopIteration: return")
print("\nOutput:")
for item in correct_generator():
    print(f"  {item}")
print("  (Handles StopIteration gracefully)")

# Problem 5: Protocol compliance
print("\n\n[PROTOCOL COMPLIANCE CHECKLIST]")

class GoodIterator:
    """Following the iterator protocol correctly."""
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        # ✓ Returns self
        return self

    def __next__(self):
        # ✓ Returns the next value
        if self.index < len(self.data):
            result = self.data[self.index]
            self.index += 1
            return result
        # ✓ Raises StopIteration (and only StopIteration)
        raise StopIteration

print("Correct iterator checklist:")
print("✓ __iter__() returns self")
print("✓ __next__() returns next value")
print("✓ __next__() raises StopIteration when done")
print("✓ __next__() always raises StopIteration after exhaustion")
print("✓ No StopIteration in __iter__()")
print("✓ No StopIteration leaking from generators")

print("\n[INSIGHT] The iterator protocol has specific rules.")
print("          Violating them causes subtle bugs that are hard")
print("          to debug. Follow the protocol strictly.")


# ============================================================================
# EXERCISE 4.4: The Infinite Iterator Contract
# ============================================================================
"""
CONCEPT: Iterators that never raise StopIteration
EUREKA MOMENT: "Wait, it doesn't HAVE to stop?!"

Problem:
--------
The iterator protocol doesn't REQUIRE that iterators eventually raise
StopIteration. You can create infinite iterators that yield forever.

This is useful for:
- Infinite sequences (natural numbers, primes, etc.)
- Streams of data (sensor readings, network packets)
- Repeating patterns

But it requires special handling to avoid infinite loops.
"""

print("\n\n" + "=" * 70)
print("EXERCISE 4.4: The Infinite Iterator Contract")
print("=" * 70)

class InfiniteCounter:
    """An iterator that never raises StopIteration."""
    def __init__(self, start=0, step=1):
        self.current = start
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        result = self.current
        self.current += self.step
        return result
        # Note: NEVER raises StopIteration

# Experiment 1: You can't iterate over it naively
print("\n[PROBLEM: You can't iterate naively]")
print("for item in InfiniteCounter():")
print("    print(item)")
print("\n(This would loop forever - DON'T RUN THIS!)")

# Experiment 2: You must use a break condition
print("\n\n[SOLUTION 1: Manual loop with break]")
print("counter = InfiniteCounter()")
print("for item in counter:")
print("    print(item)")
print("    if item >= 5:")
print("        break")
print("\nOutput:")
counter = InfiniteCounter()
for item in counter:
    print(item)
    if item >= 5:
        break

# Experiment 3: Using itertools.islice to take N items
print("\n\n[SOLUTION 2: Using itertools.islice]")
from itertools import islice, takewhile, count

print("islice(InfiniteCounter(100, 10), 5):")
result = list(islice(InfiniteCounter(100, 10), 5))
print(result)

# Experiment 4: Using takewhile for conditional stopping
print("\n\n[SOLUTION 3: Using takewhile with condition]")
print("takewhile(lambda x: x < 50, InfiniteCounter(0, 10)):")
result = list(takewhile(lambda x: x < 50, InfiniteCounter(0, 10)))
print(result)

# Experiment 5: Built-in infinite iterators
print("\n\n[BUILT-IN INFINITE ITERATORS]")

print("\nitertools.count (infinite counter):")
counter = count(10, 2)  # Start at 10, step by 2
result = list(islice(counter, 5))
print(f"  First 5: {result}")

from itertools import cycle
print("\nitertools.cycle (repeat forever):")
cycled = cycle([1, 2, 3])
result = list(islice(cycled, 7))
print(f"  First 7 (cycling 1,2,3): {result}")

from itertools import repeat
print("\nitertools.repeat (same value forever):")
repeated = repeat("Hello", 3)  # Actually finite - 3 times
result = list(repeated)
print(f"  Result: {result}")

# Experiment 6: Custom infinite iterators
print("\n\n[CUSTOM INFINITE ITERATORS]")

class FibonacciInfinite:
    """Generates infinite Fibonacci sequence."""
    def __init__(self):
        self.a, self.b = 0, 1

    def __iter__(self):
        return self

    def __next__(self):
        result = self.a
        self.a, self.b = self.b, self.a + self.b
        return result

print("Fibonacci sequence (infinite):")
fib = FibonacciInfinite()
first_10_fibs = list(islice(fib, 10))
print(f"  First 10: {first_10_fibs}")

# Experiment 7: Detecting infinite iterators
print("\n\n[CHALLENGE: Detecting Infinite Iterators]")

def is_finite(iterator, max_tries=1000):
    """Try to determine if an iterator is finite."""
    for _ in range(max_tries):
        try:
            next(iterator)
        except StopIteration:
            return True
    return False  # Probably infinite

print("Testing various iterators:")
print(f"  iter([1,2,3]): {is_finite(iter([1,2,3]))}")
print(f"  InfiniteCounter(): {is_finite(InfiniteCounter())}")
print(f"  FibonacciInfinite(): {is_finite(FibonacciInfinite())}")
print("\n(Note: This is a heuristic - no guarantee!)")

# Experiment 8: Practical infinite iterator use case
print("\n\n[USE CASE: Processing Sensor Stream]")

class SensorStream:
    """Simulates reading sensor data indefinitely."""
    def __init__(self, sensor_id):
        self.sensor_id = sensor_id
        self.reading_count = 0

    def __iter__(self):
        return self

    def __next__(self):
        # In real code, this would read from actual sensor
        self.reading_count += 1
        value = 20 + (self.reading_count % 5) - 2  # Simulate readings
        return {
            'sensor_id': self.sensor_id,
            'reading': self.reading_count,
            'value': value
        }

print("Processing first 5 sensor readings:")
sensor = SensorStream("TEMP-01")
for reading in islice(sensor, 5):
    print(f"  {reading}")

print("\n[INSIGHT] Not all iterators must be finite.")
print("          Infinite iterators are useful for streams and")
print("          sequences, but require special handling to avoid")
print("          infinite loops.")


# ============================================================================
# OPTIONAL CHALLENGES
# ============================================================================
"""
Challenge Problems (Try These After Understanding the Exercises)

1. Create a generator that uses yield from and return a value.
   How does the return value flow through?

2. Create an iterator that can be paused and resumed.
   What state information must you track?

3. Create an iterator that raises StopIteration with a detailed result object.
   How would you design the result?

4. Create a "peek" iterator that lets you look at the next value
   without consuming it. What about peeking at multiple values?

5. Implement a generator that safely converts an infinite iterator
   to a finite one using a condition.
"""

print("\n\n" + "=" * 70)
print("END OF EXERCISE SET 4: StopIteration and Termination")
print("=" * 70)
print()
print("=" * 70)
print("CONGRATULATIONS!")
print("=" * 70)
print()
print("You've completed all 4 exercise sets on Python iterators.")
print("You now understand:")
print()
print("✓ The iterator protocol (__iter__ and __next__)")
print("✓ The critical distinction between iterables and iterators")
print("✓ How iteration mechanics work under the hood")
print("✓ StopIteration and edge cases")
print()
print("These concepts are fundamental to Python and will help you")
print("write more efficient, more pythonic code.")
print()
print("Next steps:")
print("- Review any exercises that were confusing")
print("- Try the optional challenges")
print("- Read the CPython source code for itertools")
print("- Explore more advanced iteration patterns")
print()
print("=" * 70)
