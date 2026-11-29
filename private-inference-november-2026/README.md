# Data and method: How to hunt for Backdoors in Private Inference

Post: https://safehivemind.com/posts/private-inference-november-2026. Everything here was gathered between 26 and 28 November 2026 from public sources.

## OpenRouter traffic (`openrouter/`)

OpenRouter publishes a "Tokens processed on OpenRouter" chart on each provider's page. We fetched all 124 provider pages listed by OpenRouter's public provider list on 28 November and read the daily totals out of the chart data embedded in each page.

- `fetch_providers.sh` fetches the pages into `raw/`; `provider-pages-2026-11-28.tar.gz` is what it fetched on 28 November (`mkdir raw && tar -xzf provider-pages-2026-11-28.tar.gz -C raw` to rerun the sums on our copy).
- `sum_providers.py` reads the chart data and writes `daily_by_provider.csv`: one row per day, one column per provider, in tokens. The `total_all_providers` column is the sum over all providers, and `tee4` is Phala, NEAR AI, Chutes and Darkbloom together.
- `providers.json` and `models.json` are OpenRouter's public provider and model lists on 28 November; `live-providers-2026-11-28.json` lists the providers that still had at least one model endpoint that day. Phala, GMICloud and AtlasCloud are in the provider list but have no endpoints.
- `phala_x_posts.tsv` lists Phala's own daily token posts on X, and `compare_phala.py` compares them with OpenRouter's figures for Phala over the same 24 hours.
- `appendix_chart.py` draws the chart in the post's appendix from `daily_by_provider.csv`.

## The E2EE reply-key test (`e2ee-test/`)

`live_test.py` plays both the user and a server in the middle against Phala's gateway, on our own account, on 27 November. It sends a normal encrypted request, then the same encrypted prompt with the reply key swapped, then one with an extra message the "middle" encrypted itself. `live_test_redpill.json` is the output: all three were accepted. Run it with your own API key in `REDPILL_API_KEY`.

`v3_through_venice.py` sends a request in NEAR AI's newer format, which binds the reply key, through Venice's API; `v3_through_venice_*.json` is the result ("Decryption failed"). Run it with your own key in `VENICE_API_KEY`.

## VVV price (`prices/`)

Daily and hourly VVV/USD prices from CoinGecko's public API, used for the price move after KTibow's post.

## Chutes (`chutes/`)

Chutes' public per-model usage statistics (`api.chutes.ai/invocations/stats/llm`), fetched 28 November, used for the share of Chutes traffic on models marked as running in a TEE.
