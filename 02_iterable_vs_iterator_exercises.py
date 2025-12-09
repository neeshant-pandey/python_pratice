"""
ITERABLE VS ITERATOR EXERCISES
===============================

Topic: The Critical Distinction Between Iterables and Iterators

This is the MOST IMPORTANT concept for understanding Python's iteration:
- An ITERABLE is something that CAN be iterated over (has __iter__())
- An ITERATOR is the STATE of iteration (has __iter__() and __next__())

This distinction explains:
- Why lists can be iterated multiple times but iterators can only be iterated once
- Why iter(x) is x only for iterators
- Why generators are iterators, not iterables
- The elegant design of Python's iteration protocol
"""


# ============================================================================
# EXERCISE 2.1: The One-Shot Iterator Trap
# ============================================================================
"""
CONCEPT: Iterators are consumed, iterables are not
EUREKA MOMENT: "THAT'S the difference between them!"

Problem:
--------
This is the fundamental distinction that confuses many Python learners.
When you iterate over an ITERABLE, you get a NEW iterator each time.
When you iterate over an ITERATOR, you exhaust it.

You must understand this distinction deeply.
"""

print("=" * 70)
print("EXERCISE 2.1: The One-Shot Iterator Trap")
print("=" * 70)

class MyIterator:
    """This is an ITERATOR (one-shot)."""
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self  # Returns SELF - key characteristic of an iterator

    def __next__(self):
        if self.index < len(self.data):
            result = self.data[self.index]
            self.index += 1
            return result
        raise StopIteration

class MyIterable:
    """This is an ITERABLE (reusable)."""
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        return MyIterator(self.data)  # Returns a NEW iterator

# Experiment 1: One-shot iterator behavior
print("\n[ITERATOR BEHAVIOR - One Shot]")
iterator = MyIterator([1, 2, 3])
print("First iteration:")
for item in iterator:
    print(f"  {item}")
print("Second iteration (should be empty):")
for item in iterator:
    print(f"  {item}")
print("^ Notice: second iteration has no items!")

# Experiment 2: Reusable iterable behavior
print("\n[ITERABLE BEHAVIOR - Reusable]")
iterable = MyIterable([10, 20, 30])
print("First iteration:")
for item in iterable:
    print(f"  {item}")
print("Second iteration (has items again!):")
for item in iterable:
    print(f"  {item}")
print("^ Notice: second iteration has items again!")

# Experiment 3: The practical implication
print("\n[PRACTICAL IMPLICATION]")
print("list is ITERABLE:")
list_data = [100, 200, 300]
print(f"  First:  {list(list_data)}")
print(f"  Second: {list(list_data)}")
print("  ^ Can iterate multiple times!")

print("\niter(list) is ITERATOR:")
list_iter = iter([100, 200, 300])
print(f"  First:  {list(list_iter)}")
print(f"  Second: {list(list_iter)}")
print("  ^ Can only iterate once!")

# Experiment 4: Partial iteration behavior
print("\n[PARTIAL ITERATION - Key Insight]")
print("With ITERATOR:")
iterator2 = MyIterator(['a', 'b', 'c', 'd'])
print(f"  {next(iterator2)}")
print(f"  {next(iterator2)}")
print("  (stopped partway)")
for item in iterator2:  # Continue from where we left off
    print(f"  {item}")
print("  ^ Iterator continues from where next() left off!")

print("\nWith ITERABLE:")
iterable2 = MyIterable(['a', 'b', 'c', 'd'])
it = iter(iterable2)
print(f"  {next(it)}")
print(f"  {next(it)}")
print("  (stopped partway)")
for item in iterable2:  # Creates NEW iterator
    print(f"  {item}")
print("  ^ Creates new iterator, starts from beginning!")

print("\n[INSIGHT] An ITERATOR maintains position and can only be")
print("          iterated once. An ITERABLE produces fresh iterators.")


# ============================================================================
# EXERCISE 2.2: The Identity Crisis
# ============================================================================
"""
CONCEPT: Using iter(x) is x to identify iterators
EUREKA MOMENT: "There's a simple test?!"

Problem:
--------
Here's the definitive test to distinguish iterators from iterables:

    iter(x) is x  -> x is an iterator
    iter(x) is not x  -> x is an iterable

This works because:
- Iterators return themselves from __iter__()
- Iterables return new iterators from __iter__()

This single line reveals the fundamental architecture.
"""

print("\n\n" + "=" * 70)
print("EXERCISE 2.2: The Identity Crisis")
print("=" * 70)

def classify(obj, name):
    """Classify whether obj is an iterator or iterable."""
    try:
        is_iterator = iter(obj) is obj
        return (name, "ITERATOR" if is_iterator else "ITERABLE")
    except TypeError:
        return (name, "NOT ITERABLE")

