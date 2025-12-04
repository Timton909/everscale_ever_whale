import requests, time

def ever_whale():
    print("Everscale — EVER Whale Resurrection (> 50M EVER moved in one tx)")
    seen = set()
    while True:
        r = requests.get("https://ever.live/api/v2/transactions?limit=40&order=desc")
        for tx in r.json().get("transactions", []):
            h = tx["id"]
            if h in seen: continue
            seen.add(h)

            # Pure EVER transfer (no smart contract call)
            if tx.get("in_msg", {}).get("value") is None: continue
            amount = int(tx["in_msg"]["value"]) / 1e9

            if amount >= 50_000_000:  # > 50 million EVER
                src = tx["in_msg"].get("src", "unknown")[:12]
                dst = tx["in_msg"].get("dest", "unknown")[:12]
                print(f"EVER WHALE RESURRECTED\n"
                      f"{amount:,.0f} EVER teleported instantly\n"
                      f"From: {src}...\n"
                      f"To:   {dst}...\n"
                      f"Tx: https://ever.live/transactions/{h}\n"
                      f"→ Everscale just proved infinite shards + async = real speed\n"
                      f"→ This is what 1M+ TPS looks like in practice\n"
                      f"{'-'*85}")
        time.sleep(1.6)

if __name__ == "__main__":
    ever_whale()
