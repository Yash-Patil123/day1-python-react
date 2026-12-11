import {
  getGainers,
  getLosers,
  averagePrice,
  formatPrice,
} from "../utils/stockUtils";

function SummaryCards({ stocks }) {
  const totalStocks = stocks.length;
  const gainers = getGainers(stocks).length;
  const losers = getLosers(stocks).length;
  const avgPrice = averagePrice(stocks);

  return (
    <div className="summary-container">
      <div className="summary-card">
        <h3>Total Stocks</h3>
        <p>{totalStocks}</p>
      </div>

      <div className="summary-card">
        <h3>Gainers</h3>
        <p>{gainers}</p>
      </div>

      <div className="summary-card">
        <h3>Losers</h3>
        <p>{losers}</p>
      </div>

      <div className="summary-card">
        <h3>Average Price</h3>
        <p>{formatPrice(avgPrice)}</p>
      </div>
    </div>
  );
}

export default SummaryCards;