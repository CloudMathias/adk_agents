# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
import requests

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