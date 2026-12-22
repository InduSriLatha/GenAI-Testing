import json

test_cases={
    "id":"TC001",
    "title":"verify login success",
    "precondition":"Chrome Browser",
    "expected":"Login Success"
}

with open("test.json","w") as f:
    json.dump(test_cases, f, indent=2)

print("Data Saved!")


#Load Data

with open("test.json","r") as f:
    loaded_data = json.load(f)


print("ID: ",loaded_data["id"])
print("Title: ",loaded_data["title"])