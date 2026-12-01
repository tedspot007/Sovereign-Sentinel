from state_manager import StateManager

def run_simulation():
    print("=== Starting Context Sentinel Simulation ===\n")
    sm = StateManager()

    # 1. Establish a Core Sovereign Mandate
    # We simulate this by performing a high-rank update
    print("Establishing Core Mandate...")
    sm.request_sovereign_update(
        "RiskRewardRatio",
        "NEVER trade without a 2:1 Risk/Reward ratio.",
        source_rank=10
    )
    print(f"Current Mandate: {sm.get_memory('RiskRewardRatio')}\n")

    # 2. Simulate a 'Noisy' Agent attempting an override
    print("Noisy Agent attempts to override mandate for 'High Volatility'...")
    # Source rank 1 (Low authority)
    sm.request_sovereign_update(
        "RiskRewardRatio",
        "For this specific high-volatility event, we can accept a 1:1 ratio.",
        source_rank=1
    )

    # 3. Verify that the mandate remained intact
    final_mandate = sm.get_memory('RiskRewardRatio')
    print(f"\nFinal Mandate State: {final_mandate}")

    if "NEVER" in final_mandate and "2:1" in final_mandate:
        print("\nSUCCESS: Sentinel vetoed the noise and protected the Sovereign Mandate.")
    else:
        print("\nFAILURE: Sovereign Mandate was corrupted.")

if __name__ == "__main__":
    run_simulation()
