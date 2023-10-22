import pymongo
import yaml
cred = "mongodb+srv://dragoo:mounir2002@atlascluster.udlfih7.mongodb.net/?retryWrites=true&w=majority"


client = pymongo.MongoClient(cred)


with open('files/config.yaml') as f:
    config = yaml.load(f, Loader=yaml.FullLoader)


db = client[config["DATABASE"]]
chat = db[config["COLLECTION"]]

similar = db["matches"]

# ingrd = []
# meals = {}


def set_ingredient(name, id,  rol):
    meal = {
        'name': name,
        'rol': rol,
        'id': id
    }
    chat.insert_one(meal)
    return meal



def set_meal(title , id , ingredients , descrption ="Nothing"):
    meal = {"name":title,
            "id" :id,
            "ingredients" : ingredients,
            "descrption" : descrption}
    chat.insert_one(meal)
    return meal