# Test various objects
test_cases = [
    ([], "empty list"),
    ([1, 2, 3], "list"),
    (iter([1, 2, 3]), "list_iterator"),
    ((1, 2, 3), "tuple"),
    (iter((1, 2, 3)), "tuple_iterator"),
    ({1, 2, 3}, "set"),
    (iter({1, 2, 3}), "set_iterator"),
    ("hello", "string"),
    (iter("hello"), "string_iterator"),
    (range(10), "range"),
    (iter(range(10)), "range_iterator"),
    (enumerate([1, 2]), "enumerate"),
    (iter(enumerate([1, 2])), "enumerate_iterator"),
    (zip([1, 2], ['a', 'b']), "zip"),
    (iter(zip([1, 2], ['a', 'b'])), "zip_iterator"),
    (map(str, [1, 2]), "map"),
    (filter(None, [1, 2]), "filter"),
    ((x for x in range(3)), "generator"),
]

print("\n[CLASSIFYING OBJECTS]")
print(f"{'Object':<30} {'Type':15} {'iter(x) is x?':<15}")
print("-" * 60)

for obj, description in test_cases:
    is_self = iter(obj) is obj
    result = "YES (ITERATOR)" if is_self else "NO (ITERABLE)"
    print(f"{description:<30} {str(type(obj).__name__):<15} {result:<15}")

# Interesting observations
print("\n[KEY OBSERVATIONS]")
print("1. Generators (x for x in ...) are ITERATORS")
print("   They return themselves from __iter__()")
print("\n2. Built-in iterables like list, set, range are ITERABLES")
print("   They create fresh iterators when you call iter()")
print("\n3. Iterators like list_iterator, map, filter are ITERATORS")
print("   They return themselves from __iter__()")

# Challenge: Create a confusing hybrid
print("\n[CHALLENGE: Breaking the Rules]")

class ConfusedObject:
    """This object is confusing - it has __iter__ but no __next__."""
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        return self
        # But no __next__ method!

confused = ConfusedObject([1, 2, 3])
print(f"iter(confused) is confused: {iter(confused) is confused}")
print("So it LOOKS like an iterator...")
try:
    for item in confused:
        print(item)
except AttributeError as e:
    print(f"But iteration fails: {e}")
print("(This violates the iterator protocol!)")

print("\n[INSIGHT] The test iter(x) is x definitively identifies")
print("          iterators. It's a clean, simple, Pythonic way to")
print("          check iterator status.")


# ============================================================================
# EXERCISE 2.3: The Reusable Iterator Impossibility
# ============================================================================
"""
CONCEPT: Why iterators can't be "reset" without becoming iterables
EUREKA MOMENT: "The distinction exists for a reason!"

Problem:
--------
You might think: "Why not just add a reset() method to iterators?"
The answer reveals WHY the iterable/iterator distinction exists.

The protocol requires that iter(x) returns an object with __next__().
Once you add reset(), you're no longer a pure iterator.
"""

print("\n\n" + "=" * 70)
print("EXERCISE 2.3: The Reusable Iterator Impossibility")
print("=" * 70)

# Attempt 1: A "broken" resettable iterator
class BrokenReusableIterator:
    """Attempting to make a resettable iterator."""
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        result = self.data[self.index]
        self.index += 1
        return result

    def reset(self):
        """Try to reset the iterator."""
        self.index = 0

# Experiment 1: Why reset() is problematic
print("\n[ATTEMPT 1: Reset Method]")
broken = BrokenReusableIterator([1, 2, 3])
print("First iteration:")
for item in broken:
    print(f"  {item}")
broken.reset()
print("After reset(), second iteration:")
for item in broken:
    print(f"  {item}")
print("^ This SEEMS to work, but it's against the protocol!")

# Experiment 2: The problem with nested iteration
print("\n[PROBLEM: Nested Iteration]")
broken2 = BrokenReusableIterator(['a', 'b'])
print("Attempting nested iteration:")
try:
    for x in broken2:
        print(f"  Outer: {x}")
        for y in broken2:
            print(f"    Inner: {y}")
except:
    print("(Would exhaust on first iteration)")

# Attempt 2: The PROPER solution is making it an iterable
class ProperReusable:
    """The correct way: make it an ITERABLE, not an iterator."""
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        return ProperReusableIterator(self.data)

class ProperReusableIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        result = self.data[self.index]
        self.index += 1
        return result

# Experiment 3: The proper way works seamlessly
print("\n[ATTEMPT 2: Proper Iterable Design]")
proper = ProperReusable([10, 20, 30])
print("First iteration:")
for item in proper:
    print(f"  {item}")
print("Second iteration (automatic fresh iterator):")
for item in proper:
    print(f"  {item}")

print("\n[WORKING NESTED ITERATION]")
proper2 = ProperReusable(['a', 'b'])
print("Nested iteration with iterable:")
for x in proper2:
    print(f"  Outer: {x}")
    for y in proper2:  # Creates fresh iterators each time
        print(f"    Inner: {y}")

# Experiment 4: Testing the contract
print("\n[CONTRACT VERIFICATION]")
print(f"ProperReusable is iterable: {iter(proper) is not proper}")
print(f"ProperReusableIterator is iterator: {iter(ProperReusableIterator([1,2])) is ProperReusableIterator([1,2]).)")

