from flask import Flask,render_template,redirect,session,request,jsonify,url_for

app = Flask(__name__)

#Initial data in todo list:
items = [
    {'id':i,"name":f"Item{i}","description":f"This is item {i}" } for i in range(1,6)
]

@app.route('/')
def home():
    global items
    return render_template('index.html',item_data = items)

# GET : Retrieve all the items

@app.route("/items",methods = ['GET'])
def get_items():
    return jsonify(items)

#Get :retrieve a specific item by id
@app.route('/items/<int:item_id>',methods = ['GET'])
def get_item(item_id):
    item = next((item for item in items if item['id']==item_id),None)
    if item is None:
        return jsonify({"error":"Item not found"})
    return jsonify(item)

#Post : create a new task
@app.route('/items/create',methods=['POST'])
def create_item():
    if not request.form or not 'name' in request.form:
        return jsonify({"error":"Name is required"})
    new_item = {
        "id": items[-1]['id'] + 1 if items else 1,
        "name": request.form['name'],
        "description": request.form.get('description', '')
    }
    items.append(new_item)
    return redirect(url_for('home'))
    
#Put : Update an existing item
@app.route('/update_item', methods=['POST'])
def update_item():
    if 'id' not in request.form:
        return jsonify({"error": "Item id is required"}), 400
    item_id = int(request.form['id'])
    item = next((item for item in items if item['id'] == item_id), None)
    if item is None:
        return jsonify({"error": "Item not found"}), 404

    item['name'] = request.form.get('name', item['name'])
    item['description'] = request.form.get('description', item['description'])
    return redirect(url_for('home'))

# DELETE : Delete an item
@app.route('/delete_item', methods=['POST'])
def delete_item():
    item_id = int(request.form['id'])
    global items
    items = [item for item in items if item['id'] != item_id]
    return redirect(url_for('home'))


if __name__=="__main__":
    app.run(debug=True)