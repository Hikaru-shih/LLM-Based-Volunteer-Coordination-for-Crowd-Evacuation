# Individual LLM Decisions in Crowd Evacuation

Unity research prototype comparing individual LLM willingness to assist with a game-theoretic reference. Each LLM chooses its own willingness; the simulator controls movement and handler activation. The reference is a theoretical comparator, not a global evacuation optimum or human-behavior ground truth.

## Reports

- [English report](public/report/Report.pdf)
- [Traditional Chinese report](public/report/Report.zh-TW.pdf)
- [Published data](public/data/README.md)

## Findings

The original study collected 840 choices: 345/360 participated in the payoff task, 236/240 with layout information, and 63/240 with conditional time forecasts. The observed cost-related decline was smaller than the reference decline; this does not identify lower underlying cost sensitivity.

The separate 480-choice follow-up recorded 141/160 participation with layout alone, 116/160 with matched unrelated information, and 53/160 with forecasts. Forecast minus control was -39.375 percentage points, varying with instruction option order: -60.00 with participate first and -18.75 with decline first.

Both collections used gpt-6-luna at temperature 0.15. These are choices about fixed scenarios, not human participants or a new Unity evacuation for each response. A single model, one control topic, fixed forecast-row order and small follow-up cells limit generalization.

## Project and analysis

Assets/, Packages/ and ProjectSettings/ contain the Unity project. Open with Unity 6000.0.59f2. Use openai-key.example.txt as the credential template; store an actual key only in the ignored openai-key.local.txt. Live LLM decisions use your configured API account.

Run `python tools/analyze_public_results.py` to check published participation totals without API calls or third-party Python packages.

The public choice data and aggregate tables support checking participation counts and information/order differences. They are a reduced release; full raw API provenance, reason coding and private source-bound audits are not included.

Development notebooks, weekly-record drafts, old study versions, internal utilities, raw API responses, Word documents and credentials remain local. The PDFs are copies of the existing reports; this cleanup does not change research dates or results.
