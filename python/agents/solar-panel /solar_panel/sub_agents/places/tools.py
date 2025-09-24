import os
import requests
import googlemaps
import json

def query_places_api(query: str) -> str:
    """
    Queries the Google Places API.
    """
    api_key = os.getenv("GOOGLE_PLACES_API_KEY")
    if not api_key:
        return "Error: GOOGLE_PLACES_API_KEY not found in environment variables."

    url = f"https://maps.googleapis.com/maps/api/place/textsearch/json?query={query}&key={api_key}"

    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.text
    except requests.exceptions.RequestException as e:
        return f"An error occurred: {str(e)}"

def get_street_view_image(address: str) -> str:
    """
    Gets a Street View image of a given address using the Google Street View Static API.
    """
    api_key = os.getenv("GOOGLE_PLACES_API_KEY")
    if not api_key:
        return "Error: GOOGLE_MAPS_API_KEY not found in environment variables."

    url = f"https://maps.googleapis.com/maps/api/streetview?size=600x400&location={address}&key={api_key}"

    return url

def get_satellite_image(address: str) -> str:
    """
    Gets a satellite image of a given address using the Google Maps Static API.
    """
    api_key = os.getenv("GOOGLE_PLACES_API_KEY")
    if not api_key:
        return "Error: GOOGLE_MAPS_API_KEY not found in environment variables."

    url = f"https://maps.googleapis.com/maps/api/staticmap?center={address}&zoom=18&size=600x400&maptype=satellite&key={api_key}"

    return url

def get_building_insights(latitude: float, longitude: float) -> str:
    """
    Gets building insights for a given latitude and longitude using the Google Solar API.
    """
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    if not api_key:
        return "Error: GOOGLE_MAPS_API_KEY not found in environment variables."

    url = f"https://solar.googleapis.com/v1/buildingInsights:findClosest?location.latitude={latitude}&location.longitude={longitude}&requiredQuality=HIGH&key={api_key}"

    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.text
    except requests.exceptions.RequestException as e:
        return f"An error occurred: {str(e)}"

def get_lat_lng_from_address(address: str) -> dict[str, float]:
    """
    Gets the latitude and longitude of a given address using the Google Maps Geocoding API.
    """
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    if not api_key:
        return "Error: GOOGLE_MAPS_API_KEY not found in environment variables."

    gmaps = googlemaps.Client(key=api_key)

    try:
        geocode_result = gmaps.geocode(address)
        if geocode_result:
            lat = geocode_result[0]["geometry"]["location"]["lat"]
            lng = geocode_result[0]["geometry"]["location"]["lng"]
            return {"latitude": lat, "longitude": lng}
        else:
            return "Error: Could not geocode address."
    except Exception as e:
        return f"An error occurred: {str(e)}"