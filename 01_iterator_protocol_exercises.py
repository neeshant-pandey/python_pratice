"""
ITERATOR PROTOCOL EXERCISES
============================

Topic: Understanding __iter__() and __next__()

These exercises explore the mechanics of Python's iterator protocol:
- How iterators maintain state
- When __iter__() and __next__() are called
- The fundamental properties that make something an iterator
- How lazy evaluation works with iterators

All exercises are designed to challenge your assumptions and create
"aha!" moments about how Python's iteration really works.
"""


# ============================================================================
# EXERCISE 1.1: The Self-Destructing Iterator
# ============================================================================
"""
CONCEPT: Iterator State and Exhaustion
EUREKA MOMENT: "Iterators disappear after use!"

Problem:
--------
An iterator maintains internal state. Once you've called next() enough times
to exhaust it, what happens when you call next() again? Can an iterator
"come back to life"? Let's explore the stateful nature of iterators.

Challenge Questions:
1. What happens when you call next() after a StopIteration?
2. Can you iterate over the same iterator twice? Why or why not?
3. What's the minimum number of next() calls needed to exhaust an iterator?
"""

class CounterIterator:
    """A simple iterator that counts from 1 to max_val."""
    def __init__(self, max_val):
        self.current = 0
        self.max_val = max_val

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.max_val:
            self.current += 1
            return self.current
        raise StopIteration

# Experiment 1: Basic exhaustion
print("=" * 70)
print("EXERCISE 1.1: The Self-Destructing Iterator")
print("=" * 70)

counter = CounterIterator(3)
print(f"Created iterator: {counter}")
print(f"First next():  {next(counter)}")
print(f"Second next(): {next(counter)}")
print(f"Third next():  {next(counter)}")

# What happens now?
try:
    print(f"Fourth next(): {next(counter)}")
except StopIteration:
    print("Fourth next():  StopIteration raised!")

# Can we call next() again?
try:
    print(f"Fifth next():  {next(counter)}")
except StopIteration:
    print("Fifth next():   StopIteration raised again!")

print("\n[?] PREDICT: What happens if we try to iterate using a for loop?")
counter2 = CounterIterator(2)
for item in counter2:
    print(f"Got: {item}")
print("Loop finished naturally")

print("\n[?] PREDICT: What happens if we iterate over counter2 again?")
for item in counter2:
    print(f"Got: {item}")
else:
    print("No items this time! Iterator is exhausted.")

print("\n[INSIGHT] An iterator is a one-shot object. Once exhausted,")
print("          it cannot be reset or reused. This is by design.")


# ============================================================================
# EXERCISE 1.2: The Multiple Personality Iterator
# ============================================================================
"""
CONCEPT: __iter__() returning self vs returning a new iterator
EUREKA MOMENT: "That's why containers can be iterated multiple times!"

Problem:
--------
There are two ways to implement __iter__():
1. Return self (makes it a one-shot iterator)
2. Return a NEW iterator (makes it an iterable that can be iterated multiple times)

This distinction explains why you can iterate over a list multiple times
but an iterator can only be iterated once.
"""

print("\n\n" + "=" * 70)
print("EXERCISE 1.2: The Multiple Personality Iterator")
print("=" * 70)

class OneTimeIterable:
    """__iter__() returns self - this is a one-shot iterator."""
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            result = self.data[self.index]
            self.index += 1
            return result
        raise StopIteration

class ReusableIterable:
    """__iter__() returns a NEW iterator - this can be iterated multiple times."""
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        # Return a NEW iterator each time
        return ReusableIterator(self.data)

class ReusableIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            result = self.data[self.index]
            self.index += 1
            return result
        raise StopIteration

# Experiment 1: One-time iterable
print("\n[ONE-TIME ITERABLE]")
one_time = OneTimeIterable([1, 2, 3])
print("First iteration:")
for item in one_time:
    print(f"  {item}")
print("Second iteration:")
for item in one_time:
    print(f"  {item}")
print("(Notice: no items in second iteration!)")

# Experiment 2: Reusable iterable
print("\n[REUSABLE ITERABLE]")
reusable = ReusableIterable([10, 20, 30])
print("First iteration:")
for item in reusable:
    print(f"  {item}")
print("Second iteration:")
for item in reusable:
    print(f"  {item}")
