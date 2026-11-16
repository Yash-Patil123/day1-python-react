function StockCard({symbol,name,price,change}){
    return (
        <div className="stock-card">
            <h2>{symbol}</h2>
            <p>{name}</p>
            <h3>₹{price}</h3>
            <p style={{color: change>=0 ? "green":"red"}}>
                Change:{change}%
            </p>
        </div>
    )
}


export default StockCard;