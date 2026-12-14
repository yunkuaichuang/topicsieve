# topicsieve

**Score a pile of topic ideas down to the few worth writing.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](cli.py)
[![Zero dependencies](https://img.shields.io/badge/dependencies-zero-green.svg)](cli.py)

topicsieve scores candidate topics on reader stake, freshness, evidence availability, and angle distinctness, then explains every cut — so the shortlist is defensible, not vibes.

## Demo

Input:

```text
20 topic ideas, one per line (sample in examples/).
```

Output (abridged):

```text
Keep (5): ... with scores
Cut (15): each with one-line reason
```

## Quick start

No dependencies. Python 3.9+ and your own API key (any OpenAI-compatible endpoint).

```bash
git clone https://github.com/yunkuaichuang/topicsieve.git
```

```bash
cd topicsieve
```

Offline demo, no key, no network:

```bash
python3 cli.py --input examples/sample.txt --offline
```

Real run with your own key:

```bash
export TOPICSIEVE_API_KEY=your-key-here
```

```bash
python3 cli.py --input examples/sample.txt
```

```bash
python3 cli.py --input examples/sample.txt --dry-run
```

Configuration is environment-only (see [.env.example](.env.example); never commit a real key): `TOPICSIEVE_API_KEY`, `TOPICSIEVE_BASE_URL` (default `https://api.openai.com/v1`), `TOPICSIEVE_MODEL` (default `gpt-4o-mini`).

## Method

1. **Score stake, freshness, evidence, distinctness.** Score stake, freshness, evidence, distinctness.
2. **Evidence availability is a gate, not a bonus.** Evidence availability is a gate, not a bonus.
3. **Near-duplicates compete; keep the sharper one.** Near-duplicates compete; keep the sharper one.
4. **Every cut gets a reason.** Every cut gets a reason.
5. **Shortlist size follows publishing cadence.** Shortlist size follows publishing cadence.
6. **Re-score when facts change.** Re-score when facts change.

Full write-up: [docs/method.md](docs/method.md). Templates: [prompts/](prompts/). Examples: [examples/](examples/).

## Use as an Agent Skill

[SKILL.md](SKILL.md) is self-contained. Drop it into your agent's skills directory or paste it into the system prompt.

## More creator tools

- [titleforge](https://github.com/yunkuaichuang/titleforge) — angle-first headline generator
- [de-ai-tone](https://github.com/yunkuaichuang/de-ai-tone) — rewrite AI drafts into natural human voice
- [benchmark-teardown](https://github.com/yunkuaichuang/benchmark-teardown) — teardown viral posts into reusable structure
- [outlineforge](https://github.com/yunkuaichuang/outlineforge) — Structure-first outline builder for creators and writers.
- [tldrforge](https://github.com/yunkuaichuang/tldrforge) — Faithful summaries that keep the numbers, names, and caveats.
- [hashtagforge](https://github.com/yunkuaichuang/hashtagforge) — Title + hashtag sets matched to platform, not keyword stuffing.

## Hosted version

Want this inside a full creator workbench — topics, angles, drafts, and review in one flow, with your accounts, data, and history kept together? Try the hosted workbench at [yunkuaichuang.com](https://yunkuaichuang.com?utm_source=github&utm_medium=readme&utm_campaign=topicsieve).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)

---

## 中文说明

**topicsieve（话题筛选）**：按读者利害、新鲜度、证据可得、角度区分四维打分筛选，每个淘汰给理由。

快速上手（零依赖，Python 3.9+，自带 API key）：先跑离线演示 `python3 cli.py --input examples/sample.txt --offline`，正式使用把自己的 key 放进环境变量 `TOPICSIEVE_API_KEY` 再去掉 `--offline`。`--dry-run` 只打印提示词，`--format json` 输出 JSON。

想在完整创作工作台里使用——话题、角度、稿件、复盘一条流水线，账号、数据与历史统一管理——可访问托管版：[yunkuaichuang.com](https://yunkuaichuang.com?utm_source=github&utm_medium=readme&utm_campaign=topicsieve)。许可证：[MIT](LICENSE)。
