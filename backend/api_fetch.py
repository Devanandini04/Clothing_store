# Import the necessary library from serpapi
import os
from serpapi import GoogleSearch

# PASTE YOUR API KEY HERE
# Replace the placeholder text with the real key you copied from the SerpApi dashboard
API_KEY = os.environ.get("SERPAPI_KEY")
if not API_KEY:
    raise ValueError("SERPAPI_KEY environment variable is not set. Please set it in your terminal.")
# Define the search parameters
params = {
    "api_key": API_KEY,
    "engine": "google_shopping",  # <--- This is the important line that selects the Shopping API
    "q": "men t-shirts",          # The product you're searching for
    "gl": "in"                    # Geographic location: 'in' is for India
}

# Create the search object and get the results
print("Fetching product data from Google Shopping...")
search = GoogleSearch(params)
results = search.get_dict()

# Extract and print the shopping results
if "shopping_results" in results:
    print("\n--- ✅ Success! Top 5 T-Shirt Results ---")
    
    shopping_results = results["shopping_results"]
    
    for result in shopping_results[:5]:
        print("-" * 20)
        print(f"Title:  {result.get('title')}")
        print(f"Price:  {result.get('price')}")
        print(f"Source: {result.get('source')}")
else:
    print("\n--- ❌ Error: Could not find shopping results. ---")
    print("Here is the raw response from the API:")
    print(results)