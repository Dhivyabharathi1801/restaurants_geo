import pandas as pd
import folium
from folium.plugins import MarkerCluster

# Load dataset
df = pd.read_csv("restaurants_geo.csv")

# Create base map (centered around Chennai)
map_center = [df["latitude"].mean(), df["longitude"].mean()]
restaurant_map = folium.Map(location=map_center, zoom_start=12)

# Create marker cluster
marker_cluster = MarkerCluster().add_to(restaurant_map)

# Add restaurant markers
for _, row in df.iterrows():
    folium.Marker(
        location=[row["latitude"], row["longitude"]],
        popup=f"{row['restaurant_name']}<br>Rating: {row['aggregate_rating']}",
        icon=folium.Icon(color="blue", icon="cutlery", prefix="fa")
    ).add_to(marker_cluster)

# Save map
restaurant_map.save("restaurant_locations.html")

print("Map created successfully: restaurant_locations.html")