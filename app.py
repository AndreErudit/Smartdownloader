from flask import Flask, render_template, request
import yt_dlp

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():

    video = None

    if request.method == "POST":

        url = request.form["url"]

        ydl_opts = {
            'quiet': True
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)

            video = {
                "title": info["title"],
                "thumbnail": info["thumbnail"],
                "url": url
            }

    return render_template("index.html", video=video)


@app.route("/download", methods=["POST"])
def download():

    url = request.form["url"]
    quality = request.form["quality"]

    if quality == "mp3":
        ydl_opts = {
            'format': 'bestaudio',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3'
            }]
        }

    elif quality == "720":
        ydl_opts = {
            'format': 'best'
        }

    else:
        ydl_opts = {
            'format': 'best'
        }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return "Téléchargement terminé"


if __name__ == "__main__":
    app.run()