print("\n[INSIGHT] The iterable/iterator distinction isn't arbitrary.")
print("          It's a deliberate design that allows both:")
print("          - One-shot consumption (iterators)")
print("          - Reusable sequences (iterables)")
print("          Trying to mix them breaks the elegance.")


# ============================================================================
# EXERCISE 2.4: The Container Protocol Revelation
# ============================================================================
"""
CONCEPT: __getitem__ as an alternative iteration protocol
EUREKA MOMENT: "Python has TWO iteration protocols?!"

Problem:
--------
Most Python developers don't know this, but Python has a fallback
iteration mechanism using __getitem__() with integer indices.

If __iter__() doesn't exist, Python tries __getitem__(0), __getitem__(1),
__getitem__(2)... until it raises IndexError.

This is old Python 2 style, but it still works!
"""

print("\n\n" + "=" * 70)
print("EXERCISE 2.4: The Container Protocol Revelation")
print("=" * 70)

class OldStyleContainer:
    """Uses only __getitem__ - no __iter__ needed!"""
    def __init__(self, data):
        self.data = data

    def __getitem__(self, index):
        # This is sufficient for iteration!
        if index < len(self.data):
            return self.data[index]
        raise IndexError("Index out of range")

class ModernContainer:
    """Uses both __getitem__ and __iter__."""
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        return iter(self.data)

    def __getitem__(self, index):
        return self.data[index]

# Experiment 1: Iterating with __getitem__ only
print("\n[OLD STYLE: __getitem__ only]")
old = OldStyleContainer([10, 20, 30])
print("Iteration works with only __getitem__:")
for item in old:
    print(f"  {item}")

# Experiment 2: Accessing via index
print("\n[INDEX ACCESS]")
print(f"old[0] = {old[0]}")
print(f"old[1] = {old[1]}")
print(f"old[2] = {old[2]}")

# Experiment 3: What happens with iter()?
print("\n[CALLING iter() on old-style container]")
try:
    iterator = iter(old)
    print(f"Type of iterator: {type(iterator)}")
    print(f"First: {next(iterator)}")
    print(f"Second: {next(iterator)}")
except Exception as e:
    print(f"Error: {e}")

# Experiment 4: Comparing with modern style
print("\n[MODERN STYLE: Both __iter__ and __getitem__]")
modern = ModernContainer([100, 200, 300])
iterator = iter(modern)
print(f"Type of iterator: {type(iterator)}")
print(f"iter(modern) is modern: {iter(modern) is modern}")

# Experiment 5: The order of protocol checking
print("\n[PROTOCOL ORDER]")

class FirstProtocolOnly:
    """Only implements __getitem__."""
    def __init__(self, data):
        self.data = data
    def __getitem__(self, index):
        print(f"  __getitem__({index}) called")
        if index < len(self.data):
            return self.data[index]
        raise IndexError

class BothProtocols:
    """Implements both."""
    def __init__(self, data):
        self.data = data
    def __iter__(self):
        print("  __iter__() called")
        return iter(self.data)
    def __getitem__(self, index):
        print(f"  __getitem__({index}) called")
        return self.data[index]

print("\nWith only __getitem__:")
for item in FirstProtocolOnly([1, 2, 3]):
    break  # Just show the protocol trace

print("\nWith both protocols:")
for item in BothProtocols([1, 2, 3]):
    break  # Just show the protocol trace
print("^ __iter__() takes priority!")

# Experiment 6: Practical implications
print("\n[PRACTICAL IMPLICATIONS]")

class Sequence:
    """A container that supports multiple iteration methods."""
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        """Efficient forward iteration."""
        for item in self.data:
            yield item

    def __getitem__(self, index):
        """Index-based access (possibly less efficient)."""
        return self.data[index]

    def __reversed__(self):
        """Reverse iteration."""
        for item in reversed(self.data):
            yield item

seq = Sequence([1, 2, 3, 4, 5])
print(f"Forward: {list(seq)}")
print(f"Reversed: {list(reversed(seq))}")
print(f"By index: {[seq[i] for i in range(len(seq.data))]}")

print("\n[INSIGHT] Python's iteration protocol is more flexible than")
print("          most people realize. There's a primary __iter__")
print("          protocol and a fallback __getitem__ protocol.")
print("          Understanding both helps you understand Python's")
print("          design philosophy.")


# ============================================================================
# OPTIONAL CHALLENGES
# ============================================================================
"""
Challenge Problems (Try These After Understanding the Exercises)

1. Create an object that is BOTH iterable and an iterator.
   When does iter(x) is x return True?
   When do you get fresh iterators?

2. Create an iterator that implements __getitem__() too.
   Which protocol takes priority?

3. Create an "unsafe" iterable that creates the same iterator instance
   each time (like a one-shot iterator disguised as an iterable).
   Why is this bad design?

4. Write a function that takes any iterable and lets you iterate
   over it multiple times (by converting to list). Is this efficient?
   When would you use it?
"""

print("\n\n" + "=" * 70)
print("END OF EXERCISE SET 2: Iterable vs Iterator")
print("=" * 70)
