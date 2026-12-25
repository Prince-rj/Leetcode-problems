class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # Only the first min(n, 3) bulbs are needed to distinguish all unique states
        num_bulbs = min(n, 3)
        seen_states = set()

        # Test all 16 combinations (0000 to 1111) of the 4 buttons
        for mask in range(16):
            active_buttons = mask.bit_count()

            # Check if this combination is reachable in `presses` moves:
            # 1. Enough presses to activate the chosen buttons
            # 2. Leftover presses are even (can be burned in pairs)
            if active_buttons <= presses and (presses - active_buttons) % 2 == 0:
                bulbs = [1] * num_bulbs  # All bulbs start ON (1)

                # Extract which buttons are active (pressed an odd number of times)
                b1 = (mask >> 0) & 1  # All bulbs
                b2 = (mask >> 1) & 1  # Even labels (1-indexed: 2, 4...)
                b3 = (mask >> 2) & 1  # Odd labels (1-indexed: 1, 3...)
                b4 = (mask >> 3) & 1  # 3k + 1 labels (1-indexed: 1, 4...)

                for i in range(num_bulbs):
                    label = i + 1  # Convert 0-based index to 1-based bulb label
                    if b1:
                        bulbs[i] ^= 1
                    if b2 and label % 2 == 0:
                        bulbs[i] ^= 1
                    if b3 and label % 2 == 1:
                        bulbs[i] ^= 1
                    if b4 and label % 3 == 1:
                        bulbs[i] ^= 1

                seen_states.add(tuple(bulbs))

        return len(seen_states)
