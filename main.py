import os
from flask import Flask
import requests
from urllib.parse import urlparse
from flask import request  # Import request from Flask

app = Flask(__name__)
port = int(os.environ.get("PORT", 3000))


@app.route("/")
def hello():
    return "Hello World!"


@app.route("/ping", methods=["GET"])
def ping():
    url = request.args.get("url")
    if not url:
        return {"error": "Missing 'url' query parameter"}, 400

    # Validate URL format
    try:
        result = urlparse(url)
        if not all([result.scheme, result.netloc]):
            return {"error": "Invalid URL format"}, 400
    except Exception as e:
        return {"error": f"URL parsing failed: {str(e)}"}, 400

    try:
        response = requests.get(url, timeout=5)
        return {
            "status": "success",
            "url": url,
            "status_code": response.status_code,
            "response_time_ms": response.elapsed.total_seconds() * 1000,
        }, 200
    except requests.exceptions.Timeout:
        return {"error": "Request timed out after 5 seconds"}, 408
    except requests.exceptions.ConnectionError as e:
        return {"error": f"Connection failed: {str(e)}"}, 503
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}, 500
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}, 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=port)
