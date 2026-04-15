

str = "test"

def is_unique(s):
    for i in range(len(s)):
        for j in range(i+1,len(s)):
            if s[i] == s[j]:
                return False
    return True
    
print(is_unique(str))

#In this case the runtime is O(N^2) runtime and O(1) space 

#This solution is better in terms of space, but worst than HashTable solution in terms of runtime
            