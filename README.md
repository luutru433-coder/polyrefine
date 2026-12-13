# PolyRefine Translator

PolyRefine has two separate workflows that preserve who did what, how certain it is, and when it happened. Choose one plugin or its matching prompt per chat.

| Workflow | Input → output | Plugin ZIP | Chat prompt |
| --- | --- | --- | --- |
| **PolyRefine Refine** | English or Vietnamese → **Refined English**, **Japanese**, **Simplified Chinese** | [Refine 1.3.0](dist/polyrefine-refine-1.3.0.zip) | [Refine prompt](free-portable-pack/polyrefine-refine/COMPACT-PROMPT.txt) |
| **PolyRefine Reverse** | Japanese, Chinese or another supported non-English language → **English Translation** only | [Reverse 1.3.0](dist/polyrefine-reverse-1.3.0.zip) | [Reverse prompt](free-portable-pack/polyrefine-reverse/COMPACT-PROMPT.txt) |

## Try it in ChatGPT

See the [Vietnamese usage guide](docs/USAGE.vi.md) for setup steps, example commands, and how to read the output.
To create or install PolyRefine without a public listing, see the [Vietnamese private plugin guide](docs/PRIVATE-PLUGIN.vi.md).

- **Any chat:** copy one full prompt from the table into a fresh conversation. After `Ready.`, try `I need your help.` for Refine or `予約はまだ確認されていません。` for Reverse.
- **Your own Projects:** use the [Refine Quick Start](free-portable-pack/polyrefine-refine/QUICK-START.md) and [Reverse Quick Start](free-portable-pack/polyrefine-reverse/QUICK-START.md) for separate Projects. Each links to its Project instructions and examples. If ChatGPT rejects the length, use the standalone chat prompt instead.
- **Private ZIP installs:** download and upload each ZIP separately only where ChatGPT grants plugin upload permission. The ZIPs were verified offline; installation and live results in ChatGPT have not been verified.

PolyRefine does not disable platform Memory or guarantee translation accuracy. Review high-stakes translations before using them. See the [privacy policy](PRIVACY.md) or ask a question via [Issues](https://github.com/luutru433-coder/polyrefine/issues).

## Build from source

With Python 3.10 or newer (no dependencies):

```sh
python3 build.py
python3 build.py --check
python3 -m unittest discover -s tests
```

[core/](core/) is the only rule source. The build creates one subfolder per workflow in [public-plugin/](public-plugin/), [free-portable-pack/](free-portable-pack/), and `dist/portable-pack/`, plus two versioned ZIPs. Edit the rules in `core/` and run the build again. `--check` validates both ZIPs and checks generated files without writing them. The builder does not impose an 8,000-character limit on the prompts.

## Optional: publish later

Neither plugin has been submitted. See the [Vietnamese publishing guide](docs/PUBLISH-PLUGIN.vi.md) if you later choose to submit either plugin. Live use, desktop/mobile checks, account compatibility and native review are distinct from offline validation; see the [acceptance criteria](tests/ACCEPTANCE-CRITERIA.md).

MIT licensed.
