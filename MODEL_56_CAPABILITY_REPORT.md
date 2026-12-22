# Claude Opus 5.6: capability report

Checked on 22 December 2026 against official Anthropic pages and this machine. Each point is labelled:

- **Verified**: stated in Anthropic documentation, or observed here.
- **Vendor claim**: a benchmark or customer result Anthropic published. Not reproduced here.
- **Not claimed**: the official pages do not say it, so nothing in this upgrade relies on it.

## Basics

| Fact | Value | Status |
|---|---|---|
| Model ID | `claude-opus-5-6` | Verified, and this session ran on it |
| Released | 21 December 2026 | Verified |
| Context window / max output | 1M tokens / 128K tokens | Verified |
| API price per million tokens | $4 input, $20 output, $0.20 cache read | Verified |
| Knowledge cutoff | October 2026 | Verified |
| Thinking | Adaptive, always on, cannot be switched off | Verified |
| Effort levels | low, medium (default), high, xhigh, max | Verified |
| Claude Code minimum version | 2.1.354. Installed here: 2.1.355 | Verified |
| Claude Code alias | `opus` resolves to it on the Anthropic API | Verified |
| Earliest retirement | 21 December 2027 | Verified |

## Capabilities

| Area | What the sources say | Status | Used in this upgrade |
|---|---|---|---|
| Agentic coding | FrontierCode 2.0 at xhigh: 57.6 against 47.3 for Opus 5.5. Terminal-Bench 4.1: 73.0 against 69.2 | Vendor claim | No |
| Business automation | AutomationBench: 63.0 against 27.0 | Vendor claim | Indirectly, in the end-to-end weekly post flow |
| Careful reading and self-checking | Described as more conscientious. One partner reported about a third of the unsupported claims | Vendor claim | Yes, but not relied on alone. A separate verifier checks facts |
| Vision, charts, dense documents | Described as improved | Vendor claim | Yes. The verifier reads the image as well as the text |
| Tool use | Calls server and client tools together more often | Verified (docs) | Yes. Independent searches run in parallel |
| Long-running work | Described as improved | Vendor claim | No |
| Memory | No claim in the announcement | Not claimed | No |
| Subagents and multi-agent work | No model claim. Claude Code itself supports subagents | Not claimed | One subagent, for a reason unrelated to the model: a fresh reader catches what the writer misses |
| Instruction following | No explicit benchmark claim. The prompting guide says blanket style rules are followed literally | Verified (docs) | Yes. This is the main reason `writing-style` changed |

## Behaviour that affects this setup

From Anthropic's prompting guide for the model:

1. **It follows blanket style rules literally.** The old `writing-style` skill banned "it", "that", "can", "may" and "just". In 7,893 words of existing posts, "it" appears once.
2. **It reads more than needed in research.** The research skill and the verifier now have stopping points.
3. **It can check in too often.** The skills say what to do end to end, and when to stop.
4. **Quick sums at low or medium effort can be wrong.** Schedule and consistency checks moved into a script.
5. **It writes more concisely and can slightly exceed word limits.** No change needed.

Anthropic's guide also says its API prompting patterns do not need to be added to Claude Code. None were.

## Limits and breaking changes

These affect direct API code only. This repository has none.

- 30-day data retention is required, except for organisations Anthropic has approved.
- Editing earlier turns returns an error. So do forced tool choice and `computer_20251124`.
- Structured output can stop with `schema_enforcement_failed`.
- Fast mode is limited, and there is no 300K batch output.
- Safety classifiers can refuse some biology, cyber, cryptanalysis and frontier AI requests.

## Configuration decision

No model or effort setting was added. Claude Code already selects this model by default, and a pinned ID would go stale at the next release. The one agent uses `model: inherit`.

## Sources

- https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
- https://platform.claude.com/docs/en/models/overview
- https://platform.claude.com/docs/en/models/opus-5-6/overview
- https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/skills
