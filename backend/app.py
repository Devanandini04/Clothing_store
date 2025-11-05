# 1. All imports go at the top
import os
from flask import Flask, jsonify
from serpapi import GoogleSearch  # Yeh 'google-search-results' library se aata hai
from flask_cors import CORS      # Yeh React ke liye zaroori hai

# 2. Create the app instance and enable CORS
app = Flask(__name__)
CORS(app)  # Yeh React ko is server se baat karne dega

# 3. Define your API KEY
API_KEY = os.environ.get("SERPAPI_KEY")
if not API_KEY:
    raise ValueError("SERPAPI_KEY environment variable is not set. Please set it in your terminal.")

# --- API Routes ---

# 4. Main "home" route
@app.route("/")
def home():
    return jsonify({"message": "Welcome! The server is running."})

# 5. This is the route for fetching products
@app.route("/search/<string:query>")
def search_products(query):
    """
    Yeh function /search/ke-baad-kuch-bhi se trigger hota hai
    """
    print(f"Received a request to search for: {query}")

    params = {
      "api_key": API_KEY,
      "engine": "google_shopping",
      "q": query.replace("-", " "),  # 'blue-tshirt' ko 'blue tshirt' bana deta hai
      "gl": "in"
    }

    print("Fetching product data from Google Shopping...")
    search = GoogleSearch(params)
    results = search.get_dict()

    # --- YEH LOGIC AAPKE api_fetch.py SE AAYA HAI ---
    shopping_results = results.get("shopping_results")

    if shopping_results:
        print(f"\n--- ✅ Success! Found {len(shopping_results)} results for {query} ---")
        
        products_list = []
        
        # Pehle 5 results ke liye loop karo
        for item in shopping_results[:5]:
            product_data = {
                "title": item.get("title"),
                "price": item.get("price"),
                "source": item.get("source"),
                "image": item.get("thumbnail"), # Image URL
                "link": item.get("link")        # Original product link
            }
            products_list.append(product_data)
            
        # 5 products ki list ko JSON banakar bhejo
        return jsonify(products_list)
    
    else:
        # Agar koi result nahi mila
        print(f"\n--- ❌ Error: Could not find shopping results for {query} ---")
        return jsonify({"error": "No shopping results found"}), 404

# --- Run the App ---
if __name__ == '__main__':
    # Server ko port 5001 par chalao
    app.run(debug=True, port=5001)
    # --- VIRTUAL TRY-ON (VTO) ENDPOINT ---
@app.route('/api/vto', methods=['POST'])
def handle_vto():
    """
    Handles the image-to-image virtual try-on.
    Receives a user image and a product image.
    """
    
    # 1. TODO: Get images from the frontend (user_image, product_image)
    
    # 2. TODO: Pre-process the images
    
    # 3. TODO: Call the HR-VITON model script
    # This is the "dummy" part for now
    
    # 4. TODO: Get the result image
    
    # 5. For now, just return a success message
    print("VTO Endpoint was called successfully!")
    
    # We will eventually send back the final image file
    return jsonify({"message": "VTO endpoint is working!"})