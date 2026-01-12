# PROMPTS.md
Prompt used with ChatGPT for design + code scaffolding:

"Help me implement a memory-efficient Python CLI that aggregates a ~1GB CSV with columns
campaign_id,date,impressions,clicks,spend,conversions. It should produce two CSV files:
top10_ctr.csv (top 10 by CTR) and top10_cpa.csv (top 10 lowest CPA, exclude zero conversions).
Show code with a library module for aggregation and a CLI entrypoint. Include unit tests,
Dockerfile, and README. Make CTR formatted to 4 decimals and CPA to 2 decimals."
