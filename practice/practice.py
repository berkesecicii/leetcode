groups = {}

groups["abt"] = ["bat"]          # Step 1: create key "abt" with a new list
groups["aet"] = ["eat"]          # Step 2: create key "aet" with a new list
print(groups)

groups["aet"].append("tea")      # Step 3: now "aet" exists → append works
print(groups)

print("aet" in groups)           # Step 4
print("xyz" in groups)
print(list(groups.values()))

print(sorted("tea"))             # Step 5
print("".join(sorted("tea")))
print("".join(sorted("eat")))
print("".join(sorted("bat")))
