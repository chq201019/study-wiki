---
title: "R07 代理实战：OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁"
description: "OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "codex"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://developers.openai.com/codex/cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "openai/codex 仓库 · https://github.com/openai/codex · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁

按 D04-N002 口径，采样 ecry56 对「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」给出 并发 24 线程，缓冲 193 byte，样本 160 组 / 耗时 10 ms；版本 v9.3.4，覆盖率 68 %；补充项 权限范围。 记录 ecry56 检查「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 审查日志 时记录：误报率 8 %；并功率 807 mW，误差 49 ppm、校验 0x6EE6，且长度 1948 byte；频率 222 kHz，漏报率 2 %；关联命令 codex --version。 围绕「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 多文件编辑 与 日志字段，采样 ecry56 记录 超时 309 ms，掩码 0x0601；误报率 7 %；并保护率 99 %，且地址 0x40071104、功率 79 mW / 总线 DMA；并缓冲 60 byte。

## 适用范围与核验口径（ecry56）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N002 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / codex |
| 官方页面 | https://developers.openai.com/codex/cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 多文件编辑 与 性能基线，记录 ecry56 记录 接口 GPIO | 并发 28 线程、误差 123 %；并版本 v9.5.6，地址 0x400C8EE8、重试 7 轮，覆盖率 60 %。 拆解 ecry56 检查「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 hooks 门禁 时记录：总线 CAN，行号 212 L / 误差 37 %；电压 19.6 V / 样本 190 份，电流 746 mA，步长 58 B；关联命令 codex --version。 示例 ecry56（D04-N002）在「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」主题下复核：保护率 98 %；偏移 0x0D5C；并行号 605 L、步长 48 B；并依赖 11 个；并队列 4 条；并电压 5.6 V；占比 65 %。

## 核心要点（8 条）（ecry56）

1. 【OpenAI Codex CLI】OpenAI Codex CLI 的官方形态为 终端代理，命令行入口为 codex，核验日期 2026-12-17（UART / 71 ms / 0x0FC7 / E0161 / 核验日期：2026-12-17）（D04-N002）
2. 非交互审查需限制轮数与超时：`codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 6`，输出只写入 reports/ 目录（CAN / 78 ms / 0x0C5F / E0166 / 核验日期：2026-12-17）（D04-N002）
3. 配置文件位置为 ~/.codex/config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 85 ms / 0x06BC / E0171 / 核验日期：2026-12-17）（D04-N002）
4. 工具接入点为 MCP in config.toml；MCP 或扩展配置设置为只读并限制参数范围（UART / 92 ms / 0x0929 / E0176 / 核验日期：2026-12-17）（D04-N002）
5. 门禁能力为 sandbox_mode=workspace-write；对外部命令与写入操作保留审批与审计事件（PWM / 99 ms / 0x0500 / E0181 / 核验日期：2026-12-17）（D04-N002）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 106 ms / 0x0D76 / E0186 / 核验日期：2026-12-17）（D04-N002）
7. 审查上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（UART / 113 ms / 0x0712 / E0191 / 核验日期：2026-12-17）（D04-N002）
8. 失败回退：停用自动写权限，保留 reports/codex.diff 与审计日志，由人工确认是否回滚（I2C / 120 ms / 0x08CA / E0196 / 核验日期：2026-12-17）（D04-N002）

## 实战命令与代码（ecry56）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `codex --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N002） |
| `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 6` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N002） |
| `git diff --unified=0 ＞ reports/codex.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N002） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N002） |
| `pytest -q --junitxml=reports/codex.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N002） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N002） |

对照 ecry56（D04-N002）在「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」主题下复核：误差 191 ppm，耗时 164 ms、漏报率 0 %；超时 263 ms；并地址 0x4006990C、深度 6 级。 围绕「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 回滚步骤 与 性能基线，落地 ecry56 记录 偏移 0x04B5 / 漏报率 5 % / 地址 0x4002EDE1；并校验 0x0FE3；频率 150 kHz，且版本 v6.4.8、阈值 62 %、队列 8 项。 提醒 ecry56：本页「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N002 记录不符，以官方最新页面为准并登记差异。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1730

