🚌 BusEase — Coimbatore Smart Transit Intelligence

BusEase is a machine learning-based transit platform designed to help commuters make smarter bus travel decisions. It predicts bus crowd levels and seat availability using route, stop, time, day, and travel-pattern features, while also providing upcoming bus timings, travel-time estimates, fare information, and commuter recommendations.

🚀 Features

🚌 Crowd level prediction — Empty, Moderate, or Crowded

💺 Seat availability prediction — No Seat, Limited, or Available

🕐 Upcoming bus timing information

📍 Route and stop-based transit information

⏱️ Travel-time estimation between stops

💰 Estimated bus fare

🌱 Estimated CO₂ savings

🎓 College-stop and commuter-focused recommendations

📊 Feature importance analysis

🖥️ Interactive Streamlit web application

🧪 Unit and integration testing

🤖 Machine Learning

BusEase uses an ensemble learning approach combining:

Random Forest Classifier

Gradient Boosting Classifier

Soft Voting Ensemble

Separate models are used for:

Crowd-level prediction

Seat-availability prediction

Feature Engineering

The model uses engineered features including:

Route

Direction

Time slot

Day

Stop

Stop index

Peak-hour indicator

Weekend indicator

Hour

Morning/evening indicators

Slot signal

Stop × peak interaction

Stop × hour interaction

Route × peak interaction

🛠️ Tech Stack

Python

Pandas

NumPy

Scikit-learn

Random Forest

Gradient Boosting

Ensemble Learning

Feature Engineering

Joblib

Streamlit

Python unittest

🏗️ Project Structure

BusEase/
│
├── app/
│   └── app.py
│
├── model/
│   └── model.pkl
│
├── data/
│   └── final_bus_data.csv
│
├── tests/
│   ├── test_app.py
│   └── test_transit_engine.py
│
└── README.md

⚙️ How It Works

User selects route, source, destination,
time and day
        ↓
Feature Engineering
        ↓
ML Prediction
        ↓
Crowd + Seat Availability
        ↓
Transit Information
        ↓
Commuter Recommendation

💻 Installation

Clone the repository:

git clone <YOUR_GITHUB_REPOSITORY_URL>
cd BusEase

Create a virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

Install the required packages:

pip install -r requirements.txt

▶️ Run the Application

streamlit run app/app.py

🧪 Testing

BusEase includes tests for:

Route coverage

Time conversion

Travel-time calculations

Fare and distance calculations

Upcoming bus logic

ML prediction pipeline

Streamlit application rendering

Run the tests using:

python -m unittest discover

📊 Example Prediction

Crowd Level: Moderate
Seat Availability: Limited

Next Bus: 8:15 AM
Estimated Travel Time: 30 minutes
Estimated Fare: ₹XX

🎯 Problem Statement

Public and private bus commuters often have limited information about expected crowd levels, seat availability, and upcoming buses. This can make daily travel unpredictable, particularly during peak hours and around college or major transit stops.

BusEase aims to provide data-driven transit intelligence to help commuters choose better travel options.

🔮 Future Improvements

Real-time passenger telemetry

Live traffic integration

GPS-based bus tracking

Real-time crowd updates

Weather and festival-aware predictions

More routes and stops

Mobile application

Cloud deployment

👩‍💻 Author

Preethika
MSc Data Science

📌 Project Status

Machine Learning + Streamlit Application
