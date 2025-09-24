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

"""Places API Agent."""
import os
from google.adk.agents import Agent

from .prompts import return_instructions_places
from .tools import query_places_api, get_street_view_image, get_satellite_image, get_building_insights, get_lat_lng_from_address


root_agent = Agent(
    model=os.getenv("ROOT_AGENT_MODEL"),
    name="places_agent",
    instruction=return_instructions_places(),
    tools=[query_places_api, get_street_view_image, get_satellite_image,get_building_insights, get_lat_lng_from_address],
)