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



def unique_values(values):
    duplicate = []
    unique = []
    for value in values:
        if value not in unique:
            unique.append(value)
    return unique



if __name__ == "__main__":
    print(count_duplicates(["a", "a", "a", "c", "b"]))  # should print 1
    print(unique_values(["a","b","c","a","e","f","c","d","d","a"])) # prints unique values