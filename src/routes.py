from flask import Blueprint, jsonify, request
from models import Task

""" 
Task CRUD(Create, Read, Update, Delete)
"""

task_bp = Blueprint('task', __name__)

@task_bp.route('/', methods=['GET'])
def list_tasks():
    
    todos = Task.query.all() # SELECT * FROM todos; # [<Task 1>, <Task 2>, ...]
    todos = [task.serialize() for task in todos] # [{"id": 1}, {"id": 2}, ] 
    
    return jsonify({
        "results": todos,
        "message": "list of tasks",
        "status": "success"
    }), 200
    
@task_bp.route('/add', methods=['POST'])
def insert_task():
    data = request.get_json()
    
    if not 'title' in data or not data.get("title"):
        return jsonify({
            "message": "Title is required",
            "status": "error"
        }), 400
        
    if not 'description' in data or not data.get("description"):
        return jsonify({
            "message": "Description is required",
            "status": "error"
        }), 400
    
    task = Task()
    task.title = data.get("title")
    task.description = data.get("description")
    task.save()
    
    if task:
        return jsonify({
            "result": task.serialize(),
            "message": "Task created successfully!",
            "status": "success" 
        })
    else:
        return jsonify({
            "result": None,
            "message": "Error to create task, please try again!",
            "status": "Error"
        }), 400
        
@task_bp.route('/<int:id>/update', methods=['PUT'])
def update_task(id):
    data = request.get_json()
    
    if not 'title' in data or not data.get("title"):
        return jsonify({
            "message": "Title is required",
            "status": "error"
        }), 400
        
    if not 'description' in data or not data.get("description"):
        return jsonify({
            "message": "Description is required",
            "status": "error"
        }), 400
    
    task = Task.query.get(id)
    
    if not task:
        return jsonify({
            "result": None,
            "message": f"Error, the task with id {id} not exists",
            "status": "Error"
        }), 404
    
    task.title = data.get("title")
    task.description = data.get("description")
    task.update()
    
    if task:
        return jsonify({
            "result": task.serialize(),
            "message": "Task updated successfully!",
            "status": "success" 
        })
    else:
        return jsonify({
            "result": None,
            "message": "Error to create task, please try again!",
            "status": "Error"
        }), 400
      
@task_bp.route('/<int:id>/delete', methods=["DELETE"])
def delete_task(id):
    
    task = Task.query.get(id)
    
    if not task:
        return jsonify({
            "result": None,
            "message": f"Error, the task with id {id} not exists",
            "status": "Error"
        }), 404
        
    task.delete()
    
    return jsonify({
        "result": None,
        "message": "Task deleted successfully!",
        "status": "success"
    }), 200