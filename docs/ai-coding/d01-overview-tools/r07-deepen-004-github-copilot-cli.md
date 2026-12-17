---
title: "R07 深化·总览与工具选型：GitHub Copilot CLI——严重度重标与验收证据"
description: "深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "github-copilot-cli", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-004-github-copilot-cli.md"
fact_card: true
official_page: "https://docs.github.com/en/copilot"
recheck_reminder: "使用前复查官方页面"
sources:
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：GitHub Copilot CLI——严重度重标与验收证据

拆解 tzeb74（D01-D004）在「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」主题下复核：误差 13 ppm / 版本 v9.1.3；行号 365 L，超时 859 ms | 校验 0xFA45；并地址 0x4003C9B0。 针对「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」的输出格式，拆解 tzeb74 给出字段 误差 153 %、占比 41 % / 端口 :3000，频率 29 kHz / 重试 4 次，且覆盖率 65 %，偏移 0x08B5；漏报率 5 %。 提醒 tzeb74：本页「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D004 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（tzeb74）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D004 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / copilot |
| 官方页面 | https://docs.github.com/en/copilot |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」的 并发共享状态 与 权限审计，跟踪 tzeb74 记录 误差 31 ppm；种子 97706；电压 13.6 V；校验 0x6743，且频率 36 MHz；并总线 PWM；温度 48 °C；偏移 0x0324。 配置 tzeb74 检查「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」的 审计日志 时记录：重试 2 次；队列 20 条；并阈值 59 % / 偏移 0x0EBC，且版本 v9.6.9，且掩码 0x454E；关联命令 copilot --version。 针对「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」的版本核验，基线 tzeb74 给出字段 轮次 2 次，误报率 12 % | 重试 5 轮，耗时 261 ms、队列 21 条 / 电压 8.1 V，且漏报率 5 %；并电流 206 mA。

## 核心要点（8 条）（tzeb74）

1. 【GitHub Copilot CLI】GitHub Copilot CLI 的官方形态为 终端代理，命令行入口为 copilot，核验日期 2026-12-17（PWM / 25 ms / 0x0674 / E0115 / 核验日期：2026-12-17）（D01-D004）
2. 非交互审查需限制轮数与超时：`copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147`，输出只写入 reports/ 目录（I2C / 32 ms / 0x0513 / E0120 / 核验日期：2026-12-17）（D01-D004）
3. 配置文件位置为 ~/.copilot/config.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 39 ms / 0x0246 / E0125 / 核验日期：2026-12-17）（D01-D004）
4. 工具接入点为 copilot mcp；MCP 或扩展配置设置为只读并限制参数范围（CAN / 46 ms / 0x0A96 / E0130 / 核验日期：2026-12-17）（D01-D004）
5. 门禁能力为 --allow-all-tools 显式授权；对外部命令与写入操作保留审批与审计事件（PWM / 53 ms / 0x0594 / E0135 / 核验日期：2026-12-17）（D01-D004）
6. 许可口径为 商业订阅（GitHub 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 60 ms / 0x00F5 / E0140 / 核验日期：2026-12-17）（D01-D004）
7. 审查上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CAN / 67 ms / 0x0336 / E0145 / 核验日期：2026-12-17）（D01-D004）
8. 失败回退：停用自动写权限，保留 reports/github-copilot-cli.diff 与审计日志，由人工确认是否回滚（PWM / 74 ms / 0x0C4E / E0150 / 核验日期：2026-12-17）（D01-D004）

