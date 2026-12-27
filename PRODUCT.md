# Product: Volte-Face Crypto Trading Platform

## Overview
Volte-Face is a technical prototype of a crypto trading interface with market-data aggregation. Built with **NapkinStack** for structured, auditable development.

## Core Objectives

### Primary Goal
Create a credible trading platform that captures and analyzes visitor interactions while maintaining a realistic trading experience. All flows are simulation-only: no on-chain execution, no real funds, no real wallet connections.

### Target Users
- Web3 scammers (phishing wallet, malicious signatures)
- Automated bots (scraping, API injection, brute force)
- AI-assisted visitors (reconnaissance, known exploit exploitation)

## Product Scope

### Features
- **Wallet connect** (simulated UI placeholder only, no on-chain)
- **Order book** (dynamic, coherent by pair)
- **Transaction history** (realistic timestamps, amounts, addresses)
- **Whale portfolios** (plausible balances, realistic activity)
- **Staking VIP** (realistic APY, simulated rewards)
- **Market data** (prices, volumes, spreads, continuous updates)
- **Alerts** (simulated real-time market notifications)
- **Design** (dark/light theme, country flags, Web3 high-end interface)

### Technical Architecture
- **Backend**: Flask server with API routes (`/api/market/<pair>`, `/api/orderbook/<pair>`)
- **Data**: Simulated on-chain transactions with realistic timestamps and amounts
- **Database**: Encrypted SQLite for telemetry captured locally
- **Security**: No real blockchain interactions; all operations simulated server-side

### Non-Features
- No real blockchain transactions
- No actual wallet connections (simulated)
- No real market data feeds
- No real trading execution
- No real user authentication

## Product Lifecycle

### Current State
- **Cycle 01** — market-data: accepted, D1 delivered and merged
- **Framework**: NapkinStack 0.53.0, doctor compliant, fitness compliant, hygiene compliant

### Next Deliverables
- Order simulator module: simulates trades, whale activity, price impact visible on terminal
- Wallet session module: simulated wallet connect UI placeholder, capture flow labeled as simulation
- Telemetry collector: append-only, anonymised local capture of visitor interactions

All market data labeled as simulated; no real on-chain execution anywhere.