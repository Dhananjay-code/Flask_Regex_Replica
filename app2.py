from flask import Flask, render_template_string, request
import re

app = Flask(__name__)

# The HTML template with CSS to make it look clean like a real tool
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Regex Matcher Clone</title>
    <style>
        body { font-family: 'Inter', sans-serif; background-color: #f4f7f6; padding: 40px; }
        .container { max-width: 600px; margin: auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
        h2 { color: #333; margin-top: 0; }
        label { font-weight: bold; display: block; margin-bottom: 5px; color: #555; }
        input[type="text"], textarea { width: 100%; padding: 10px; margin-bottom: 20px; border: 1px solid #ddd; border-radius: 4px; box-sizing: border-box; font-family: monospace; }
        input[type="submit"] { background-color: #007bff; color: white; border: none; padding: 10px 20px; border-radius: 4px; cursor: pointer; font-size: 16px; }
        input[type="submit"]:hover { background-color: #0056b3; }
        .results { margin-top: 30px; border-top: 2px solid #eee; pt: 20px; }
        .match-item { background: #e7f3ff; border-left: 4px solid #007bff; padding: 10px; margin-bottom: 10px; font-family: monospace; }
        .no-match { color: #d9534f; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <h2>Regex Matcher Clone</h2>
        <form method="POST">
            <label for="regex">Regular Expression:</label>
            <input type="text" name="regex" id="regex" placeholder="e.g. [a-z0-9]+">
            
            <label for="test_string">Test String:</label>
            <textarea name="test_string" id="test_string" rows="5" placeholder="Enter text to search here..."></textarea>
            
            <input type="submit" value="Submit Matches">
        </form>

        {% if matches is not none %}
        <div class="results">
            <h3>Matches Found:</h3>
            {% if matches %}
                {% for match in matches %}
                    <div class="match-item">
                        <strong>Match:</strong> {{ match.text }} <br>
                        <small>Indices: {{ match.start }} to {{ match.end }}</small>
                    </div>
                {% endfor %}
            {% else %}
                <p class="no-match">No matches found for that pattern.</p>
            {% endif %}
        </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def regex_matcher():
    matches = None
    if request.method == 'POST':
        regex_pattern = request.form.get('regex')
        test_string = request.form.get('test_string')
        
        try:
            # Use finditer to get match objects (text + index locations)
            raw_matches = re.finditer(regex_pattern, test_string)
            matches = []
            for m in raw_matches:
                matches.append({
                    'text': m.group(),
                    'start': m.start(),
                    'end': m.end()
                })
        except re.error:
            # Handle invalid regex patterns gracefully
            matches = [] 

    return render_template_string(HTML_TEMPLATE, matches=matches)

if __name__ == '__main__':
    app.run(debug=True)