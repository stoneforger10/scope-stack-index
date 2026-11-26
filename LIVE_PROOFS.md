# StudioNet proofs

[Deployed contract](https://explorer-studio.genlayer.com/address/0xE30e28F62780d021B4baaDA729cE9838d166DE6A) ·
[Pinned source](https://github.com/stoneforger10/scope-stack-index/blob/91b61b44399c49f5c12a3cebbafbb3c8fd869007/contracts/ScopeStackIndex.py) ·
[Machine-readable receipts and readbacks](PROOFS.json)

All three transactions finalized with `SUCCESS`, `MAJORITY_AGREE`, and recorded validator execution. Deployed source matched the pinned GitHub source after line-ending normalization. Both page readbacks matched the full source text, classification, and expected stack effects.

| Transaction | Agree votes | Verified effect |
| --- | --- | --- |
| [Deploy](https://explorer-studio.genlayer.com/tx/0xbf3e52534d7fb0872ce69c1f7f8ef8c55021b38d5e89197445ec7e4cdc407166) | 5 | Contract source matched |
| [Index opening page](https://explorer-studio.genlayer.com/tx/0xea06ee07f65bc8e8d97914cfa6c7d43d2074c561e026df8675232273b02d6114) | 3 | Leaves an exception and a nested example open |
| [Index closing page](https://explorer-studio.genlayer.com/tx/0x22a4021d38d25a7f71acd8af5894acaba66ce46f381e90ac4f626c8364d20457) | 3 | Requires an open example, then an open exception |

The ordered view returned BALANCED. The reverse order returned UNDERFLOW at the first paragraph. The opening page alone left two unclosed sections. These are results for the fictional fixture assembly.

`npm ci` followed by `node scripts/live.mjs --verify-only` rechecks the receipts, source, page effects, and all three audit results.
