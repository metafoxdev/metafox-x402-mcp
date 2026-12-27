# MetaFox Autonomous Agent Intelligence (`x402` + `Remote MCP` + `A2A` — 15 Live Tools)

[![Glama MCP Connector](https://glama.ai/mcp/connectors/dev.metafox/x402-crypto-intel/badges/score.svg)](https://glama.ai/mcp/connectors/dev.metafox/x402-crypto-intel)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-dev.metafox%2Fx402--crypto--intel-0A66C2)](https://registry.modelcontextprotocol.io/v0.1/servers?search=dev.metafox/x402-crypto-intel)
[![x402 Protocol](https://img.shields.io/badge/x402-Base_%26_Solana_USDC-0052FF)](https://metafox.dev/.well-known/x402)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

15 live pay-per-call tools (`$0.003 – $0.05 USDC`) across crypto security, Polymarket arbitrage, DeFi yields, gas oracle, FX rates, TLS/DNS security audits, web-to-Markdown extraction, JSON repair, and quantitative finance math. Settles non-custodially via **HTTP `x402` v1/v2**, **Remote MCP (Streamable HTTP)**, and **A2A `v0.3.0`** on Base (`eip155:8453`) & Solana — or 1-click gasless browser checkout at [metafox.dev/x402/docs](https://metafox.dev/x402/docs).

## Live Discovery Endpoints

- **Interactive Storefront & Gasless Web Checkout:** `https://metafox.dev/x402/docs`
- **Remote MCP Endpoint:** `https://metafox.dev/x402/mcp`
- **OpenAPI 3.1 Spec:** `https://metafox.dev/openapi.json`
- **x402 Manifest:** `https://metafox.dev/.well-known/x402`
- **A2A Agent Card:** `https://metafox.dev/.well-known/agent-card.json`
- **Free Live BTC Market Pulse:** `https://metafox.dev/x402/free/market-pulse`

## 15 Pay-Per-Call Endpoints & MCP Tools

| Tool | Endpoint | Price (USDC) | Description |
| --- | --- | --- | --- |
| `solana_token_audit` | `GET /x402/v1/solana-token-audit?mint=...` | `$0.04` | Solana SPL rug/authority/liquidity verdict |
| `evm_token_audit` | `GET /x402/v1/evm-token-audit?chain=base&address=...` | `$0.04` | Base/ETH/BSC/ARB proxy & honeypot audit |
| `polymarket_arbitrage` | `GET /x402/v1/polymarket-arbitrage?limit=8` | `$0.05` | Live Polymarket underround/spread scanner |
| `crypto_macro_regime` | `GET /x402/v1/crypto-macro-regime?symbol=BTCUSDT` | `$0.05` | 24h ChopShield Kaufman ER & realized vol |
| `full_crypto_duediligence` | `GET /x402/v1/full-crypto-duediligence?...` | `$0.05` | Combined audit + liquidity + regime verdict |
| `gas_oracle` | `GET /x402/v1/gas-oracle` | `$0.003` | Live gas (gwei & USD) on 5 EVM chains |
| `dex_pair_snapshot` | `GET /x402/v1/dex-pair-snapshot?address=...` | `$0.005` | Top 5 DEX pools, liquidity & buy/sell flow |
| `defi_yield_top` | `GET /x402/v1/defi-yield-top?chain=base&stable=true` | `$0.01` | Live DeFiLlama stablecoin/yield screener |
| `fx_spot_rates` | `GET /x402/v1/fx-spot-rates?base=USD` | `$0.003` | Live global FX rates (12 currencies) |
| `cross_exchange_spread` | `GET /x402/v1/cross-exchange-spread?asset=BTC` | `$0.005` | Binance/Coinbase/Kraken live spread (bps) |
| `domain_ssl_security_audit` | `GET /x402/v1/domain-ssl-security-audit?domain=...` | `$0.01` | Live TLS cert & HSTS/CSP headers grade |
| `dns_email_auth_audit` | `GET /x402/v1/dns-email-auth-audit?domain=...` | `$0.008` | DoH DNS, MX, SPF & DMARC spoof risk |
| `url_to_markdown` | `GET /x402/v1/url-to-markdown?url=...` | `$0.005` | SSRF-safe webpage to clean LLM Markdown |
| `json_schema_repair` | `GET /x402/v1/json-schema-repair?text=...` | `$0.003` | Deterministic malformed LLM JSON repair |
| `quant_risk_calculator` | `GET /x402/v1/quant-risk-calculator?...` | `$0.01` | Kelly Criterion & Black-Scholes Greeks |

## Connect in 10 Seconds

```bash
claude mcp add --transport http metafox-x402 https://metafox.dev/x402/mcp
```

## License

MIT — see [LICENSE](LICENSE).