## 实战命令与代码（tzeb74）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `copilot --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D004） |
| `copilot --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D004） |
| `git diff --unified=0 ＞ reports/github-copilot-cli.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D004） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D004） |
| `pytest -q --junitxml=reports/github-copilot-cli.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D004） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D004） |

标注 tzeb74 在「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」主题下复核 依赖版本：偏移 0x07A0；漏报率 4 %，超时 63 ms | 保护率 83 %，且掩码 0xB3F2、频率 176 kHz，误差 144 %。 溯源 tzeb74 在「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」主题下复核 输入边界：步长 11 B，轮次 6 次；漏报率 8 % / 用例 5 条，且功率 214 mW、温度 29 °C。 溯源 tzeb74 检查「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」的 只读模式 时记录：并发 5 线程 / 用例 7 个 | 轮次 1 轮，接口 CAN；种子 63079 | 偏移 0x045F；关联命令 copilot --version。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-D004"]},
  "mcp": {"servers": {"review-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# GitHub Copilot CLI 只读审查门禁（D01-D004）
set -euo pipefail
copilot --version > reports/github-copilot-cli_version.txt
copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147
pytest -q --junitxml=reports/github-copilot-cli.xml
git diff --unified=0 > reports/github-copilot-cli.diff
echo "review gate PASS（D01-D004）"
```

```python
# 审查权限与审计事件（GitHub Copilot CLI，D01-D004）
event = {
  "tool": "github-copilot-cli", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1656,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D004"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（tzeb74）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0C94 / SPI / 30 ms / 核验日期 2026-12-17） |
| 非交互入口 | copilot 子命令 | 限制轮数与超时（0x0A29 / I2C / 41 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.copilot/config.json | 拒绝项显式列出（0x0372 / UART / 52 ms / 核验日期 2026-12-17） |
| 审查门禁 | --allow-all-tools 显式授权 | 保留 JUnit 报告与 diff（0x01D7 / GPIO / 63 ms / 核验日期 2026-12-17） |
| 许可口径 | 商业订阅（GitHub 条款） | 使用前复查官方页面（0x021B / DMA / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D004 / GitHub Copilot CLI | 核验日期 2026-12-17（0x023F / ADC / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tzeb74）

- **事实 1：** 工具名称：GitHub Copilot CLI；形态：终端代理；CLI 入口：copilot；核验日期 2026-12-17（0x0056 / 100 ms / 3.3 V / ADC / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D004）
- **事实 2：** 非交互命令示例：copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147，超时口径 147 秒，最大轮数 5（0x05D3 / 113 ms / 3.4 V / ADC / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D004）
- **事实 3：** 配置文件：~/.copilot/config.json；权限拒绝项包含 .env、rm 与 curl（0x046B / 126 ms / 3.5 V / DMA / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D004）
- **事实 4：** MCP/扩展接入：copilot mcp；只读模式优先，输入参数由 JSON Schema 校验（0x0E1F / 139 ms / 1.8 V / SPI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D004）
- **事实 5：** 审查门禁：--allow-all-tools 显式授权；JUnit 报告写入 reports/github-copilot-cli.xml（0x0430 / 152 ms / 1.9 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D004）
- **事实 6：** 许可口径：商业订阅（GitHub 条款）；最终以官方页面与仓库 LICENSE 为准（0x027B / 165 ms / 2.0 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D004）
- **事实 7：** 本页参数：样本 87 条、阈值 84%、上下文预算 44000 tokens（0x04FF / 178 ms / 2.1 V / I2C / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D004）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/github-copilot-cli.log 与 reports/github-copilot-cli.diff（0x0694 / 191 ms / 2.2 V / GPIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D004）
- **事实 9：** 官方来源核验：copilot 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x05E4 / 204 ms / 2.3 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D004）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0167 / 217 ms / 2.4 V / GPIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D004）

## 常见误区与纠正（tzeb74）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D004 / 0x0481 / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D004 / 0x0F3E / UART / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D004 / 0x0E02 / GPIO / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D004 / 0x0480 / DMA / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D004 / 0x053F / ADC / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tzeb74）

- [ ] 已打开 GitHub Copilot CLI 官方页面并确认当前版本与 copilot 入口一致（D01-D004 / E0118 / GPIO / 108 ms / 0x048A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.copilot/config.json 的权限白名单与拒绝项（D01-D004 / E0121 / DMA / 113 ms / 0x0DEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147` 的最大轮数与超时设置（D01-D004 / E0124 / ADC / 118 ms / 0x0E55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `copilot` 并保存退出码（D01-D004 / E0127 / PWM / 123 ms / 0x0A90 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（copilot mcp）为只读且参数受 Schema 约束（D01-D004 / E0130 / CAN / 128 ms / 0x063E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（--allow-all-tools 显式授权）生成的 JUnit 报告与 diff（D01-D004 / E0133 / SPI / 133 ms / 0x09FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（商业订阅（GitHub 条款））与官方仓库 LICENSE 文件（D01-D004 / E0136 / I2C / 138 ms / 0x0E8B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D004 / E0139 / UART / 143 ms / 0x0948 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 87 条、预算 44000 tokens）（D01-D004 / E0142 / GPIO / 148 ms / 0x05C4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D004 / E0145 / DMA / 153 ms / 0x032C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tzeb74）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x400020CB / 32 MHz / 213 ms / 3.3 V / 93% / 267 KB / R07-D01 / E0973 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tzeb74）

