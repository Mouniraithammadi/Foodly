import json
# import numpy as np
# from similarity import matcheArrys
from mongo import db


def read(path):
    if path.split(".")[-1] == "txt":
        with open(path, "r", encoding="utf-8") as f:
            t = f.read().split("\n")
        return t
    elif path.split(".")[-1] == "json":
        with open(path, "r", encoding="utf-8") as f:
            t = json.load(f)
        return t


def getIt(ingrd):
    if "Pour " in ingrd:
        return None
    returned = matches.get(ingrd)
    if returned is None:
        return ""
    return returned


def getMeals(ingredientsIDS: list):
    if len(ingredientsIDS) == 0:
        return []
    rslt = []
    meals = Meals

    for meal in meals:
        ids = [i.get("id") for i in meal["ingredients"]]
        check = [(id in ids) for id in ingredientsIDS]
        if (False not in check):
            rslt.append(meal)
    return rslt


def getMeals2(ingredientsIDS: list):
    if len(ingredientsIDS) == 0:
        return []
    rslt = []
    meals = Meals
    for meal in meals:
        ids = [i.get("id") for i in meal["ingredients"]]
        check = [(id in ids) for id in ingredientsIDS]
        item = [check.count(False),
                     meals.index(meal),
                     int(((len(check) - check.count(False)) / len(ingredientsIDS)) * 100)]
        if item not in rslt:
            rslt.append(item)
    rslt.sort(key=lambda x: (x[0]))
    if len(rslt) > 10:
        return [{"scor": k[2], "meal": meals[k[1]]} for k in rslt[:10]]
    else:
        return [{"scor": k[2], "meal": meals[k[1]]} for k in rslt]



Meals = read("files/meals_base.json")

# meals =read("files/chomicha_data.json")
matches = read("files/ingrd_conected.json")
ids = {t.get("title"): t.get("id") for t in read("files/ingredients.json")}
# for i in range(len(meals)):
#     del meals[i]["url"]
#     del meals[i]["recipe-info"]
#     del meals[i]["categories"]
#     del meals[i]["mots cles"]
#     count = 0
#     while True:
#         j = meals[i]["ingredients"][count]
#         rev = getIt(j)
#         if rev is None:
#             meals[i]["ingredients"].remove(j)
#         else:
#             print(f'{meals[i]["ingredients"].index(j)}  {j}')
#             meals[i]["ingredients"][meals[i]["ingredients"].index(j)] = {"all":j , "base": rev,"id":ids.get(rev)}
#             count +=1
#         if (count + 1) > len(meals[i]["ingredients"]):
#             break
# db["meals_base"].insert_many(Meals)
# with open("files/meals_base.json","w") as f:
#     json.dump(meals,f)
# print(matches.get("2 belles betteraves"))
