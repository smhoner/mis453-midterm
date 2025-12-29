from fastmcp import FastMCP
import requests

# Create the MCP server
mcp = FastMCP("Language Assistant")

# Backend API URL
API_URL = "http://127.0.0.1:8000/process"

@mcp.tool()
def identify_and_translate(text: str) -> str:
    """
    Identifies the language of the text and translates it to German if it is English.
    """
    try:
        response = requests.post(API_URL, json={"text": text})
        
        if response.status_code == 200:
            data = response.json()
            lang = data['detected_language']
            trans = data.get('translation')
            note = data.get('note')
            
            if trans:
                return f"Language: {lang}\nTranslation (DE): {trans}"
            else:
                return f"Language: {lang}\nNote: {note}"
        else:
            return f"Error: API returned {response.status_code}"
            
    except Exception as e:
        return f"Error connecting to API: {str(e)}"

if __name__ == "__main__":
    mcp.run()
