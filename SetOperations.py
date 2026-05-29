#ADD ELEMENT
skills = {"Python","SQL","AI"}
skills.add("FastAPI")
print(skills)

F = {1,2,3,4,4,14,1,12,11,1,5,5,5}
print(F)
F.add("Thoheed")
print(F)

#2->ADD MULTIPLE VALUES
skills = {"Python","SQL","AI"}
skills.update(["Git","Docker"])
print(skills)

# 3 -> REMOVE ELEMENT

skills = {"Python", "SQL", "AI"}
skills.remove("SQL")
print(skills)

# 4 -> SAFE REMOVE
skills = {"Python", "SQL", "AI"}
skills.discard("java")
print(skills)

 # 5 -> REMOVE RANDOM ITEM

skills = {"Python", "SQL", "AI"}
skills.pop()
print(skills)

#6->CLEAR ENTIRE SET
skills = {"Python", "SQL", "AI"}
skills.clear()
print(skills)

#7->CHECK EXISTENCE
skills = {"Python", "SQL", "AI"}
print("python" in skills)

#MAHEMATICAL OPERATIONS
variable1 = {23,30,45,60}
variable2 = {6,8,23,30}
#8-> UNION ()
print(variable1|variable2)
print(variable1 & variable2)
print(variable1.union(variable2))
#9->INTERSECTION()
print(variable1.intersection(variable2))
#10->DIFFERENCE
print(variable1 - variable2)
print(variable2 - variable1)
#11->SYMMETRIC DIFFERENCE
print(variable1 ^ variable2)
#12->SUBSET
print(variable1.issubset(variable2))
print(variable2.issubset(variable1))
#13->SUPERSET
print(variable2.issuperset(variable1))
print(variable1.issuperset(variable2))
#14->DISJOINT
print(variable2.isdisjoint(variable1))
print(variable1.isdisjoint(variable2))