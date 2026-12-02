# Workflow decisions from the source trials

We used a matching pair of browser-rendered notification settings pages at the same viewport and scale. The comparison script from `compare-screenshots` reported a 12.46% pixel mismatch and produced a raw pair, heatmaps, and metrics. The `ui-preview-gate` scripts captured the two versions and measured the save button separately in each. Its compositor produced a labeled pair and rejected a three-panel example.

| Conflict | Decision |
| --- | --- |
| **Pairing.** Both tools center a matched pair. A release can add a step to one side of the flow. | Keep two named groups with any number of authentic frames. Match comparable states during capture. |
| **Markup.** The approval workflow marks changed regions. The metrics workflow renders diagnostic views. | Keep the shared PNG clear of boxes and heatmaps. Put labels outside the captures so nearby interface details stay visible. |
| **Reference status.** The approval workflow uses a preview to authorize future changes. The metrics workflow distinguishes approved references from historical captures. | Label AS-IS and TO-BE by provenance. State when a capture is a mockup or preview. Make no approval or regression judgment from the comparison image. |
