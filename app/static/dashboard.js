document.addEventListener('DOMContentLoaded', () => {
  const app = document.getElementById('app');
  const sections = [
    'winners',
    'losers',
    'transactions',
    'orderbook',
    'market'
  ];

  const loadSection = (id) => {
    const section = document.createElement('section');
    section.className = 'section';
    section.id = id;
    app.appendChild(section);
    return section;
  };

  const renderWinners = (winners) => {
    const section = document.getElementById('winners');
    section.innerHTML = `<h2>Top 5 Crypto Winners (7d)</h2><table><tr><th>Pair</th><th>7d Change (%)</th><th>Price (USD)</th></tr>`;
    winners.forEach(w => {
      const tr = document.createElement('tr');
      tr.innerHTML = `<td>${w.pair}</td><td>${w.price_change_7d}</td><td>${w.price_usd}</td>`;
      section.appendChild(tr);
    });
  };

  const renderLosers = (losers) => {
    const section = document.getElementById('losers');
    section.innerHTML = `<h2>Top 5 Crypto Losers (7d)</h2><table><tr><th>Pair</th><th>7d Change (%)</th><th>Price (USD)</th></tr>`;
    losers.forEach(l => {
      const tr = document.createElement('tr');
      tr.innerHTML = `<td>${l.pair}</td><td>${l.price_change_7d}</td><td>${l.price_usd}</td>`;
      section.appendChild(tr);
    });
  };

  const renderTransactions = (txs) => {
    const section = document.getElementById('transactions');
    section.innerHTML = `<h2>Recent Transactions</h2><table><tr><th>From</th><th>To</th><th>Amount</th><th>Token</th><th>Timestamp</th></tr>`;
    txs.forEach(tx => {
      const tr = document.createElement('tr');
      tr.innerHTML = `<td>${tx.from}</td><td>${tx.to}</td><td>${tx.amount}</td><td>${tx.token}</td><td>${tx.timestamp}</td>`;
      section.appendChild(tr);
    });
  };

  const renderOrderbook = (orderbook) => {
    const section = document.getElementById('orderbook');
    section.innerHTML = `<h2>Order Book (${orderbook.pair})</h2><table><tr><th>Price</th><th>Size</th><th>Count</th></tr>`;
    [...orderbook.bids, ...orderbook.asks].forEach(item => {
      const tr = document.createElement('tr');
      tr.innerHTML = `<td>${item.price}</td><td>${item.size}</td><td>${item.count}</td>`;
      section.appendChild(tr);
    });
  };

  const renderMarket = (marketData) => {
    const section = document.getElementById('market');
    section.innerHTML = `<h2>Market Data (${marketData.pair})</h2><table><tr><th>Price</th><th>Volume</th></tr>`;
    marketData.price_history.forEach(pt => {
      const tr = document.createElement('tr');
      tr.innerHTML = `<td>${pt.price}</td><td>${pt.volume}</td>`;
      section.appendChild(tr);
    });
  };

  const loadAll = async () => {
    await loadSection('winners');
    await loadSection('losers');
    await loadSection('transactions');
    await loadSection('orderbook');
    await loadSection('market');

    const [winners, losers, transactions, orderbook, market] = await Promise.all([
      fetch('/api/crypto/winners').then(r => r.json()),
      fetch('/api/crypto/losers').then(r => r.json()),
      fetch('/api/transactions').then(r => r.json()),
      fetch('/api/orderbook/BTC/USDT').then(r => r.json()),
      fetch('/api/market/BTC/USDT').then(r => r.json())
    ]);

    renderWinners(winners);
    renderLosers(losers);
    renderTransactions(transactions);
    renderOrderbook(orderbook);
    renderMarket(market);
  };

  loadAll().catch(err => {
    const section = document.createElement('section');
    section.innerHTML = `<h2>Error Loading Data</h2><p>${err}</p>`;
    app.appendChild(section);
  });
});