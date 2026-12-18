import os, tempfile, shutil
from flask import Flask, request, send_file, jsonify, send_from_directory, after_this_request
from flask_cors import CORS
import yt_dlp

app = Flask(__name__, static_folder=".")
CORS(app, expose_headers=["Content-Disposition"])

def valid(u):
    return u.startswith(("http://", "https://"))

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/api/info")
def info():
    url = request.args.get("url", "").strip()
    if not valid(url):
        return jsonify(error="URL invalide"), 400
    try:
        with yt_dlp.YoutubeDL({"quiet": True, "noplaylist": True}) as y:
            d = y.extract_info(url, download=False)
        return jsonify(title=d.get("title"), thumbnail=d.get("thumbnail"),
                       duration=d.get("duration"), uploader=d.get("uploader"))
    except Exception as e:
        return jsonify(error=str(e)), 400

@app.route("/api/download")
def download():
    url = request.args.get("url", "").strip()
    mode = request.args.get("mode", "video")
    if not valid(url):
        return jsonify(error="URL invalide"), 400
    tmp = tempfile.mkdtemp()
    opts = {"quiet": True, "noplaylist": True,
            "outtmpl": os.path.join(tmp, "%(title).80s.%(ext)s")}
    if mode == "audio":
        opts.update(format="bestaudio/best",
                    postprocessors=[{"key": "FFmpegExtractAudio", "preferredcodec": "mp3"}])
    else:
        opts.update(format="bv*[height<=1080]+ba/b", merge_output_format="mp4")
    try:
        with yt_dlp.YoutubeDL(opts) as y:
            y.extract_info(url, download=True)
        path = os.path.join(tmp, os.listdir(tmp)[0])

        @after_this_request
        def cleanup(resp):
            shutil.rmtree(tmp, ignore_errors=True)
            return resp

        return send_file(path, as_attachment=True)
    except Exception as e:
        shutil.rmtree(tmp, ignore_errors=True)
        return jsonify(error=str(e)), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
