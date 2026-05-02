from flask import Flask, request, jsonify
from dj_brain import DJBrain

app = Flask(__name__)
dj = DJBrain()

@app.route('/api/recommend', methods=['GET'])
def recommend_music():
    genre = request.args.get('genre')
    recommendation = dj.recommend_music(genre)
    return jsonify(recommendation)

@app.route('/api/mix', methods=['POST'])
def mix_tracks():
    data = request.json
    track1 = data['track1']
    track2 = data['track2']
    mixed_track = dj.mix_tracks(track1, track2)
    return jsonify({'mixed_track': mixed_track})

@app.route('/api/query', methods=['POST'])
def music_query():
    data = request.json
    query = data['query']
    response = dj.respond_to_music_query(query)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)
