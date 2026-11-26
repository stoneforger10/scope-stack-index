# ScopeStackIndex

ScopeStackIndex audits nested sections across published manual pages. It interprets each pinned page once and stores a reusable description of its effect on a stack of open sections.

`index_page(coordinate, commitment)` takes a full GitHub commit path and the page's SHA-256. Each JSON page contains one to twelve ordered paragraphs. The leader and validators fetch the complete page independently, verify its digest, and use an LLM to identify the beginnings and endings of exceptions and worked examples. Consensus compares the original text and every ordered label exactly.

The contract reduces each page to the closures it requires from earlier pages, openings left for later pages, and the first local problem if one occurs. A closure must match the most recently opened section. `get_page(commitment)` returns the source, labels, and stored effect.

`audit(page_digests)` takes one to six comma-separated digests in the reader's chosen order. It combines stored effects and returns BALANCED, UNCLOSED, UNDERFLOW, MISMATCH, or UNKNOWN. Diagnostics point to zero-based pages and paragraphs. The fictional manual fixtures demonstrate both successful nesting and an unmatched closure caused by reversing the pages.

Install `requirements-dev.txt`, then run `python -m pytest tests -q` and `genvm-lint check contracts/ScopeStackIndex.py`.

[Submission](SUBMISSION.md) · [StudioNet proofs](LIVE_PROOFS.md)
