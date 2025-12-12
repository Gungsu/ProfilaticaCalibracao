import requests
import json

# Defining the api-endpoint
url = 'https://api.abuseipdb.com/api/v2/blacklist'

querystring = {
    'confidenceMinimum':'90'
}

headers = {
    'Accept': 'application/json',
    'Key': '2a3fc70ff91eca780af81a422fdcc9325e7e5e118087abbb37e3a8084de06e98cf0a4735b82f4d8c'
}

response = requests.request(method='GET', url=url, headers=headers, params=querystring)

# Formatted output
decodedResponse = json.loads(response.text)

# Apenas os IPs
ipAddresses = [item['ipAddress'] for item in decodedResponse['data']]

# print (json.dumps(decodedResponse, sort_keys=True, indent=4))
# print (ipAddresses)
resultados = [{"ip": ip, "reason": "abuseip list"} for ip in ipAddresses]

# Exportar para um arquivo JSON
with open('banned-ips.json', 'w') as f:
    json.dump(resultados, f, indent=4)
