# Product: Volte-Face Crypto Trading Platform

## Overview
Volte-Face is a technical prototype of a crypto trading interface with market-data aggregation. Built with **Engineering OS** (nstack) for structured, auditable development.

## Core Objectives

### Primary Goal
Create a credible trading platform that captures and analyzes attacker interactions while maintaining a realistic trading experience.

### Target Users
- Web3 scammers (phishing wallet, malicious signatures)
- Automated bots (scraping, API injection, brute force)
- AI-assisted attackers (reconnaissance, known exploit exploitation)

## Product Scope

### Features
- **Wallet Connect** (simulated, no on-chain)
- **Order Book** (dynamic, coherent by pair)
- **Transaction History** (realistic timestamps, amounts, addresses)
- **Whale Portfolios** (plausible balances, realistic activity)
- **Staking VIP** (realistic APY, simulated rewards)
- **Market Data** (prices, volumes, spreads, continuous updates)
- **Alerts** (simulated real-time market notifications)
- **Design** (dark/light theme, country flags, Web3 high-end interface)

### Technical Architecture
- **Backend**: Flask server with API routes (`/api/market/<pair>`, `/api/orderbook/<pair>`)
- **Data**: Simulated on-chain transactions with realistic timestamps and amounts
- **Database**: Encrypted SQLite for forensically captured logs
- **Security**: No real blockchain interactions; all operations simulated server-side

### Non-Features
- No real blockchain transactions
- No actual wallet connections (simulated)
- No real market data feeds
- No real trading execution
- No real user authentication

## Technical Specifications

### Infrastructure
- **Language**: Python (Flask server)
- **Database**: Encrypted SQLite (forensically captured logs)
- **Security**: Simulated wallet connections, fake API keys, simulated transactions
- **Deployment**: Containerized (not specified in prototype)

### Development Framework
- **Framework**: Engineering OS (nstack) for disciplined, AI-native development
- **Workflow**: Structured DAG with phases: Refine → Plan → Execute → Review
- **Documentation**: ADRs for architectural decisions, PDRs for product decisions
- **Tooling**: nstack CLI, GitHub Actions, CI/CD pipeline

## Product Lifecycle

### Current State
- **Phase**: Active (Product Spec)
- **Gate**: `review-phase2` validated (product spec, threat model, architecture defined)
- **Gate**: `review-phase2` pending approval on GitHub settings

### Next Steps
1. Apply GitHub settings (G4-G20) to enable `nstack update`
2. Run `nstack doctor`, `nstack fitness`, `nstack check`
3. Merge into main branch with proper review
4. Continue development toward Phase 3 (data generation and UI façade)

## Technical Documentation

### Key Files
- `docs/product-spec.md` - Detailed product specification
- `docs/threat-model.md` - Attack vectors and countermeasures
- `docs/data-generation.md` - Realistic data generation methodology
- `features/market-generator/MANIFEST.yaml` - Module specifications
- `docs/adr/README.md` - Architecture Decision Records
- `docs/pdr/README.md` - Product Decision Records

### Key Concepts
- **Façade/Reule**: Strict separation between UI (credible) and backend (forensic capture)
- **Data Generation**: Realistic market data with 7-day change calculations
- **Security**: No real transactions, no real wallet connections, forensic log capture

## Development Cycle

### Current State
- **Branch**: `nstack/update-v0.53.0` (main branch with framework updates)
- **Status**: `.eos` residue removed, framework aligned with v0.53.0
- **Pending**: GitHub settings configuration (G4-G20), GitHub PR approval

## Next Actions
1. Apply GitHub settings via `nstack settings --apply` (requires gh login)
2. Run `nstack doctor`, `nstack fitness`, `nstack check` to validate
3. Create PR for review and merge into main
4. Continue development with `nstack update` and `nstack skills` as needed

## Product Decision Records (PDRs)
- **PDR-0001**: Initial product specification (product-spec.md)
- **PDR-0002**: Threat modeling approach (threat-model.md)
- **PDR-0003**: Data generation methodology (data-generation.md)
- **PDR-0004**: UI/UX design standards (product-spec.md, trading-ui charter)
- **PDR-0005**: Forensic capture requirements (threat-model.md, data-generation.md)

## Product Decision Records (ADRs)
- **ADR-001**: Architecture "Façade réaliste / Backend leurre" (v0.53.0)
- **ADR-002**: Data generation principles (data-generation.md)
- **ADR-003**: UI/UX design standards (product-spec.md, trading-ui charter)
- **ADR-004**: Module structure and contracts (nstack modules.yaml)
- **ADR-004**: Security and forensic capture requirements

## Product Lifecycle Management
- **Ready**: Product spec, threat model, data generation, UI design
- **Ready for Review**: Gate `review-phase2` validated (3 artifacts required)
- **Ready for Merge**: GitHub settings configured, PR workflow established
- **Ready for Merge**: GitHub settings configured (G4-G20), PR workflow established

The product is ready for review and merge once GitHub settings are configured.