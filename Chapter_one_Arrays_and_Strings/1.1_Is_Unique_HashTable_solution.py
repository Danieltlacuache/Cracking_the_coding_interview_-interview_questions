

str = "test"

str_input_two = "out"

def is_unique(s):
    hash_table = set()

    for c in s:
        if c in hash_table:
            return False
        
        hash_table.add(c)
    return True

print(is_unique(str_input_two))

#In this case the runtime is O(N) runtime and O(N) space 