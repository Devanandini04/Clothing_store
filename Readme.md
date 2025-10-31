# 🛍️ Virtual Clothing Store

A one-stop solution for quick clothes shopping. This app aggregates product listings from top e-commerce sites and will allow you to "try them on" using a video of yourself before you buy.

## ✨ Key Features

* **Live Product Aggregator:** Fetches real-time shopping results from Google Shopping (using SerpApi).
* **Unified Shopping Hub:** Search for a product (e.g., "blue t-shirt") and see the top 5 results from different retailers in one place.
* **Seamless Try-On Flow:** Takes you from a product listing directly to a dedicated "Try-On" page.
* **Video VTO (Planned):** The next major feature will be a video-based virtual try-on system.

## 🛠️ Tech Stack

| Area | Technologies |
| :--- | :--- |
| **Frontend** | React, React Router, Axios |
| **Backend** | Python, Flask, Flask-CORS |
| **Data API** | SerpApi (for Google Shopping) |
| **ML (Planned)**| (To be determined: Researching video/image-based VTO models) |

## 🚦 Project Status

This project is actively in development.

* [x] **Phase 1: Aggregator & UI Shell:** ✅ **Complete**
    * [x] Secure Flask backend API
    * [x] SerpApi integration for live product data
    * [x] React frontend with search and product display
    * [x] Routing from product to a placeholder Try-On page

* [ ] **Phase 2: Virtual Try-On (VTO):** ⏳ **In Research & Planning**
    * [ ] Research and select a suitable open-source VTO model.
    * [ ] Build the backend `/api/vto` endpoint and processing pipeline.
    * [ ] Implement the frontend video upload and result display.

## 🚀 Getting Started

To get a local copy up and running, follow these steps.

### Prerequisites

* Python 3.8+
* Node.js and npm
* A SerpApi API Key (get one from [serpapi.com](https://serpapi.com/))

### 1. Backend Setup

The backend server runs on `http://localhost:5001`.

```bash
# 1. Clone the repository
git clone [https://github.com/Devanandini04/Clothing_store.git](https://github.com/Devanandini04/Clothing_store.git)
cd Clothing_store/backend

# 2. Install Python dependencies
pip install Flask flask-cors google-search-results

# 3. Set your API Key (in Powershell)
# This key only lasts for your terminal session
$env:SERPAPI_KEY = "YOUR_API_KEY_GOES_HERE"

# 4. Run the backend server
python app.py
```

### 2. Frontend Setup

The frontend React app runs on `http://localhost:3000`.

```bash
# 1. Open a NEW terminal
cd Clothing_store/frontend

# 2. Install Node.js dependencies
npm install

# 3. Run the React app
npm start
```