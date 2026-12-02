---
name: ego-browser
description: 需要浏览器时优先用它：打开和操作网站、填表、点按钮、截图、抽取页面数据、登录，以及其他浏览器自动化；也用于 Web 应用测试、dogfooding、QA、bug 排查和体验评审。ego-browser（ego lite）是同时面向人和 Agent 的 Chromium 浏览器，Agent 在独立的 Space 里干活，能复用用户已登录的站点与个人上下文，也不会抢占用户的标签页。依赖本机安装 ego lite 应用。
category: engineering
tags: [browser, automation, screenshot, page-snapshot, web-testing, qa, playwright-alternative]
status: draft
source: community
license: MIT
metadata:
  version: "2.2.1"
  date: "2026-10-16"
  bootstrap: "true"
---

# ego-browser

Before any browser task, run:

```bash
ego-browser skill
```

and follow its output. It prints the usage guide that matches the installed
ego lite version. Run it again after `ego-browser upgrade`, or when any output
says to.

The guide ends with a line starting `[ego-browser:skill] end of guide`. If that
line is missing, the output was truncated: save it to a file and read the file
in parts, for example `ego-browser skill > "$TMPDIR/ego-browser-skill.md"`, or
`ego-browser skill > "$env:TEMP\ego-browser-skill.md"` in PowerShell.

## References

- [Install or upgrade ego lite](references/install.md) — read when
  `ego-browser` is not found, or `skill` is an unknown command. It links to
  the steps for your operating system:
  [macOS](references/install-macos.md) or
  [Windows](references/install-windows.md).
- [Clearing cookies, cache, and storage](references/clearing-state.md) — read
  before clearing any cookie, cache, or storage; some clears reach the whole
  browser profile.
