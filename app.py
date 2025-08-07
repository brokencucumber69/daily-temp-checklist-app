from flask import Flask, render_template, request, redirect, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

DATA_FILE = 'data.json'
ITEMS_FILE = 'items.json'

# Load or initialize items
def load_items():
    if os.path.exists(ITEMS_FILE):
        with open(ITEMS_FILE, 'r') as f:
            return json.load(f)
    return {
        "Proteins": ["Chicken", "Beef"],
        "Cheese": ["Cheddar", "Mozzarella"],
        "Vegetables": ["Lettuce", "Tomato"],
        "Sauces": ["Mayo", "Ketchup"],
        "Storage": ["Freezer", "Fridge"]
    }

def save_items(items):
    with open(ITEMS_FILE, 'w') as f:
        json.dump(items, f)

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f)

@app.route('/')
def index():
    items = load_items()
    data = load_data()
    today = datetime.today().strftime('%Y-%m-%d')
    today_data = data.get(today, {})
    return render_template('index.html', items=items, today=today, today_data=today_data)

@app.route('/save', methods=['POST'])
def save():
    data = load_data()
    today = datetime.today().strftime('%Y-%m-%d')
    if today not in data:
        data[today] = {}
    for category, items in request.form.lists():
        data[today][category] = items
    save_data(data)
    return redirect('/')

@app.route('/add-item', methods=['POST'])
def add_item():
    category = request.form['category']
    item = request.form['item']
    items = load_items()
    if category in items:
        items[category].append(item)
    else:
        items[category] = [item]
    save_items(items)
    return redirect('/')

@app.route('/remove-item', methods=['POST'])
def remove_item():
    category = request.form['category']
    item = request.form['item']
    items = load_items()
    if category in items and item in items[category]:
        items[category].remove(item)
    save_items(items)
    return redirect('/')

@app.route('/new-day', methods=['POST'])
def new_day():
    # Does nothing here, as a new day is just a new key in the data file
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)