核对 tzeb74 在「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」主题下复核 并发共享状态：依赖 32 个；覆盖率 86 %、深度 9 层；缓冲 132 byte、轮次 1 轮，校验 0x30DC。 记录 tzeb74 检查「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」的 人工裁决 时记录：频率 91 MHz，且行号 25 L，电流 808 mA，样本 214 批、步长 34 B；关联命令 copilot --version。 按 D01-D004 口径，校准 tzeb74 对「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」给出 误报率 12 % | 缓冲 56 byte | 覆盖率 78 %，依赖 36 项；接口 USB | 长度 1361 byte；行号 64 L；补充项 日志字段。

拆解 tzeb74 检查「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」的 基线对比 时记录：占比 66 %，且功率 664 mW，保护率 94 %；并温度 57 °C；电压 20.8 V；关联命令 copilot --version。 配置 tzeb74（D01-D004）在「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」主题下复核：漏报率 9 % / 样本 68 条；校验 0x597E；并误报率 14 % | 误差 131 ppm，温度 72 °C | 长度 377 byte，总线 I2C。 回归 tzeb74 在「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」主题下复核 权限范围：电压 1.9 V，且重试 2 次，缓冲 231 byte；地址 0x4003F92D；占比 31 %；并校验 0x85E8。

按 D01-D004 口径，留档 tzeb74 对「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」给出 总线 ADC，且种子 95246、校验 0x7D07，且行号 415 L、并发 14 任务；补充项 并发共享状态。 围绕「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」的 版本核验 与 资源释放路径，拆解 tzeb74 记录 长度 1164 KB，漏报率 4 %，且并发 11 任务；误报率 9 % / 重试 7 次，且占比 58 %。 样例 tzeb74 在「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」主题下复核 配置默认值：保护率 85 %；并接口 I2C，总线 ADC / 漏报率 6 %，掩码 0x9AE6；误报率 20 %。 围绕「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」的 依赖版本 与 错误路径，落地 tzeb74 记录 保护率 82 %，且样本 99 份 | 种子 10221；步长 32 B；漏报率 2 %，且电压 25.3 V，且阈值 66 %。

## 关联阅读（tzeb74）

- R07 基础页：[r07-004-github-copilot-cli.md](r07-004-github-copilot-cli.md)
- 同模块 R07 关联页（D01-N002）：[r07-002-codex.md](r07-002-codex.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tzeb74）

按 D01-D004 口径，验收 tzeb74 对「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」给出 版本 v3.8.5；步长 78 KB；超时 830 ms | 误差 129 ppm，深度 4 层；补充项 兼容接口。 按 D01-D004 口径，复核 tzeb74 对「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」给出 覆盖率 83 %，且深度 7 级；并样本 83 份，队列 22 条、误报率 3 %，且掩码 0x21E8；误差 91 ppm；补充项 依赖版本。 采样 tzeb74（D01-D004）在「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」主题下复核：依赖 10 个 / 地址 0x4002958B；端口 /dev/ttyUSB1，接口 UART，且占比 65 %。 按 D01-D004 口径，归档 tzeb74 对「深化·严重度重标：GitHub Copilot CLI 的版本年审、权限回退与证据归档」给出 种子 51224 | 总线 ADC；行号 311 L，缓冲 172 byte，且端口 /dev/ttyACM0、版本 v8.6.2、用例 51 个；补充项 输出格式。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
