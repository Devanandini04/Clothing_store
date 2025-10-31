import React, { useState } from 'react';
import axios from 'axios';
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
import './App.css'; // Import our new styles

// --- Page 1: The Search Page ---
function SearchPage() {
  const [query, setQuery] = useState('blue t-shirt');
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(false);

  // This function calls our backend
  const handleSearch = async (e) => {
    e.preventDefault(); // Stop the page from reloading
    setLoading(true);
    setProducts([]);

    try {
      // Call your backend API (running on port 5001)
      const response = await axios.get(`http://localhost:5001/search/${query}`);
      setProducts(response.data);
    } catch (error) {
      console.error('Error fetching products:', error);
      // Handle the case where no products are found
      if (error.response && error.response.status === 404) {
        console.log("No products found.");
      }
    }
    setLoading(false);
  };

  return (
    <div className="SearchPage">
      <h1>Virtual Clothing Store</h1>
      <form onSubmit={handleSearch}>
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />
        <button type="submit">Search</button>
      </form>

      {loading && <p>Loading...</p>}

      <div className="product-list">
        {products.map((product, index) => (
          <div key={index} className="product-item">
            <img src={product.image} alt={product.title} />
            <h4>{product.title}</h4>
            <p>{product.price} ({product.source})</p>
            
            {/* THIS IS THE LINK YOU WANTED */}
            {/* It links to the /tryon page and passes all the product data */}
            <Link 
              className="try-on-link"
              to="/tryon" 
              state={{ product: product }} 
            >
              Try On
            </Link>
          </div>
        ))}
      </div>
    </div>
  );
}


// --- Page 2: The Virtual Try-On Page (Placeholder) ---
function VTOPage() {
  const location = useLocation();
  const { product } = location.state; // Get the product data we passed in

  return (
    <div className="VTOPage">
      <h1>Virtual Try-On</h1>
      
      {/* Show the product we're trying on */}
      <div className="product-item" style={{maxWidth: '300px', margin: 'auto'}}>
        <img src={product.image} alt={product.title} />
        <h4>{product.title}</h4>
        <p>{product.price}</p>
      </div>

      <hr style={{margin: '24px 0'}} />

      <h2>This is where the user will upload their video!</h2>
      {/* We will build this part in Phase 2 */}
      
      <Link to="/">← Back to Search</Link>
    </div>
  );
}


// --- Main App: This sets up the URL routing ---
function App() {
  return (
    <Router>
      <div className="App">
        <Routes>
          <Route path="/" element={<SearchPage />} />
          <Route path="/tryon" element={<VTOPage />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;