# Common words finder

s1 = input("Sentence 1: ").lower()
s2 = input("Sentence 2: ").lower()
 
words1 = set(s1.split())
words2 = set(s2.split())
 
common = words1 & words2
print("Common words:", sorted(common))
 
# Your turn:

# 1. all_words = words1 | words2
all_words = words1 | words2
print("All words:", sorted(all_words))

# 2. counts = (len(common), len(all_words))
counts = (len(common), len(all_words))
print("Counts:", counts)

# 3. c, a = counts  then print c and a
c, a = counts

print("Common word count:", c)
print("All word count:", a)

# Bonus: sorted(words1 ^ words2)
print("Unique words:", sorted(words1 ^ words2))