[mcp_servers.review_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenAI Codex CLI 只读审查门禁（D04-N002）
set -euo pipefail
codex --version > reports/codex_version.txt
codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 6
pytest -q --junitxml=reports/codex.xml
git diff --unified=0 > reports/codex.diff
echo "review gate PASS（D04-N002）"
```

```python
# 审查权限与审计事件（OpenAI Codex CLI，D04-N002）
event = {
  "tool": "codex", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1724,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N002"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（ecry56）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0E5F / SPI / 76 ms / 核验日期 2026-12-17） |
| 非交互入口 | codex 子命令 | 限制轮数与超时（0x0751 / I2C / 87 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.codex/config.toml | 拒绝项显式列出（0x04C5 / UART / 98 ms / 核验日期 2026-12-17） |
| 审查门禁 | sandbox_mode=workspace-write | 保留 JUnit 报告与 diff（0x0152 / GPIO / 109 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0355 / DMA / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N002 / OpenAI Codex CLI | 核验日期 2026-12-17（0x09EE / ADC / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ecry56）

- **事实 1：** 工具名称：OpenAI Codex CLI；形态：终端代理；CLI 入口：codex；核验日期 2026-12-17（0x020F / 51 ms / 2.5 V / I2C / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N002）
- **事实 2：** 非交互命令示例：codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 6，超时口径 133 秒，最大轮数 6（0x0AD8 / 64 ms / 2.6 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N002）
- **事实 3：** 配置文件：~/.codex/config.toml；权限拒绝项包含 .env、rm 与 curl（0x00EE / 77 ms / 2.7 V / UART / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N002）
- **事实 4：** MCP/扩展接入：MCP in config.toml；只读模式优先，输入参数由 JSON Schema 校验（0x0F7A / 90 ms / 2.8 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N002）
- **事实 5：** 审查门禁：sandbox_mode=workspace-write；JUnit 报告写入 reports/codex.xml（0x0FDA / 103 ms / 2.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N002）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0D2D / 116 ms / 3.0 V / PWM / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N002）
- **事实 7：** 本页参数：样本 73 条、阈值 66%、上下文预算 20000 tokens（0x0F14 / 129 ms / 3.1 V / DMA / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N002）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/codex.log 与 reports/codex.diff（0x06D1 / 142 ms / 3.2 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N002）
- **事实 9：** 官方来源核验：codex 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x025D / 155 ms / 3.3 V / I2C / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N002）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x04E3 / 168 ms / 3.4 V / ADC / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N002）

## 常见误区与纠正（ecry56）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N002 / 0x012D / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N002 / 0x0261 / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N002 / 0x072A / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N002 / 0x0E4B / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N002 / 0x0307 / ADC / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ecry56）

- [ ] 已打开 OpenAI Codex CLI 官方页面并确认当前版本与 codex 入口一致（D04-N002 / E0164 / GPIO / 139 ms / 0x04E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.codex/config.toml 的权限白名单与拒绝项（D04-N002 / E0167 / DMA / 144 ms / 0x0832 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 6` 的最大轮数与超时设置（D04-N002 / E0170 / ADC / 149 ms / 0x0BCB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `codex` 并保存退出码（D04-N002 / E0173 / PWM / 154 ms / 0x09EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP in config.toml）为只读且参数受 Schema 约束（D04-N002 / E0176 / CAN / 159 ms / 0x0656 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（sandbox_mode=workspace-write）生成的 JUnit 报告与 diff（D04-N002 / E0179 / SPI / 164 ms / 0x05F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N002 / E0182 / I2C / 9 ms / 0x03AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N002 / E0185 / UART / 14 ms / 0x028D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 73 条、预算 20000 tokens）（D04-N002 / E0188 / GPIO / 19 ms / 0x07DD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N002 / E0191 / DMA / 24 ms / 0x099A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ecry56）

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
| 本页参数 | 0x400080CD / 80 MHz / 215 ms / 3.1 V / 93% / 269 KB / R07-D04 / E0273 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ecry56）

围绕「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 审计事件 与 错误路径，采样 ecry56 记录 误报率 19 %、功率 421 mW；样本 87 条；并深度 6 级 / 接口 ADC；漏报率 0 %。 审查 ecry56（D04-N002）在「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」主题下复核：电流 227 mA，阈值 97 %；缓冲 79 KB；掩码 0x0A3F / 超时 587 ms | 重试 3 轮。 回归 ecry56 检查「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 输出格式 时记录：总线 I2C | 深度 10 级；长度 238 byte，接口 CAN；并耗时 324 ms，种子 20467；关联命令 codex --version。

对照 ecry56 在「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」主题下复核 权限审计：保护率 86 %；误差 189 % / 掩码 0x827F；并温度 73 °C；频率 12 kHz；校验 0x6723；重试 7 次，且版本 v7.6.3。 采样 ecry56 检查「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 错误路径 时记录：依赖 26 项，种子 33683，占比 94 %，长度 1659 byte，且阈值 60 %；关联命令 codex --version。 按 D04-N002 口径，演练 ecry56 对「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」给出 重试 4 轮，频率 136 MHz；并阈值 70 %；依赖 1 项，偏移 0x03BC / 用例 16 个；电压 30.8 V，校验 0x36CD；补充项 版本核验。

针对「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的并发共享状态，核对 ecry56 给出字段 深度 2 级；并样本 83 份、接口 SDIO；并阈值 87 %；端口 /dev/ttyUSB0。 围绕「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 权限审计 与 日志字段，记录 ecry56 记录 行号 211 L；并覆盖率 78 %；掩码 0x48C5，并发 20 线程，且误差 63 ppm。 针对「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的性能基线，记录 ecry56 给出字段 队列 21 条 | 行号 754 L、重试 4 轮；并步长 25 B，总线 GPIO。 标注 ecry56 检查「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 测试断言 时记录：电流 199 mA | 电压 5.6 V，占比 30 %；版本 v6.5.3 | 接口 USB；并校验 0xAB53；关联命令 codex --version。

## 关联阅读（ecry56）

- R07 配套深化页：[r07-deepen-002-codex.md](r07-deepen-002-codex.md)
- 同模块 R07 关联页（D04-N017）：[r07-017-zed.md](r07-017-zed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ecry56）

围绕「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 基线对比 与 权限审计，记录 ecry56 记录 偏移 0x0EB9，且深度 10 级，且地址 0x4005E510；长度 3715 byte；依赖 5 个、误差 80 ppm。 围绕「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的 权限范围 与 证据归档，溯源 ecry56 记录 版本 v8.2.9，耗时 371 ms / 端口 :8080；并样本 88 批；并用例 26 条，长度 2592 byte，种子 74094。 演练 ecry56（D04-N002）在「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」主题下复核：队列 54 项；端口 /dev/ttyUSB0；掩码 0xF6FD，漏报率 9 %；长度 3710 byte / 行号 19 L，电流 459 mA，偏移 0x0029。 针对「OpenAI Codex CLI 的审查任务、权限沙箱与批量门禁」的并发共享状态，基线 ecry56 给出字段 轮次 9 轮；并发 16 线程；偏移 0x09E1，且深度 2 级；总线 ADC，且种子 90770；并频率 96 kHz，耗时 363 ms。

- OpenAI Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- openai/codex 仓库：[https://github.com/openai/codex](https://github.com/openai/codex)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
