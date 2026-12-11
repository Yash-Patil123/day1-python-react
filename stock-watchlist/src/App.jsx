
import Header from "./components/Header";
import Footer from "./components/Footer";
import StockCard from "./components/StockCard";
import SummaryCards from "./components/SummaryCards";
import HoldingsTable from "./components/HoldingsTable";

import "./App.css";
import { stocks } from "./data/stocks.js";

function App() {
  return (
    <>
      <Header />

      <SummaryCards stocks={stocks} />

      <div className="stock-container">
        {stocks.map((stock) => (
          <StockCard
            key={stock.id}
            symbol={stock.symbol}
            name={stock.name}
            price={stock.price}
            change={stock.change}
          />
        ))}
      </div>

      <HoldingsTable />

      <Footer />
    </>
  );
}

export default App;
