# List

durations = [120, 150, 90, 200, 180]
print(durations[0])
print(len(durations))

# For loop

for duration in durations:
    print(f"This takes {duration} ms")


# If condition

for duration in durations:
    if duration > 150:
        print(f"Slow: {duration} ms")

# Function

def count_slow(items, limit):
    count = 0
    for item in items:
        if item > limit:
            count +=1
    return count

print(count_slow(durations, 180))


def total_duration(items):
    total = 0
    for item in items:
        total += item
    return total

print(f"The total duration is {total_duration(durations)} ms")


def find_slowest(items):
    if not items:
        return None
    slowest = items[0]
    for item in items:
        if item > slowest:
            slowest = item
    return slowest

print(f"The slowest duration is {find_slowest(durations)} ms")


def find_fastest(items):
    if not items:
        return None
    fastest = items[0]
    for item in items:
        if item <= fastest:
            fastest = item
    return fastest

print(f"The fastest duration is {find_fastest(durations)}ms")


def average_duration(items):
    if not items:
        return None
    avg_duration = total_duration(items)/len(items)
    return avg_duration

print(f"The average duration is {average_duration(durations)} ms")