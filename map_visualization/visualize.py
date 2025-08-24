import requests
import folium

SERVER_URL = "https://your-deployed-app.herokuapp.com/locations"  # Replace with your cloud app URL

response = requests.get(SERVER_URL)
locations = response.json()

if locations:
    last_loc = locations[-1]
    map_ = folium.Map(location=[last_loc['lat'], last_loc['lon']], zoom_start=15)

    for loc in locations:
        folium.Marker([loc['lat'], loc['lon']]).add_to(map_)

    map_.save("map.html")
    print("Map saved as map.html")
else:
    print("No locations available")