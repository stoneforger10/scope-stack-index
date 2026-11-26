# ScopeStackIndex — Cross-Page Nesting Audits

**Contribution type** Builder → Intelligent Contracts

ScopeStackIndex checks whether sections begin and end in the right order across published manual pages. Readers can reuse a stored page in multiple proposed assemblies. Each audit combines the closures that pages require from earlier pages and the openings they leave for later pages. It reports the first unmatched or mismatched closure with its location.

The leader and validators independently fetch the complete commit-pinned page, verify its SHA-256, and use an LLM to identify where exceptions and worked examples begin and end. Consensus compares the full evidence and every ordered label exactly. These labels determine the stack effect of each page and the result of later audits.

In the fictional manual, page one opens an exception and a nested example. Page two closes them in reverse nesting order. In that order the audit returns BALANCED. Reversing the pages produces an unmatched example closure at the first paragraph. Auditing page one alone reports both unanswered openings.

GenVM lint and four tests passed. An independent full scan matched the composed result across 3,888 page splits.

StudioNet finalized the deployment and both page registrations with majority agreement and recorded validator execution. Live reads verified the ordered, reversed, and opening-only audits. The deployed source matched the pinned repository source.

[GitHub repository](https://github.com/stoneforger10/scope-stack-index) ·
[StudioNet deployment](https://explorer-studio.genlayer.com/address/0xE30e28F62780d021B4baaDA729cE9838d166DE6A) ·
[Proofs and receipts](https://github.com/stoneforger10/scope-stack-index/blob/main/LIVE_PROOFS.md)
