# MetaFox Crypto Security & Polymarket Arbitrage (`x402` + `MCP` + `A2A`)

[![Glama MCP Connector](https://glama.ai/mcp/connectors/dev.metafox/x402-crypto-intel/badges/score.svg)](https://glama.ai/mcp/connectors/dev.metafox/x402-crypto-intel)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-dev.metafox%2Fx402--crypto--intel-0A66C2)](https://registry.modelcontextprotocol.io/v0.1/servers?search=dev.metafox/x402-crypto-intel)
[![x402 Protocol](https://img.shields.io/badge/x402-Base_USDC-0052FF)](https://metafox.dev/.well-known/x402)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Triple-protocol (**HTTP `x402` v1/v2**, **Model Context Protocol Streamable HTTP**, and **A2A `v0.3.0`**) pre-trade security, prediction-market arbitrage, and ChopShield market-regime suite for autonomous AI agents. Zero API keys, zero accounts, instant non-custodial USDC micropayments on **Base mainnet (`eip155:8453`)** and **Solana**.

## Live Discovery & Protocol Endpoints

| Surface | URL | Auth / Pricing |
| --- | --- | --- |
| **Documentation & Storefront** | `https://metafox.dev/x402/docs` | Public HTML docs + Glama connector badge |
| **Remote MCP (Streamable HTTP)** | `https://metafox.dev/x402/mcp` | Free `initialize` & `tools/list`; per-call `x402` on `tools/call` |
| **OpenAPI 3.1 Spec** | `https://metafox.dev/openapi.json` | Public discovery (`x-payment-info` metadata) |
| **x402 Manifest** | `https://metafox.dev/.well-known/x402` | `x402` v1 + v2 (`eip155:8453` Base & Solana USDC) |
| **A2A v0.3.0 Agent Card** | `https://metafox.dev/.well-known/agent-card.json` | Public discovery (`POST https://metafox.dev/x402/a2a`) |
| **Free Live Market Pulse** | `https://metafox.dev/x402/free/market-pulse` | `$0.00` (live BTC ChopShield regime preview) |

## Tools & Pay-Per-Call Endpoints

1. **`solana_token_audit`** (`GET /x402/v1/solana-token-audit?mint=<SPL_MINT>` — **`$0.04 USDC`**)
   - Mint/freeze authority revocation, top-10 holder concentration %, live DEX liquidity & 24h volume, and 0-100 rug risk score.
2. **`evm_token_audit`** (`GET /x402/v1/evm-token-audit?chain=base&address=<0x...>` — **`$0.04 USDC`**)
   - EIP-1967 proxy implementation detection, mint/pause/blacklist selector scan, live DEX liquidity & risk verdict across Base, Ethereum, BSC, and Arbitrum.
3. **`polymarket_arbitrage`** (`GET /x402/v1/polymarket-arbitrage?limit=8` — **`$0.05 USDC`**)
   - Live Polymarket active high-volume market scanner computing outcome probability sums, underround/overround arbitrage edge in bps, bid-ask spread bps, and 24h volume.
4. **`crypto_macro_regime`** (`GET /x402/v1/crypto-macro-regime?symbol=BTCUSDT` — **`$0.05 USDC`**)
   - Quantitative 24h Kaufman Efficiency Ratio (ChopShield anti-whipsaw filter), annualized realized volatility, and trend-vs-chop execution regime.
5. **`full_crypto_duediligence`** (`GET /x402/v1/full-crypto-duediligence?chain=solana&mint=...&symbol=SOLUSDT` — **`$0.05 USDC`**)
   - End-to-end autonomous due-diligence combining on-chain Solana/EVM safety audit, DEX liquidity, and 24h ChopShield volatility regime into an executive trade verdict.

## Connect in 10 Seconds

```bash
claude mcp add --transport http metafox-x402 https://metafox.dev/x402/mcp
```

```json
{
  "mcpServers": {
    "metafox-x402": {
      "url": "https://metafox.dev/x402/mcp"
    }
  }
}
```

## License

MIT — see [LICENSE](LICENSE).
