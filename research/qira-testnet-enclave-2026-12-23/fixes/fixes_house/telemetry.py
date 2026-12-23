#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TELEMETRY.PY — ROADRUNNER TELEMETRY COLLECTOR, CHAMBER-SIDE
#  Tritonal Enclave fixes (Slice C), 2026-12-23.
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational • Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: per-line counters + gauges over the 10 sealed
#  Roadrunner lines, hash-chained sample log, Prometheus text
#  exposition. Export is refused by construction until BOTH the
#  explicit switch and the Tor lane are named — telemetry stays
#  on device (house law: opt-in, on-device, no third party).
#  DOCTRINE: sealed Roadrunner telemetry was DESCRIBED (Slice A
#  row 26 / B #14). This collector is the chamber-side build;
#  vsock host agent, nftables counters and the Prometheus tower
#  process remain NOT-SEATED seats, named in audit().
#  FOUR-ELEMENT: Inputs samples. Processes count/chain/expose.
#  Outputs exposition + sealed log. Tolerances zero on chain.
# ═══════════════════════════════════════════════════════════════════

import hashlib
import hmac
import json

LINES = ("dns", "mail", "web bleats", "git", "qira", "tor",
         "nas pool", "resonantia render", "tower prometheus",
         "vnc private")
SOURCES = ("cpu_thermal", "battery_power", "ufs_btrufs_pool",
           "network_per_line", "dns_queries_local_only",
           "tor_circuit_health", "qira_pool_metrics",
           "resonantia_latency_xruns", "guest_health_l1_l2_l3")


class ExportRefused(Exception):
    """Gate with reasoning/proof/lift, per standing law 2026-12-14."""


class TelemetryCollector:
    def __init__(self, signing_key=None):
        self._counters = {ln: {} for ln in LINES}
        self._gauges = {}
        self._log = []
        self._head = "0" * 64
        self._key = signing_key
        self.export_switch = False      # explicit switch, default off
        self.export_lane = None         # only "tor" may ever seat

    def record(self, line, metric, value, ts, kind="counter"):
        if line not in LINES:
            raise ValueError(f"line seat {LINES}, got {line!r}")
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"value seat numeric, got {value!r}")
        if kind == "counter":
            if value < 0:
                raise ValueError("counter delta seat >= 0")
            seat = self._counters[line]
            seat[metric] = seat.get(metric, 0) + value
        elif kind == "gauge":
            self._gauges[(line, metric)] = value
        else:
            raise ValueError(f"kind seat counter/gauge, got {kind!r}")
        entry = {"line": line, "metric": metric, "value": value,
                 "ts": ts, "kind": kind, "prev": self._head}
        entry["hash"] = hashlib.sha256(
            json.dumps(entry, sort_keys=True).encode()).hexdigest()
        self._head = entry["hash"]
        self._log.append(entry)
        return entry["hash"]

    def verify_chain(self):
        prev = "0" * 64
        for e in self._log:
            body = {k: e[k] for k in e if k != "hash"}
            if e["prev"] != prev or hashlib.sha256(
                    json.dumps(body, sort_keys=True).encode()
                    ).hexdigest() != e["hash"]:
                return False
            prev = e["hash"]
        return prev == self._head

    def seal(self):
        """HMAC over chain head; unsigned collector refuses to sign."""
        if not self._key:
            raise ExportRefused(
                "no signing key seated; an unsigned log must not "
                "print as signed (proof: key seat empty; lift: "
                "supply on-device key from keystore/TEE path)")
        return hmac.new(self._key, self._head.encode(),
                        hashlib.sha256).hexdigest()

    def prometheus_text(self):
        out = []
        for line in LINES:
            for metric, v in sorted(self._counters[line].items()):
                out.append(f'roadrunner_{metric}_total'
                           f'{{line="{line}"}} {v}')
        for (line, metric), v in sorted(self._gauges.items()):
            out.append(f'roadrunner_{metric}{{line="{line}"}} {v}')
        return "\n".join(out) + ("\n" if out else "")

    def export(self):
        if not self.export_switch or self.export_lane != "tor":
            raise ExportRefused(
                "telemetry stays on device; export only by explicit "
                "switch over Tor (proof: sealed rule + house opt-in "
                f"law; switch={self.export_switch} "
                f"lane={self.export_lane!r}; lift: founder flips "
                "switch and names Tor lane)")
        return {"exposition": self.prometheus_text(),
                "samples": len(self._log), "head": self._head}

    def audit(self):
        return {"lines": len(LINES), "sources_named": len(SOURCES),
                "samples": len(self._log), "chain_ok": self.verify_chain(),
                "not_seated": ["vsock host agent", "nftables counters",
                               "Prometheus tower process",
                               "@telemetry snapshot wiring"]}

# Colophon: house fixes 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
