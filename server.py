import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="SchemaWatch AI Dashboard",
    description="Your autonomously generated live API layout documentation.",
    version="1.0.0"
)

@app.get("/openapi.json", include_in_schema=False)
def get_generated_spec():
    file_path = "templates/openapi.json"
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            import json
            return json.load(f)
    return {"openapi": "3.0.0", "info": {"title": "Pending Scan", "version": "1.0.0"}, "paths": {}}

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def serve_interactive_docs():
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>SchemaWatch AI - Live Docs</title>
        <link rel="stylesheet" href="https://unpkg.com" />
    </head>
    <body>
        <div id="swagger-ui"></div>
        <script src="https://unpkg.com"></script>
        <script>
            window.onload = () => {
                window.ui = SwaggerUIBundle({
                    url: '/openapi.json',
                    dom_id: '#swagger-ui',
                    deepLinking: true,
                    presets: [SwaggerUIBundle.presets.apis, SwaggerUIBundle.SwaggerUIStandalonePreset],
                    layout: "BaseLayout"
                });
            };
            setInterval(() => {
                window.ui.core.specActions.downloadSpec('/openapi.json');
            }, 4000);
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)
