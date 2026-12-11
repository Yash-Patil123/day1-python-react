
import { holdings } from "../data/holdings";
import { stocks } from "../data/stocks";

import {
  getHoldingsWithPrices,
  calculateHoldingValues,
  getPortfolioTotals,
} from "../utils/stockUtils";

function HoldingsTable() {
  // Match holdings with current stock prices
  const portfolio = getHoldingsWithPrices(holdings, stocks);

  // Calculate invested value, market value and profit/loss
  const calculatedPortfolio = portfolio.map(calculateHoldingValues);

  // Calculate overall portfolio totals
  const totals = getPortfolioTotals(calculatedPortfolio);

  return (
    <div className="holdings-container">
      <h2>Portfolio Holdings</h2>

      <table>
        <thead>
          <tr>
            <th>Symbol</th>
            <th>Quantity</th>
            <th>Avg Price</th>
            <th>Current Price</th>
            <th>Invested Value</th>
            <th>Market Value</th>
            <th>P&L</th>
            <th>P&L %</th>
          </tr>
        </thead>

        <tbody>
          {calculatedPortfolio.map((holding) => (
            <tr key={holding.symbol}>
              <td>{holding.symbol}</td>
              <td>{holding.quantity}</td>
              <td>{holding.avgPrice}</td>
              <td>{holding.currentPrice}</td>
              <td>{holding.investedValue.toFixed(2)}</td>
              <td>{holding.marketValue.toFixed(2)}</td>
              <td className={holding.profitLoss >= 0 ? "profit" : "loss"}>
                {holding.profitLoss.toFixed(2)}
              </td>
              <td className={holding.profitLossPercentage >= 0 ? "profit" : "loss"}>
                {holding.profitLossPercentage.toFixed(2)}%
              </td>
            </tr>
          ))}

          {/* Portfolio Total Row */}
          <tr>
            <th>Total</th>
            <th></th>
            <th></th>
            <th></th>
            <th>{totals.investedValue.toFixed(2)}</th>
            <th>{totals.marketValue.toFixed(2)}</th>
            <th>{totals.profitLoss.toFixed(2)}</th>
            <th></th>
          </tr>
        </tbody>
      </table>
    </div>
  );
}

export default HoldingsTable;
