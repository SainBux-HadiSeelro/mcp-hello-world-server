import requests

url = "http://localhost:8000/mcp/" 

headers ={
    "accept": "application/json,text/event-stream",
}

body = {
    "jsonrpc": "2.0",
    "method": "tools/list",
    "id": 1,
    "params": {}
}

response = requests.post(url,headers=headers, json=body)

print (response.text)
print ("_"*50)



# run uv run python client.py      