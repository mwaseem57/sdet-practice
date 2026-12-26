def count_duplicates(values):
    seen = []
    duplicates = []
    for value in values:
        if value in seen:
            if value not in duplicates:
                duplicates.append(value)
        else:
            seen.append(value)
            
    return len(duplicates)


if __name__ == "__main__":
    print(count_duplicates(["a", "a", "a", "c", "b"]))  # should print 1