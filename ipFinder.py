import requests

ip = requests.get("https://api.ipify.org").text
data = requests.get(f"http://ip-api.com/json/{ip}").json()

print("\nIP & Location Finder\n")
print("IP: ", ip)
print("Country: ", data["country"])
print("Region: ", data["regionName"])
print("City: ", data["city"])
print("ISP: ", data["isp"])
print("Timezone: ", data["timezone"])
print("Lattitude: ", data["lat"])
print("Longitude: ", data["lon"])