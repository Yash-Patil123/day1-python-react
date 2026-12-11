import { stocks } from "../data/stocks";

export const getGainers = (stocks) => {
  return stocks.filter((stock) => stock.change > 0);
};

export const getLosers =(stocks) =>{
    return stocks.filter((stock)=>stock.change < 0);
}

export const averagePrice = (stocks) => {
  const total = stocks.reduce((sum, stock) => {
    return sum + stock.price;
  }, 0);

  return total / stocks.length;
};

export const getHighestPriced = (stocks) => {
  return stocks.reduce((highest, stock) => {
    if (stock.price > highest.price) {
      return stock;
    } else {
      return highest;
    }
  });
};


export const formatPrice = (value) => {
  return value.toLocaleString("en-IN", {
    style: "currency",
    currency: "INR",
    minimumFractionDigits: 2,
  });
};

export const getHoldingsWithPrices = (holdings, stocks) => {
  return holdings.map((holding) => {
    const matchingStock = stocks.find((stock) => {
      return stock.symbol === holding.symbol;
    });

    return {
      ...holding,
      currentPrice: matchingStock.price,
    };
  });
};

export const calculateHoldingValues = (holding) => {
  const investedValue = holding.quantity * holding.avgPrice;

  const marketValue = holding.quantity * holding.currentPrice;

  const profitLoss = marketValue - investedValue;

  const profitLossPercentage =
    (profitLoss / investedValue) * 100;

  return {
    ...holding,
    investedValue,
    marketValue,
    profitLoss,
    profitLossPercentage,
  };
};

export const getPortfolioTotals = (portfolio) => {
  return portfolio.reduce(
    (total, holding) => {
      return {
        investedValue: total.investedValue + holding.investedValue,
        marketValue: total.marketValue + holding.marketValue,
        profitLoss: total.profitLoss + holding.profitLoss,
      };
    },
    {
      investedValue: 0,
      marketValue: 0,
      profitLoss: 0,
    }
  );
};