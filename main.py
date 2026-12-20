from flask import Flask , request
import json
from Food import getMeals2

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

app = Flask(__name__)






@app.route("/", methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        data = request.get_json()
        print(data)
        ingrd =data.get("ingredients")
        print(ingrd)
        wajbat = getMeals2(ingrd)
        if wajbat is not None and len(wajbat)!=0:
            return {"valid" : True , "meals" : wajbat}
        return  {"valid" : False }
    else:
        return "<h1>niceeee </h1>"


if __name__ =="__main__":
    app.run(debug=True)
