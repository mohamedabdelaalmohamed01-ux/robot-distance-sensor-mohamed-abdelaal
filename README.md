# Robot Distance Sensor

## 1. What does this program do?

This program takes a list of distance readings from a robot's sensor (like an
ultrasonic or infrared distance sensor) and decides what the robot should do
at each reading: stop, slow down, or keep moving fast. It also safely handles
bad sensor data, like negative numbers or non-numeric values, instead of
crashing.

## 2. How does the Robot class work?

The `Robot` class represents a robot with two properties:
- `name` — the robot's name
- `battery` — its battery percentage

These are set once when a `Robot` object is created, using `__init__`.
The class has one main method, `handling_distance`, which takes in a list of
distance readings and returns a list of movement decisions, one for each
reading.

## 3. What does each method do?

**`__init__(self, name, battery)`**
Sets up a new robot with a name and battery level when the object is created.

**`handling_distance(self, list_of_distances)`**
Loops through every distance value in the input list and, for each one:
- If the distance is negative, it raises a `ValueError` and the method
  catches it, adding `"INVALID DISTANCE: Distance cannot be negative"` to
  the results.
- If the distance is less than 0.5 meters, it adds `"STOP"` (too close).
- If the distance is between 0.5 and 1 meter (inclusive), it adds `"SLOW"`.
- If the distance is greater than 1 meter, it adds `"MOVE FAST"` (safe to
  move normally).
- If the value isn't a number at all (like a string), Python raises a
  `TypeError` when it tries to compare it, which is caught and turned into
  `"INVALID DISTANCE: Distance must be a number"`.

At the end, it returns the full list of results, in the same order as the
input distances.

## 4. How do I run the code?

1. Make sure Python 3 is installed.
2. Save the code as `robot.py`.
3. Run it from the terminal:
   ```
   python3 robot.py
   ```
4. The script already creates a `Robot` object and runs 5 test cases at the
   bottom, so it will print the results automatically. Example output:
   ```
   Test 1: ['STOP', 'MOVE FAST', 'SLOW', 'MOVE FAST', 'STOP']
   Test 2: ['STOP', 'SLOW', 'SLOW', 'MOVE FAST']
   Test 3: ['MOVE FAST', 'MOVE FAST', 'SLOW', 'STOP']
   Test 4: ['SLOW', 'SLOW', 'MOVE FAST', 'STOP']
   Test 5: ['STOP', 'INVALID DISTANCE: Distance cannot be negative', 'INVALID DISTANCE: Distance must be a number', 'MOVE FAST']
   ```

## 5. What did I learn from using AI?

Using AI helped me see how `try`/`except` blocks can catch specific error
types separately — in this program, `ValueError` for negative distances and
`TypeError` for non-numeric input are handled in their own `except` clauses,
so each bad input gets a clear, different message instead of the whole
program crashing. It also helped me understand why the negative-distance
check needs to explicitly `raise ValueError`, since Python doesn't raise
that error on its own for a simple negative number — only the `TypeError`
happens automatically when comparing a string to a number.

I also learned the value of actually running the code and checking the
printed output line by line against what I expected, rather than assuming
the logic was correct just because it looked right. That caught the exact
order of the STOP / SLOW / MOVE FAST thresholds and confirmed the error
messages were formatted the way I wanted.