print("(Notice: items appear again!)")

# Experiment 3: Testing identity
print("\n[IDENTITY TEST]")
one_time2 = OneTimeIterable(['a', 'b', 'c'])
iter1 = iter(one_time2)
iter2 = iter(one_time2)
print(f"iter1 is iter2: {iter1 is iter2}")  # Should be True! Same object
print(f"iter1 is one_time2: {iter1 is one_time2}")  # Should be True!

reusable2 = ReusableIterable(['x', 'y', 'z'])
iter3 = iter(reusable2)
iter4 = iter(reusable2)
print(f"iter3 is iter4: {iter3 is iter4}")  # Should be False! Different objects
print(f"iter3 is reusable2: {iter3 is reusable2}")  # Should be False!

print("\n[INSIGHT] When __iter__() returns self, calling iter() multiple")
print("          times returns the SAME object. When it returns a new")
print("          iterator, each call to iter() creates a fresh iterator.")


# ============================================================================
# EXERCISE 1.3: The Lazy Fibonacci Paradox
# ============================================================================
"""
CONCEPT: Lazy evaluation and infinite sequences with constant memory
EUREKA MOMENT: "Infinite sequences without infinite memory!"

Problem:
--------
Iterators enable lazy evaluation. They compute values on-demand instead of
all at once. This means you can represent infinite sequences without
needing infinite memory.

This exercise explores:
- When __next__() computations actually happen
- How iterators enable infinite sequences
- The difference between iterator state and yielded values
"""

print("\n\n" + "=" * 70)
print("EXERCISE 1.3: The Lazy Fibonacci Paradox")
print("=" * 70)

class FibonacciIterator:
    """An iterator that generates Fibonacci numbers (theoretically infinite)."""
    def __init__(self, max_count=None):
        self.a = 0
        self.b = 1
        self.count = 0
        self.max_count = max_count
        self.call_count = 0

    def __iter__(self):
        return self

    def __next__(self):
        self.call_count += 1
        if self.max_count is not None and self.count >= self.max_count:
            raise StopIteration

        result = self.a
        self.a, self.b = self.b, self.a + self.b
        self.count += 1
        return result

# Experiment 1: Limited Fibonacci
print("\n[LIMITED FIBONACCI]")
fib = FibonacciIterator(max_count=5)
result = list(fib)
print(f"First 5 Fibonacci: {result}")
print(f"__next__() called {fib.call_count} times")

# Experiment 2: Getting items one at a time
print("\n[ONE AT A TIME]")
fib2 = FibonacciIterator(max_count=3)
print(f"First: {next(fib2)}")
print(f"Second: {next(fib2)}")
print(f"Third: {next(fib2)}")
try:
    print(f"Fourth: {next(fib2)}")
except StopIteration:
    print("Fourth: StopIteration raised!")

# Experiment 3: The key insight - multiple independent iterators
print("\n[MULTIPLE INDEPENDENT ITERATORS]")
fib3 = FibonacciIterator(max_count=3)
fib4 = FibonacciIterator(max_count=3)
for i, (f3_item, f4_item) in enumerate(zip(fib3, fib4)):
    print(f"Pair {i}: ({f3_item}, {f4_item})")

# Experiment 4: Generator vs List (memory comparison)
print("\n[MEMORY EFFICIENCY]")
print("If we had 1,000,000 numbers:")
print("  - list(range(1000000)) creates ALL million numbers in memory")
print("  - iter(range(1000000)) computes them on-demand, one at a time")
print("  - FibonacciIterator(1000000) generates them on-demand")

# Demonstrate lazy evaluation timing
call_count = 0
def expensive_computation(n):
    global call_count
    call_count += 1
    return n * n

print("\n[LAZY EVALUATION TIMING]")
print("Creating iterator...")
call_count = 0
fib_squares = (expensive_computation(i) for i in range(5))
print(f"Calls after creation: {call_count}")

print("Getting first item...")
next(fib_squares)
print(f"Calls after first next(): {call_count}")

print("Getting remaining items...")
list(fib_squares)
print(f"Total calls after all items: {call_count}")

print("\n[INSIGHT] Iterators compute values on-demand (lazy evaluation).")
print("          This allows infinite sequences and memory efficiency.")


