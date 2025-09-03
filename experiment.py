import typer
import json


app = typer.Typer()

filePath = "exp.json"

@app.callback()
def main_callback():
    """
    Program untuk membuat file JSON dengan nama pengguna.
    """

@app.command("e")
def enterToJson(username:str):
  data = {
    "name" : username
}
  with open(filePath,"w") as f:
   try:
    json.dump(data, f, indent=4)
   except json.JSONDecodeError as e:
    print(f"this is fuck*ing Error {e}")
   finally:
    print(f"name {username}")
    
if __name__ == "__main__":
    app()
 
