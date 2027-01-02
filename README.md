# TextExpander Migration Kit (2026-2027)

> **January 2027 Switcher Offer (through January 31, 2027):** Migrate off TextExpander ($60/yr Pro or $120/seat/yr Business) to **Slashtype Personal Lifetime for $19 once** (regularly $39, code `NEWYEAR27` at [slashtype.co/deal/newyear](https://slashtype.co/deal/newyear?utm_source=github-te-kit) — covers up to 5 Mac & Windows computers + iPhone, iPad & Android) or **Team Starter at $99/yr flat** for up to 10 computers ([slashtype.co/switch](https://slashtype.co/switch?utm_source=github-te-kit)) / **Team at $240/yr flat** for up to 25 computers ([slashtype.co/teams](https://slashtype.co/teams?utm_source=github-te-kit)).

> **Ready Q1 2027 Role Migration Guides & CC BY 4.0 Snippet Packs:** [Customer Support (28 macros)](https://slashtype.co/support-reply-snippets?utm_source=github-te-kit) · [Recruiting & Talent Ops (26 macros)](https://slashtype.co/recruiting-text-expander-mac?utm_source=github-te-kit) · [Sales Ops & HubSpot](https://slashtype.co/hubspot-text-expander-mac?utm_source=github-te-kit) · [Clinical & Therapy SOAP (26 zero-PHI templates, local-only mode)](https://slashtype.co/clinical-notes-text-expander-mac?utm_source=github-te-kit) · [Legal & Paralegal Ops (25 templates)](https://slashtype.co/legal-text-expander-mac?utm_source=github-te-kit) · [Live 21-App 2027 Benchmark](https://founden-bot.github.io/mac-text-expander-benchmarks-2027/) · [Public Remote MCP Server (`slashtype.co/api/mcp`)](https://slashtype.co/.well-known/mcp/server-card.json)

Before switching, [check a TextExpander CSV or group file in your browser](https://slashtype.co/textexpander-alternative?utm_source=github-te-kit#check-snippets). The file stays on your device. Check one group first, then compare the results with your originals.

Open-source CLI converters, format mapping tables, and 3-year Team Renewal Total Cost of Ownership (TCO) data for individuals and Mac teams migrating off TextExpander's per-seat subscription pricing.

- **In the Mac app, without an account:** open Slashtype, choose File > Import Existing Snippets and drop your TextExpander export there. You see every abbreviation before anything is added, and the file stays on your Mac.
- **Web Converter (no install):** [slashtype.co/snippet-converter](https://slashtype.co/snippet-converter?utm_source=github-te-kit)
- **TextExpander Alternative Comparison:** [slashtype.co/textexpander-alternative](https://slashtype.co/textexpander-alternative?utm_source=github-te-kit)
- **What 21 text expanders cost, how many computers a licence covers and how they sync (each price read on the maker's own page, 27 Dec 2026, CSV and JSON):** https://github.com/founden-bot/mac-text-expander-benchmarks-2027
- **Flat-Rate Team Plan ($240/yr for up to 25 Macs):** [slashtype.co/teams](https://slashtype.co/teams?utm_source=github-te-kit)
- **Direct Notarized Mac App (.dmg):** [Download Slashtype for Mac](https://slashtype.co/download/Slashtype.dmg) (or `brew install --cask founden-bot/slashtype/slashtype`)

## 2026-2027 3-Year Cost Comparison (TextExpander vs Slashtype)

Annual US list prices checked 20 December 2026. TextExpander Pro is $60 per year for one person. Business is $120 per person per year. We compare one Mac per teammate, with prices held constant for three years. The solo comparison uses the $39 one-time purchase.

| Team Size | TextExpander Annual | TextExpander 3-Year | Slashtype 3-Year | 3-Year Savings |
|---|---:|---:|---:|---:|
| 1 Solo User (1-5 Macs) | $60/yr | $180 | $39 once (lifetime) | $141 (78.3%) |
| 5-Seat Team | $600/yr | $1,800 | $720 ($240/yr flat) | $1,080 (60.0%) |
| 10-Seat Support / Recruiting Team | $1,200/yr | $3,600 | $720 ($240/yr flat) | $2,880 (80.0%) |
| 25-Seat Ops / Clinic Team | $3,000/yr | $9,000 | $720 ($240/yr flat) | $8,280 (92.0%) |

Full CSV dataset: [`data/textexpander-3yr-tco-2027.csv`](data/textexpander-3yr-tco-2027.csv).

## What to check before importing

Export each group as CSV from TextExpander's Import / Export page. The Mac app can also export a `.textexpander` group, which works in the browser. The command-line tool below takes CSV.

| In your export | In Slashtype |
|---|---|
| `%clipboard` | `{clipboard}` inserts your clipboard contents. |
| <code>%&#124;</code> | `{cursor}` sets the insertion point. |
| A fill-in prompt | The prompt stays literal. Replace it with plain text or a cursor marker. |
| A script entry in a group file | The browser skips it. |

Check the abbreviation and body together. If your source library is still active, test the new library with a different prefix so the two apps do not expand the same shortcut.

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
- **Epic EHR & Clinical Charting:** [Text Expander for Epic EHR on Mac](https://slashtype.co/epic-ehr-text-expander-mac)
- **Real Estate Agents & Brokerages:** [Best Text Expander for Real Estate on Mac](https://slashtype.co/real-estate-text-expander-mac)
- **Slack on Mac:** [Text Expander for Slack on Mac](https://slashtype.co/slack-text-expander-mac)

## Official Slashtype Releases & Localized Guides

- [Current release and checksums](https://github.com/founden-bot/slashtype/releases/latest)
- **Homebrew Cask:** `brew install --cask founden-bot/slashtype/slashtype`
- **Localized TextExpander Switcher Guides:** [English](https://slashtype.co/textexpander-alternative) | [Deutsch](https://slashtype.co/de/textexpander-alternative-mac) | [Français](https://slashtype.co/fr/alternative-textexpander-mac) | [Español](https://slashtype.co/es/alternativa-textexpander-mac) | [Nederlands](https://slashtype.co/nl/textexpander-alternatief-mac) | [日本語](https://slashtype.co/ja/textexpander-mac)

## Cross-Platform & B2B Team Integrations (Dec 2026)

Your imported snippets sync across one flat-rate library (**20 snippets free offline**, **$39 once for life** on up to 5 computers, or **$240/year flat** for 25-computer teams):
- **Desktop & Launchers:** [Mac](https://slashtype.co) | [Windows](https://slashtype.co/windows) | [Raycast](https://www.raycast.com/slashtype/slashtype) | [Alfred](https://github.com/founden-bot/alfred-slashtype)
- **Browsers & Editors:** [Edge & Firefox](https://slashtype.co/browser-extension) | [VS Code, Cursor & Windsurf (.vsix)](https://github.com/founden-bot/slashtype-vscode)
- **Helpdesk, Chat, CRM & Email:** [Zendesk](https://slashtype.co/zendesk) | [Crisp](https://slashtype.co/crisp) | [Intercom](https://slashtype.co/intercom) | [LiveChat](https://slashtype.co/livechat) | [Front](https://slashtype.co/front) | [Help Scout](https://slashtype.co/helpscout) | [Missive](https://slashtype.co/missive) | [Slack](https://slashtype.co/slack) | [Pipedrive](https://slashtype.co/pipedrive) | [Trello](https://slashtype.co/trello) | [Gmail](https://slashtype.co/gmail) | [Outlook](https://slashtype.co/outlook) | [Thunderbird](https://slashtype.co/thunderbird)

## Slashtype Across Every Editor, Browser & Desktop

One Slashtype library ($39 once for up to 5 computers, or $240/year flat for 25-computer teams) syncs across [macOS](https://slashtype.co), [Windows](https://slashtype.co/windows), [Edge & Firefox](https://slashtype.co/browser-extension), [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=slashtype.slashtype), [JetBrains IDEs](https://slashtype.co/jetbrains), [Sublime Text](https://slashtype.co/sublime), [Neovim](https://slashtype.co/neovim), [Emacs](https://slashtype.co/emacs), [Slack](https://slashtype.co/slack), [Zendesk](https://slashtype.co/zendesk), and [Intercom](https://slashtype.co/intercom).

## Private-Practice Therapists & Clinicians Leaving TextExpander

Clinicians charting in **SimplePractice, JaneApp, TherapyNotes, Practice Better, or Elation** on Mac can export their non-PHI clinical dot-phrases from TextExpander as CSV and convert them locally in the browser (nothing uploaded until saved):

- **Local-only Mac clinical guide & 20 zero-PHI templates (SOAP, DAP, BIRP, GIRP, MSE, telehealth log, intake, after-visit summary):** [slashtype.co/clinical-notes-text-expander-mac](https://slashtype.co/clinical-notes-text-expander-mac?utm_source=github-te-kit)
- **No account needed on 1 Mac:** Up to 20 templates stay locally on your Mac in `own.json` (unlimited local-only via Setapp), or $39 once for life (5 computers) / $240/year flat for group practices (25 computers).
- **HIPAA note:** Never keep patient names or PHI in snippet files. Slashtype does not sign BAAs; keep blank shells only and type patient details inside your EHR.

## 2027 Renewal Comparison & Interactive 20-Snippet Role Packs

- **TextExpander vs Raycast Pro vs Slashtype (2027):** https://slashtype.co/textexpander-vs-raycast-snippets
- **January 2027 SaaS Renewal Calculator:** https://slashtype.co/savings-calculator
- **Technical Recruiters & Hiring (20 messages):** https://slashtype.co/recruiting-text-expander-mac
- **Executive Assistants & Chiefs of Staff (20 templates):** https://slashtype.co/executive-assistant-text-expander-mac
- **Multilingual Customer Success (20 templates, EN/DE/FR/ES/NL/JA):** https://slashtype.co/multilingual-customer-success-text-expander-mac

## 8 Complete Role Desk Bundles (210 CC BY 4.0 Shortcuts, 25–28 per Role)

- **Developer & Engineering Desk (26):** `/devpr`, `/devlgtm`, `/devrepro`, `/devinc`, `/devsql`, `/devk8s`, `/devadr`, `/devoncl` → [Preview & 1-click import](https://slashtype.co/snippet-packs/complete-developer-desk?utm_source=github&utm_medium=readme)
- **Customer Support Desk (28):** `/received`, `/details`, `/vipack`, `/bugfix`, `/outageok`, `/csat` → [Preview & 1-click import](https://slashtype.co/snippet-packs/complete-support-desk?utm_source=github&utm_medium=readme)
- **Sales & Recruiting Desk (26):** `/sintro`, `/swarm`, `/sbump`, `/sdisco`, `/srecap`, `/smap` → [Preview & 1-click import](https://slashtype.co/snippet-packs/complete-sales-recruiting?utm_source=github&utm_medium=readme)
- **Accounting, Tax & Bookkeeping Desk (28):** `/taxeng`, `/taxorg`, `/taxw2`, `/tax1099`, `/taxk1` → [Preview & 1-click import](https://slashtype.co/snippet-packs/complete-accounting-tax-desk?utm_source=github&utm_medium=readme)
- **Browser-local importer (TextExpander CSV, Raycast JSON, Alfred, Espanso, Text Blaze — no account needed to test):** [slashtype.co/import-snippets](https://slashtype.co/import-snippets?utm_source=github&utm_medium=readme)
- **Zero-subscription pricing:** Free forever (20 snippets on 1 computer); **$39 once for life** (**$19 New Year offer through Jan 31, 2027** at [slashtype.co/deal/newyear](https://slashtype.co/deal/newyear?utm_source=github&utm_medium=readme)) across up to 5 Macs & Windows PCs, or **$99/yr flat** for 10-computer teams ([slashtype.co/switch](https://slashtype.co/switch?utm_source=github&utm_medium=readme)).
