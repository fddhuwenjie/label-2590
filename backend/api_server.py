"""后端API服务"""
from flask import Flask, jsonify, request
from flask_cors import CORS
import sys
import os

sys.path.insert(0, '/app')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from Backend import GameState, GameLogic, Database

app = Flask(__name__)
CORS(app)

db = Database()
games = {}


@app.route('/api/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({"status": "ok", "message": "Magic Tower API Server"})


@app.route('/api/game/new', methods=['POST'])
def new_game():
    """创建新游戏"""
    data = request.get_json() or {}
    game_id = data.get('game_id', 'default')
    state = GameState()
    logic = GameLogic(state)
    games[game_id] = {'state': state, 'logic': logic}
    return jsonify({"success": True, "game_id": game_id})


@app.route('/api/game/state/<game_id>', methods=['GET'])
def get_state(game_id):
    """获取游戏状态"""
    if game_id not in games:
        return jsonify({"error": "Game not found"}), 404
    state = games[game_id]['state']
    return jsonify(state.to_dict())


@app.route('/api/game/move/<game_id>', methods=['POST'])
def move(game_id):
    """移动玩家"""
    if game_id not in games:
        return jsonify({"error": "Game not found"}), 404
    data = request.get_json() or {}
    dx = data.get('dx', 0)
    dy = data.get('dy', 0)
    logic = games[game_id]['logic']
    result = logic.move_player(dx, dy)
    state = games[game_id]['state']
    return jsonify({
        "success": result,
        "message": state.message,
        "state": state.to_dict()
    })


@app.route('/api/saves', methods=['GET'])
def get_saves():
    """获取存档列表"""
    return jsonify(db.get_save_list())


@app.route('/api/save/<game_id>/<slot_name>', methods=['POST'])
def save_game(game_id, slot_name):
    """保存游戏"""
    if game_id not in games:
        return jsonify({"error": "Game not found"}), 404
    state = games[game_id]['state']
    success = db.save_game(slot_name, state)
    return jsonify({"success": success})


@app.route('/api/load/<slot_name>', methods=['GET'])
def load_game(slot_name):
    """加载存档"""
    data = db.load_game(slot_name)
    if data:
        return jsonify(data)
    return jsonify({"error": "Save not found"}), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8590)
