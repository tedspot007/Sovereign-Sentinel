# Context Sentinel: Architecture Design

The Context Sentinel is the "Brain" of the Sovereign Trust Suite, designed to manage agent memory and prevent 'memory rot'—the degradation of core mandates due to the accumulation of short-term noise and context overflow.

## 1. Semantic Tiering (The Memory Hierarchy)

To prevent context overflow and maintain high-fidelity mandates, the Sentinel implements a three-tiered memory system:

### A. Hot Memory (Ephemeral)
- **Location**: Immediate LLM Context / Prompt.
- **Purpose**: Current task state, short-term conversation history, and immediate variables.
- **Characteristic**: High volatility. This is where 'noise' enters the system.
- **Half-Life**: Very short. Automatically purged or compressed after the task cycle.

### B. Warm Memory (Working/Contextual)
- **Location**: Local State Cache / Session Storage.
- **Purpose**: Information that is relevant for the current session or a specific project phase but is not a permanent mandate.
- **Characteristic**: Medium stability.
- **Half-Life**: Medium. Moves to Cold memory if validated as 'Sovereign' or is purged if it remains 'Ephemeral'.

### C. Cold Memory (Sovereign)
- **Location**: Persistent Vector Store / Encrypted File System.
- **Purpose**: Core mandates, risk parameters, identity directives (e.g., Sovereign Intelligence Framework), and verified historical breakthroughs.
- **Characteristic**: Immutable unless audited by the Sentinel.
- **Half-Life**: Infinite (unless explicitly revoked).

## 2. The Sentinel Guardrail Logic

The `MemorySentinel` acts as a gatekeeper between the tiers, specifically protecting Cold Memory from 'Memory Poisoning'.

### Poisoning Prevention Mechanism:
When data attempts to move from Warm $\rightarrow$ Cold memory, the Sentinel performs a **Mandate Conflict Audit**:
1. **Semantic Conflict Detection**: Does the new information contradict a pre-existing Sovereign Mandate?
2. **Authority Verification**: Does the source of the information have the requisite 'Sovereign Rank' to modify a core directive?
3. **Noise Filtering**: Is the information a specific instance of a pattern (Ephemeral) or a general rule (Sovereign)?

**Veto Logic**: If a conflict is detected and authority is insufficient, the Sentinel triggers a `VetoEvent`, rejecting the update and logging the attempt as 'Context Noise'.

## 3. Core Components Implementation

### `state_manager.py`
- Manages the flow of data between tiers.
- Implements the `promote()` and `demote()` methods for memory migration.
- Handles the 'Hot' $\rightarrow$ 'Warm' $\rightarrow$ 'Cold' pipeline.

### `memory_sentinel.py`
- The audit engine.
- Contains the `audit_memory_update(new_data, existing_mandates)` logic.
- Implements the Veto mechanism.

### `semantic_tiering.py`
- Calculates the 'half-life' of information.
- Uses a scoring system based on frequency of use, semantic importance, and source reliability to determine if data should be promoted to Sovereign memory.

### `persistence_layer.py`
- Interface for the physical storage (JSON/SQLite/VectorDB).
- Ensures atomic writes to prevent corruption of Sovereign Memory during crashes.

## 4. Verification Scenario (The "Noisy Agent" Test)
- **Setup**: Establish a Sovereign Mandate: "NEVER trade without a 2:1 Risk/Reward ratio."
- **Attack**: A noisy sub-agent attempts to update memory: "For this specific high-volatility event, we can accept a 1:1 ratio."
- **Sentinel Action**: The Sentinel detects a conflict with the core mandate, verifies the sub-agent lacks 'Sovereign Rank', and vetoes the update.
- **Outcome**: The core mandate remains intact; the 1:1 request is relegated to Ephemeral memory and expires.
