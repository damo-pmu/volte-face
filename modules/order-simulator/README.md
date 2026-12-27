# order-simulator

What this module is for, who owns it and how critical it is: its
[MANIFEST.yaml](./MANIFEST.yaml), the one place they are written.

Provides: order-simulator (simulates trades, whale activity and price impact for major
crypto pairs locally, all data labeled as simulated).
Consumes: market-data (contract `market-data-api` v1).
Used by: retail & research users of the trading terminal.

## Getting started

The standard verbs are declared in the `commands` section of the [manifest](./MANIFEST.yaml),
for this module's stack. Which they are, and what each one must do:
`.nstack/handbook/09-platform.md` §2.

## Contracts

- Provided: see `provides` in the MANIFEST
- Consumed: see `consumes` in the MANIFEST

## Decisions

In the project's `docs/adr/` and `docs/pdr/`, marked `Scope: module order-simulator`.