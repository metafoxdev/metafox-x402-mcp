# MetaFox Crypto Security & Polymarket Arbitrage (`x402` + `MCP` + `A2A`)

[![MCP Registry](https://img.shields.io/badge/MCP_Registry-dev.metafox%2Fx402--crypto--intel-0A66C2)](https://registry.modelcontextprotocol.io/v0.1/servers?search=dev.metafox/x402-crypto-intel)
[![x402 Protocol](https://img.shields.io/badge/x402-Base_USDC-0052FF)](https://metafox.dev/.well-known/x402)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Triple-protocol (**HTTP `x402` v1/v2**, **Model Context Protocol Streamable HTTP**, and **A2A `v0.3.0`**) pre-trade security and prediction-market arbitrage suite for autonomous AI agents. Zero API keys, zero accounts, instant non-custodial USDC micropayments on **Base mainnet (`eip155:8453`)**.

<a href="https://glama.ai/mcp/servers/metafoxdev/metafox-x402-mcp">
  <img width="380" height="200" src="https://glama.ai/mcp/servers/metafoxdev/metafox-x402-mcp/badge" alt="MetaFox Crypto Security & Polymarket Arbitrage MCP server" />
</a>

## Live Discovery & Protocol Endpoints

| Surface | URL | Auth / Pricing |
| --- | --- | --- |
| **Remote MCP (Streamable HTTP)** | `https://metafox.dev/x402/mcp` | Free `initialize` & `tools/list`; per-call `x402` on `tools/call` |
| **OpenAPI 3.1 Spec** | `https://metafox.dev/openapi.json` | Public discovery (`x-payment-info` metadata) |
| **x402 Manifest** | `https://metafox.dev/.well-known/x402` | `x402` v1 + v2 (`eip155:8453` Base USDC) |
| **A2A v0.3.0 Agent Card** | `https://metafox.dev/.well-known/agent-card.json` | Public discovery (`POST https://metafox.dev/x402/a2a`) |
| **Free Live Market Sample** | `https://metafox.dev/x402/free/market-pulse` | `$0.00` (zero auth) |

## Tools & Pay-Per-Call Endpoints (Base Mainnet USDC)

1. **`solana_token_risk_audit`** (`GET /x402/v1/solana/token-audit?mint=<SPL_MINT>` — **`$0.03 USDC`**)
   - Mint/freeze authority inspection, RugCheck risk breakdown, top-holder concentration, and live DEX liquidity/volume ratio.
2. **`evm_contract_honeypot_audit`** (`GET /x402/v1/evm/token-audit?chain_id=<CHAIN>&address=<0x...>` — **`$0.03 USDC`**)
   - GoPlus live honeypot simulation, buy/sell tax extraction, hidden owner/mintable flags, and DEX pool depth across Ethereum (`1`), Base (`8453`), BSC (`56`), and Arbitrum (`42161`).
3. **`polymarket_arbitrage_scanner`** (`GET /x402/v1/polymarket/arbitrage?limit=25` — **`$0.05 USDC`**)
   - Live Gamma CLOB orderbook scanner detecting multi-outcome sum-of-YES underrounds/overrounds, high-yield near-certainty bonds, and wide-spread liquidity dislocations.
4. **`perp_funding_basis_radar`** (`GET /x402/v1/crypto/funding-arbitrage` — **`$0.02 USDC`**)
   - Cross-asset perpetual futures annualized funding-rate & mark-to-index basis carry opportunities.
5. **`wallet_multi_chain_profiler`** (`GET /x402/v1/wallet/multi-chain-profile?address=<0x...>` — **`$0.04 USDC`**)
   - Simultaneous live RPC native balance, nonce activity, contract-bytecode detection, and wallet risk tier across Ethereum, Base, Arbitrum, and BSC.

## Connect in 10 Seconds

### Claude Code (Remote Streamable HTTP)

```bash
claude mcp add --transport http metafox-x402 https://metafox.dev/x402/mcp
```

### Cursor / VS Code / Claude Desktop (`mcp.json`)

```json
{
  "mcpServers": {
    "metafox-x402": {
      "url": "https://metafox.dev/x402/mcp"
    }
  }
}
```

### Optional Local `stdio` Bridge (Zero Dependencies, Python 3.10+)

```json
{
  "mcpServers": {
    "metafox-x402-stdio": {
      "command": "python3",
      "args": ["/path/to/mcp_stdio_bridge.py"]
    }
  }
}
```

### Direct HTTP `x402` Call

```bash
# 1. Free sample (returns 200 OK immediately)
curl -s https://metafox.dev/x402/free/market-pulse | jq .

# 2. Paid endpoint discovery (returns HTTP 402 + PAYMENT-REQUIRED header & x402 body)
curl -i "https://metafox.dev/x402/v1/polymarket/arbitrage?limit=15"
```

## License

MIT — see [LICENSE](LICENSE).
