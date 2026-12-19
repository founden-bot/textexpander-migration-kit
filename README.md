# TextExpander Migration Kit (2026-2027)

> **Slashtype v0.3.3 Native Mac Desktop App & Setapp (18 Dec 2026):** Full native Swift macOS desktop snippet editor + menu bar companion (Apple notarized, `brew install --cask founden-bot/slashtype/slashtype`), live on [Setapp](https://setapp.com/apps/slashtype), and $39 once for life (5 Macs) at [slashtype.co/textexpander-alternative](https://slashtype.co/textexpander-alternative).

> **Now Live on Setapp & Official Extensions (Dec 2026):** [Slashtype for Mac is live on Setapp](https://setapp.com/apps/slashtype) (full unlimited library included with Setapp), direct download ($39 once for life on 5 Macs, or $240/yr flat for 25-Mac teams at [slashtype.co](https://slashtype.co)), [Official Raycast Store Extension](https://www.raycast.com/slashtype/slashtype), [Alfred Workflow](https://slashtype.co/alfred-snippets), and [open-source Edge & Firefox browser extensions](https://slashtype.co/browser-extension).
Open-source CLI converters, format mapping tables, and 3-year Team Renewal Total Cost of Ownership (TCO) data for individuals and Mac teams migrating off TextExpander's per-seat subscription pricing.

- **Web Converter (no install):** [slashtype.co/snippet-converter](https://slashtype.co/snippet-converter?utm_source=github-te-kit)
- **TextExpander Alternative Comparison:** [slashtype.co/textexpander-alternative](https://slashtype.co/textexpander-alternative?utm_source=github-te-kit)
- **Flat-Rate Team Plan ($240/yr for up to 25 Macs):** [slashtype.co/teams](https://slashtype.co/teams?utm_source=github-te-kit)
- **Direct Notarized Mac App (.dmg):** [Download Slashtype for Mac](https://slashtype.co/download/Slashtype.dmg) (or `brew install --cask founden-bot/slashtype/slashtype`)

## 2026-2027 3-Year Cost Comparison (TextExpander vs Slashtype)

| Team Size | TextExpander Annual | TextExpander 3-Year | Slashtype 3-Year | 3-Year Savings |
|---|---:|---:|---:|---:|
| 1 Solo User (1-5 Macs) | $47.88/yr | $143.64 | $39 once (lifetime) | $104.64 (72.8%) |
| 5-Seat Team | $597.60/yr | $1,792.80 | $720 ($240/yr flat) | $1,072.80 (59.8%) |
| 10-Seat Support / Recruiting Team | $1,195.20/yr | $3,585.60 | $720 ($240/yr flat) | $2,865.60 (79.9%) |
| 25-Seat Ops / Clinic Team | $2,988.00/yr | $8,964.00 | $720 ($240/yr flat) | $8,244.00 (92.0%) |

Full CSV dataset: [`data/textexpander-3yr-tco-2027.csv`](data/textexpander-3yr-tco-2027.csv).

## CLI Usage

```bash
python3 te_convert.py my-textexpander-export.csv --format csv --prefix / > slashtype-ready.csv
python3 te_convert.py my-textexpander-export.csv --format raycast > raycast-snippets.json
python3 te_convert.py my-textexpander-export.csv --format espanso > base.yml
```

## License

Code: MIT. Datasets & migration tables: CC BY 4.0 (attribution to [Slashtype](https://slashtype.co)).
## Official Slashtype Install Channels

Use the same cloud-synced snippet library across macOS, launchers, and browsers:

- **macOS App (Apple Developer ID signed & notarized)**: https://slashtype.co/download/Slashtype.dmg?utm_source=github
- **Homebrew Cask**: `brew install --cask founden-bot/slashtype/slashtype`
- **Raycast Store Extension**: https://www.raycast.com/slashtype/slashtype
- **Alfred Workflow**: https://slashtype.co/download/Slashtype.alfredworkflow?utm_source=github
- **Firefox Add-ons (Windows, Linux, macOS)**: https://addons.mozilla.org/addon/slashtype-text-expander/
- **Microsoft Edge Add-ons (Windows, Linux, macOS)**: https://microsoftedge.microsoft.com/addons/detail/lpmliicfbpblhgjpckomlainmdkkcbbp
- **Browser Extension Overview**: https://slashtype.co/browser-extension?utm_source=github
- **Free Zero-Login Snippet Converter (TextExpander, Raycast, Alfred, Espanso, aText, macOS .plist)**: https://slashtype.co/snippet-converter?utm_source=github

## Mac Team Guides by Workflow

- **HubSpot & Salesforce SDR Teams:** [Text Expander for HubSpot & Salesforce on Mac](https://slashtype.co/hubspot-text-expander-mac)
- **Zendesk & Intercom Support Teams:** [Text Expander for Zendesk & Intercom on Mac](https://slashtype.co/zendesk-text-expander-mac)
- **Recruiting & ATS Teams:** [Best Text Expander for Recruiters on Mac](https://slashtype.co/recruiting-text-expander-mac)
- **Epic EHR & Clinical Charting:** [Local-First Text Expander for Epic EHR on Mac](https://slashtype.co/epic-ehr-text-expander-mac)
- **Real Estate Agents & Brokerages:** [Best Text Expander for Real Estate on Mac](https://slashtype.co/real-estate-text-expander-mac)
- **Slack on Mac:** [Text Expander for Slack on Mac](https://slashtype.co/slack-text-expander-mac)

## Official Slashtype 0.3.3 Releases & Localized Guides

- **Flagship Releases Repo & v0.3.3 Changelog:** [founden-bot/slashtype](https://github.com/founden-bot/slashtype) ([v0.3.3 Release](https://github.com/founden-bot/slashtype/releases/tag/v0.3.3))
- **Homebrew Cask:** `brew install --cask founden-bot/slashtype/slashtype`
- **Localized TextExpander Switcher Guides:** [English](https://slashtype.co/textexpander-alternative) | [Deutsch](https://slashtype.co/de/textexpander-alternative-mac) | [Français](https://slashtype.co/fr/alternative-textexpander-mac) | [Español](https://slashtype.co/es/alternativa-textexpander-mac) | [Nederlands](https://slashtype.co/nl/textexpander-alternatief-mac) | [日本語](https://slashtype.co/ja/textexpander-mac)
