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

"""Tools for the Image Analysis Agent."""
from google import genai
from google.genai import types
import base64
from google.adk.tools import FunctionTool

def analyze_image_from_gcs(gcs_uri: str, title: str) -> dict:
    """
    Analyzes an image from a GCS bucket to determine if it's a good
    representation of the title.

    Args:
        gcs_uri: The GCS URI of the image to analyze.
        title: The title to compare the image against.

    Returns:
        A dictionary containing the analysis results, including a score and a
        reasoning.
    """
    client = genai.Client(
      vertexai=True,
      project="vertexai-demo-420409",
      location="global",
    )

    image1 = types.Part.from_uri(
      file_uri=gcs_uri,
      mime_type="image/jpeg",
    )
    text1 = types.Part.from_text(text=f"""As an expert food reviewer, analyze the following image and determine if it is a good representation of the dish titled '{title}'. Provide a score from 1 to 10 and a brief reasoning for your score.""")

    model = "gemini-2.0-flash-001"
    contents = [
        types.Content(
        role="user",
        parts=[
            image1,
            text1
        ]
        )]

    response = client.models.generate_content(
        model=model,
        contents=contents,
    )

    return response

analyze_image = FunctionTool(
    func=analyze_image_from_gcs,
)