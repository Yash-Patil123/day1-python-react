import Header from "./components/Header";
import Footer from "./components/Footer";
import StockCard from "./components/StockCard"
import "./App.css";

function App(){
  const stocks=[
    { symbol: "INFY", name: "Infosys", price: 1520.50, change: 2.5 },
    { symbol: "TCS", name: "Tata Consultancy Services", price: 3500.75, change: -1.2 },
    { symbol: "WIPRO", name: "Wipro", price: 450.25, change: 1.8 },
    { symbol: "HDFCBANK", name: "HDFC Bank", price: 1650.00, change: -0.5 },
    { symbol: "RELIANCE", name: "Reliance Industries", price: 1250.50, change: 3.2 }
  ];

  return(
    <div>
      <Header/>

      <div className="stock-container">
        {stocks.map((stock)=>(
          <StockCard
            key={stock.symbol}
            symbol={stock.symbol}
            name={stock.name}
            price={stock.price}
            change={stock.change}
          />
        ))}

      </div>
      <Footer/> 
    
    </div>
  );


}

export default App;