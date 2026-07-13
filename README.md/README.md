# VisionMoneyAI — Currency Note Recognition for Visually Impaired People

## Problem Statement
Visually impaired individuals cannot independently identify currency denominations, which risks errors during daily financial transactions.

## Proposed Solution
A Streamlit web application that captures a photo of an Indian currency note, uses ORB feature matching (OpenCV) to identify its denomination, and announces the result using text-to-speech.

## Technologies Used
- Python
- OpenCV (ORB feature detection and matching)
- Streamlit (web interface)
- pyttsx3 (text-to-speech)

## How It Works
1. The user captures or uploads an image of a currency note.
2. ORB keypoints are extracted from the image.
3. These keypoints are matched against a set of reference images, one for each denomination.
4. The denomination with the strongest match (above a confidence threshold) is selected.
5. The result is spoken aloud using text-to-speech.

## Installation and Setup
1. Clone this repository.
2. Install the required packages:
   pip install -r requirements.txt
3. Run the application:
   streamlit run app.py

## Usage
1. Open the app in your browser (Streamlit will give you a local link).
2. Use the camera input or upload a currency note image.
3. The app will display the detected denomination and announce it out loud.

## Results
The app successfully detects Indian currency notes (₹10, ₹20, ₹50, ₹100, ₹200, ₹500, ₹2000) using ORB feature matching against reference images.

## Future Scope
- Fake currency detection
- Recognition of damaged or folded notes
- Support for multiple countries' currencies
- Mobile app deployment with on-device text-to-speech

## References
- OpenCV documentation: https://docs.opencv.org/
- Streamlit documentation: https://docs.streamlit.io/