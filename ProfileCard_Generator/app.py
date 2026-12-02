from urllib.parse import urlparse

from flask import Flask, render_template, request

app = Flask(__name__)

def is_valid_image_url(value):
    """Accept only absolute HTTP(S) URLs with a hostname."""
    if not value:
        return True
    try:
        parsed = urlparse(value)
        return parsed.scheme in ("http", "https") and bool(parsed.netloc)
    except ValueError:
        return False

@app.route("/", methods=["GET", "POST"])
def index():
    profile = None
    error = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        bio = request.form.get("bio", "").strip()
        image_url = request.form.get("image_url", "").strip()

        if not name:
            error = "Please enter your name."
        elif len(name) > 60:
            error = "Name must be 60 characters or fewer."
        elif not bio:
            error = "Please enter a short bio."
        elif len(bio) > 300:
            error = "Bio must be 300 characters or fewer."
        elif not is_valid_image_url(image_url):
            error = "Image URL must be a valid link beginning with http:// or https://."

        if not error:
            profile = {
                "name": name,
                "bio": bio,
                "image_url": image_url,
                "initial": name[0].upper(),
            }

    return render_template("index.html", profile=profile, error=error)

if __name__ == "__main__":
    app.run(debug=True)
