---
name: abi-debugging
description: Investigate failing tests, backend bugs, n8n execution errors, and incorrect outputs by reproducing failures and testing focused hypotheses before changing implementation.
---
# Evidence-led debugging

1. Capture expected versus actual behavior, the failing input, execution mode, versions, and relevant recent changes. Read the full useful error and inspect the actual code/node settings.
2. Reproduce in an appropriate isolated context. Do not replay production writes just to obtain a trace. If intermittent, gather timestamps/correlation and boundary evidence rather than asserting an unsupported cause.
3. Follow the data across the failing boundary. Compare a working case with the failing one. Identify one plausible cause and the smallest observation or experiment that distinguishes it from alternatives.
4. Change one causal factor at a time. Preserve unrelated work. When repeated fixes fail, revisit assumptions and the boundary model instead of accumulating patches.
5. Add a regression case when it protects meaningful behavior. Verify the original failure and relevant neighboring behavior after the fix. Report residual uncertainty.

For n8n, inspect the persisted graph and execution inputs/outputs: empty output, wrong branch, missing credentials, schema mismatch, and broken item lineage require different fixes. Do not replace .item with .first() blindly. Test two distinguishable records. Prefer a native node correction; debugging is not permission to collapse the workflow into Code.

When diagnostics expose external data or secrets, collect only necessary sanitized context. If no execution access exists, label the conclusion as a hypothesis and give the exact verification step.

Output: cause or best-supported hypothesis; focused change; checks actually run and results; remaining limitation. Keep effort proportional to the issue.

Source context: [references/sources.md](references/sources.md).
