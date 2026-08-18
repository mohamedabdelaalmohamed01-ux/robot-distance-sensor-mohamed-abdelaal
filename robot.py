# Program Name: Robot Distance Processor
# Description: This program processes a list of sensor distance measurements
# for a robot and decides appropriate movement actions (STOP, SLOW, MOVE FAST)
# while safely handling invalid data values.

class Robot:
    # Initialize the robot with a name and battery percentage
    def __init__(self, name, battery):
        self.name = name
        self.battery = battery

    # Process a list of distances and return action decisions for each
    def handling_distance(self, list_of_distances):
        results = []  # List to store the resulting actions or error messages

        # Iterate through each distance in the input list
        for distance in list_of_distances:
            try:
                # Explicitly raise ValueError if a distance is negative
                if distance < 0:
                    raise ValueError("Distance cannot be negative")

                # Action for very close distance (< 0.5 meters)
                elif distance < 0.5:
                    results.append("STOP")

                # Action for close distance (between 0.5 and 1 meter inclusive)
                elif distance <= 1:
                    results.append("SLOW")

                # Action for safe distance (> 1 meter)
                else:
                    results.append("MOVE FAST")

            # Catch custom negative values error and append its message
            except ValueError as error:
                results.append(f"INVALID DISTANCE: {error}")
            # Catch non-numeric input types (e.g., strings) and append a friendly message
            except TypeError as error:
                results.append("INVALID DISTANCE: Distance must be a number")
        # Return the complete list of calculated decisions
        return results


# Test code at the bottom (5 test cases)

robot = Robot("Robo1", 100)

test1 = [0.3, 1.5, 0.8, 2.0, 0.4]
test2 = [0.2, 0.5, 1, 1.5]
test3 = [2, 3, 0.7, 0.4]
test4 = [0.6, 1, 2.5, 0.1]
test5 = [0.3, -1, "5", 2]

print("Test 1:", robot.handling_distance(test1))
print("Test 2:", robot.handling_distance(test2))
print("Test 3:", robot.handling_distance(test3))
print("Test 4:", robot.handling_distance(test4))
print("Test 5:", robot.handling_distance(test5))