# ============================================================================
# EXERCISE 1.4: The Stateful Observer
# ============================================================================
"""
CONCEPT: Observing when __iter__() and __next__() are called
EUREKA MOMENT: "I can see exactly when methods are called!"

Problem:
--------
The iterator protocol relies on two methods:
- __iter__(): called at the start of iteration (and by iter())
- __next__(): called each time you need the next value

Understanding WHEN these are called is crucial for understanding iteration.
This exercise makes the invisible visible by logging each call.
"""

print("\n\n" + "=" * 70)
print("EXERCISE 1.4: The Stateful Observer")
print("=" * 70)

class ObservableIterator:
    """An iterator that reports every method call."""
    def __init__(self, data, name="iterator"):
        self.data = data
        self.index = 0
        self.iter_calls = 0
        self.next_calls = 0
        self.name = name

    def __iter__(self):
        self.iter_calls += 1
        print(f"[{self.name}] __iter__() call #{self.iter_calls}")
        return self

    def __next__(self):
        self.next_calls += 1
        print(f"[{self.name}] __next__() call #{self.next_calls}")
        if self.index < len(self.data):
            result = self.data[self.index]
            self.index += 1
            return result
        print(f"[{self.name}] Raising StopIteration")
        raise StopIteration

# Experiment 1: For loop pattern
print("\n[PATTERN 1: For Loop]")
print("Code: for item in obs: print(item)")
obs1 = ObservableIterator([1, 2, 3], name="obs1")
for item in obs1:
    print(f"  -> Got value: {item}")
print(f"Total __iter__ calls: {obs1.iter_calls}")
print(f"Total __next__ calls: {obs1.next_calls}")

# Experiment 2: Manual iteration
print("\n[PATTERN 2: Manual Iteration]")
print("Code: it = iter(obs); next(it); next(it); ...")
obs2 = ObservableIterator(['a', 'b'], name="obs2")
it = iter(obs2)
print(f"After iter(): {next(it)}")
print(f"After next(): {next(it)}")
try:
    print(f"After next(): {next(it)}")
except StopIteration:
    pass

# Experiment 3: List conversion
print("\n[PATTERN 3: List Conversion]")
print("Code: list(obs)")
obs3 = ObservableIterator([10, 20], name="obs3")
result = list(obs3)
print(f"Result: {result}")
print(f"Total __iter__ calls: {obs3.iter_calls}")
print(f"Total __next__ calls: {obs3.next_calls}")

# Experiment 4: Multiple iter() calls
print("\n[PATTERN 4: Multiple iter() Calls]")
print("Code: iter(obs); iter(obs); iter(obs)")
obs4 = ObservableIterator([100], name="obs4")
iter(obs4)
iter(obs4)
iter(obs4)
print(f"Total __iter__ calls: {obs4.iter_calls}")
print("(Note: all three calls returned the same object: self)")

# Experiment 5: Nested iteration
print("\n[PATTERN 5: Nested Loops]")
print("Code: for x in obs: for y in obs: ...")
obs5 = ObservableIterator([1, 2], name="obs5")
print("(This demonstrates an important problem with one-shot iterators)")
outer_count = 0
for x in obs5:
    print(f"  Outer value: {x}")
    inner_count = 0
    for y in obs5:
        print(f"    Inner value: {y}")
        inner_count += 1
    if inner_count == 0:
        print(f"    (No inner values! Iterator is exhausted.)")

print("\n[INSIGHT] __iter__() is called once at the start of iteration.")
print("          __next__() is called repeatedly until StopIteration.")
print("          For one-shot iterators, nested loops don't work well.")


# ============================================================================
# OPTIONAL CHALLENGES
# ============================================================================
"""
Challenge Problems (Try These After Understanding the Exercises)

1. Create an iterator that resets to the beginning when you call __iter__() again.
   (Hint: This breaks the iterator protocol slightly. Is it valid?)

2. Create a "peek" iterator that lets you look at the next value without consuming it.
   What methods do you need to add?

3. Create an iterator that yields pairs of values. How should it handle odd-length data?

4. Create an iterator that filters out certain values on-the-fly (lazy filtering).
   How is this different from using filter() and list()?
"""

print("\n\n" + "=" * 70)
print("END OF EXERCISE SET 1: Iterator Protocol")
print("=" * 70)
