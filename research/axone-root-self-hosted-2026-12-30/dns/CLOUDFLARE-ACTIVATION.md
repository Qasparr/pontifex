# Activation — Cloudflare seat (current registrar DNS)
Measured 2026-12-30: axone.me NS = evangeline/merlin.ns.cloudflare.com;
apex A 216.198.79.1 (Vercel, DEPLOYMENT_NOT_FOUND); no MX; root, tv,
root.tv, bleats = NXDOMAIN. Cloudflare connector: not_connected.
Connect: https://agent.meta.ai/connectors/connect/cloudflare
Then either (A) paste dns/axone.me.zone records into Cloudflare DNS
(fastest: root@ mail + root.tv web live same hour), or (B) delegate NS
to ns1/ns2.axone.me glue for the full self-made authoritative root.
Gate reasoning/proof/lift: desk cannot edit DNS without the account
connection; lift = founder taps connect, or pastes records himself.
No record is claimed live until DoH readback proves it.
