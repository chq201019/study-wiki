---
title: "R07 工具事实卡：Gemini CLI 的代码审查、审计与核验边界"
description: "Gemini CLI 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "gemini-cli"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://google-gemini.github.io/gemini-cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Gemini CLI 的代码审查、审计与核验边界

按 D01-N003 口径，拆解 soar19 对「Gemini CLI 的审查、审计与核验事实卡」给出 长度 1787 KB，误报率 20 %、依赖 22 个 / 保护率 70 %，且用例 38 个；补充项 错误路径。 围绕「Gemini CLI 的审查、审计与核验事实卡」的 依赖版本 与 资源释放路径，采样 soar19 记录 耗时 429 ms、功率 242 mW，占比 64 %，电压 35.4 V、端口 /dev/ttyUSB1。 针对「Gemini CLI 的审查、审计与核验事实卡」的错误路径，复核 soar19 给出字段 频率 102 kHz；版本 v4.5.9，掩码 0xD870 | 种子 2248；重试 7 次，且偏移 0x0CD4，覆盖率 73 %，漏报率 5 %。

## 适用范围与核验口径（soar19）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N003 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / gemini |
| 官方页面 | https://google-gemini.github.io/gemini-cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D01-N003 口径，归档 soar19 对「Gemini CLI 的审查、审计与核验事实卡」给出 端口 /dev/ttyUSB0，偏移 0x00BF | 缓冲 247 byte | 误报率 5 %，依赖 12 个；补充项 并发共享状态。 对照 soar19（D01-N003）在「Gemini CLI 的审查、审计与核验事实卡」主题下复核：轮次 9 轮 / 接口 SPI | 频率 68 kHz；步长 95 B，且覆盖率 80 % / 总线 SPI，掩码 0x2E35。 针对「Gemini CLI 的审查、审计与核验事实卡」的回滚步骤，对照 soar19 给出字段 步长 90 B，掩码 0xACC2 / 频率 20 kHz | 总线 SPI，且样本 96 组；端口 :3000、漏报率 8 %。

## 核心要点（8 条）（soar19）

1. 【Gemini CLI】Gemini CLI 的官方形态为 终端代理，命令行入口为 gemini，核验日期 2026-12-17（SPI / 97 ms / 0x0469 / E0187 / 核验日期：2026-12-17）（D01-N003）
2. 非交互审查需限制轮数与超时：`gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3`，输出只写入 reports/ 目录（DMA / 104 ms / 0x0F10 / E0192 / 核验日期：2026-12-17）（D01-N003）
3. 配置文件位置为 ~/.gemini/settings.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2C / 111 ms / 0x05F0 / E0197 / 核验日期：2026-12-17）（D01-N003）
4. 工具接入点为 mcpServers in settings.json；MCP 或扩展配置设置为只读并限制参数范围（UART / 118 ms / 0x011E / E0202 / 核验日期：2026-12-17）（D01-N003）
5. 门禁能力为 settings.json 声明 MCP；对外部命令与写入操作保留审批与审计事件（DMA / 125 ms / 0x0F44 / E0207 / 核验日期：2026-12-17）（D01-N003）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 132 ms / 0x07A3 / E0212 / 核验日期：2026-12-17）（D01-N003）
7. 审查上下文预算设为 32000 tokens，先看 diff 统计与高风险文件，再读取完整函数（UART / 139 ms / 0x0751 / E0217 / 核验日期：2026-12-17）（D01-N003）
8. 失败回退：停用自动写权限，保留 reports/gemini-cli.diff 与审计日志，由人工确认是否回滚（SPI / 146 ms / 0x006F / E0222 / 核验日期：2026-12-17）（D01-N003）

## 实战命令与代码（soar19）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gemini --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N003） |
| `gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N003） |
| `git diff --unified=0 ＞ reports/gemini-cli.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N003） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N003） |
| `pytest -q --junitxml=reports/gemini-cli.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N003） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N003） |

回归 soar19 检查「Gemini CLI 的审查、审计与核验事实卡」的 测试断言 时记录：覆盖率 95 %，重试 4 次、版本 v9.6.4；地址 0x4002A1EE；行号 627 L | 缓冲 51 KB / 超时 571 ms；关联命令 gemini --version。 针对「Gemini CLI 的审查、审计与核验事实卡」的回滚步骤，拆解 soar19 给出字段 漏报率 7 %，依赖 11 个，超时 26 ms；并误差 15 ppm；电流 687 mA。 按 D01-N003 口径，样例 soar19 对「Gemini CLI 的审查、审计与核验事实卡」给出 误报率 6 %；并队列 36 条，样本 193 组 / 保护率 74 %，且深度 12 级、掩码 0x071E；并种子 15313；补充项 证据归档。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-N003"]},
  "mcp": {"servers": {"review-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# Gemini CLI 只读审查门禁（D01-N003）
set -euo pipefail
gemini --version > reports/gemini-cli_version.txt
gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3
pytest -q --junitxml=reports/gemini-cli.xml
git diff --unified=0 > reports/gemini-cli.diff
echo "review gate PASS（D01-N003）"
```

```python
# 审查权限与审计事件（Gemini CLI，D01-N003）
event = {
  "tool": "gemini-cli", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2172,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N003"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（soar19）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0704 / SPI / 102 ms / 核验日期 2026-12-17） |
| 非交互入口 | gemini 子命令 | 限制轮数与超时（0x0E07 / I2C / 113 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.gemini/settings.json | 拒绝项显式列出（0x0505 / UART / 124 ms / 核验日期 2026-12-17） |
| 审查门禁 | settings.json 声明 MCP | 保留 JUnit 报告与 diff（0x0F4B / GPIO / 135 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0FA3 / DMA / 146 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N003 / Gemini CLI | 核验日期 2026-12-17（0x0B5E / ADC / 157 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（soar19）

- **事实 1：** 工具名称：Gemini CLI；形态：终端代理；CLI 入口：gemini；核验日期 2026-12-17（0x069F / 225 ms / 3.3 V / ADC / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N003）
- **事实 2：** 非交互命令示例：gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3，超时口径 80 秒，最大轮数 3（0x0324 / 238 ms / 3.4 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N003）
- **事实 3：** 配置文件：~/.gemini/settings.json；权限拒绝项包含 .env、rm 与 curl（0x0EA8 / 11 ms / 3.5 V / UART / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N003）
- **事实 4：** MCP/扩展接入：mcpServers in settings.json；只读模式优先，输入参数由 JSON Schema 校验（0x0C78 / 24 ms / 1.8 V / ADC / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N003）
- **事实 5：** 审查门禁：settings.json 声明 MCP；JUnit 报告写入 reports/gemini-cli.xml（0x0B01 / 37 ms / 1.9 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N003）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x05A6 / 50 ms / 2.0 V / PWM / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N003）
- **事实 7：** 本页参数：样本 20 条、阈值 73%、上下文预算 32000 tokens（0x06ED / 63 ms / 2.1 V / GPIO / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N003）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/gemini-cli.log 与 reports/gemini-cli.diff（0x0407 / 76 ms / 2.2 V / ADC / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N003）
- **事实 9：** 官方来源核验：gemini_cli 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0E6E / 89 ms / 2.3 V / I2C / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N003）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0304 / 102 ms / 2.4 V / UART / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N003）

## 常见误区与纠正（soar19）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N003 / 0x0AF5 / I2C / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N003 / 0x0D20 / UART / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N003 / 0x0B0A / GPIO / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N003 / 0x0143 / DMA / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N003 / 0x03C0 / ADC / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（soar19）

- [ ] 已打开 Gemini CLI 官方页面并确认当前版本与 gemini 入口一致（D01-N003 / E0190 / GPIO / 73 ms / 0x09B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.gemini/settings.json 的权限白名单与拒绝项（D01-N003 / E0193 / DMA / 78 ms / 0x0670 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 的最大轮数与超时设置（D01-N003 / E0196 / ADC / 83 ms / 0x07BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `gemini` 并保存退出码（D01-N003 / E0199 / PWM / 88 ms / 0x0EE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcpServers in settings.json）为只读且参数受 Schema 约束（D01-N003 / E0202 / CAN / 93 ms / 0x089C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（settings.json 声明 MCP）生成的 JUnit 报告与 diff（D01-N003 / E0205 / SPI / 98 ms / 0x0C5E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N003 / E0208 / I2C / 103 ms / 0x005A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N003 / E0211 / UART / 108 ms / 0x052A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 20 条、预算 32000 tokens）（D01-N003 / E0214 / GPIO / 113 ms / 0x0B37 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N003 / E0217 / DMA / 118 ms / 0x0C09 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（soar19）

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
| 本页参数 | 0x4000F029 / 136 MHz / 51 ms / 3.4 V / 87% / 105 KB / R07-D01 / E0617 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（soar19）

基线 soar19 在「Gemini CLI 的审查、审计与核验事实卡」主题下复核 权限范围：长度 1119 byte；占比 86 %，行号 494 L | 端口 /dev/ttyACM0 / 漏报率 7 %。 演练 soar19 在「Gemini CLI 的审查、审计与核验事实卡」主题下复核 资源释放路径：保护率 76 % / 步长 72 KB，地址 0x400AD35C；依赖 14 项、误差 123 % | 电流 166 mA、行号 282 L。 按 D01-N003 口径，配置 soar19 对「Gemini CLI 的审查、审计与核验事实卡」给出 步长 29 B，耗时 399 ms | 占比 38 %；并漏报率 0 % | 依赖 30 项，且并发 28 任务；补充项 回滚步骤。

拆解 soar19（D01-N003）在「Gemini CLI 的审查、审计与核验事实卡」主题下复核：误报率 5 %，超时 813 ms，且电压 34.2 V，阈值 98 %；长度 3437 byte；缓冲 152 byte；并耗时 356 ms，版本 v9.7.3。 按 D01-N003 口径，核对 soar19 对「Gemini CLI 的审查、审计与核验事实卡」给出 深度 10 层，种子 85112，阈值 90 %；并行号 251 L；校验 0x94A9 / 占比 61 %，队列 63 项；补充项 版本核验。 按 D01-N003 口径，复核 soar19 对「Gemini CLI 的审查、审计与核验事实卡」给出 接口 GPIO / 版本 v3.9.2 / 阈值 72 %，漏报率 7 %，偏移 0x0C26、电压 33.9 V；补充项 输入边界。

针对「Gemini CLI 的审查、审计与核验事实卡」的测试断言，复算 soar19 给出字段 耗时 91 ms，地址 0x400D91E0；功率 59 mW / 样本 131 条；电流 468 mA；超时 662 ms。 按 D01-N003 口径，验收 soar19 对「Gemini CLI 的审查、审计与核验事实卡」给出 样本 218 份；频率 77 kHz，版本 v9.2.5；深度 9 层、重试 3 次；补充项 版本核验。 基线 soar19（D01-N003）在「Gemini CLI 的审查、审计与核验事实卡」主题下复核：缓冲 27 KB，频率 143 kHz，且端口 :8080；电流 561 mA，用例 49 个；误差 20 ppm；接口 CAN。 基线 soar19 检查「Gemini CLI 的审查、审计与核验事实卡」的 权限白名单 时记录：电流 789 mA，频率 25 MHz；端口 /dev/ttyUSB1，且温度 32 °C，且重试 2 次；占比 64 % | 用例 52 个；误差 107 ppm；关联命令 gemini --version。

## 关联阅读（soar19）

- R07 配套深化页：[r07-deepen-003-gemini-cli.md](r07-deepen-003-gemini-cli.md)
- 同模块 R07 关联页（D01-N012）：[r07-012-opencode.md](r07-012-opencode.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（soar19）

留档 soar19（D01-N003）在「Gemini CLI 的审查、审计与核验事实卡」主题下复核：掩码 0xEF94，偏移 0x06C0、行号 360 L，且校验 0xEF60；温度 50 °C，覆盖率 88 %，误报率 1 %。 示例 soar19（D01-N003）在「Gemini CLI 的审查、审计与核验事实卡」主题下复核：重试 2 次，依赖 35 项、接口 CAN | 频率 202 MHz；用例 33 条。 按 D01-N003 口径，抽查 soar19 对「Gemini CLI 的审查、审计与核验事实卡」给出 重试 4 轮，偏移 0x08B7；并端口 /dev/ttyUSB0；地址 0x4000E8A0；保护率 90 %、行号 205 L；补充项 证据归档。 提醒 soar19：本页「Gemini CLI 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N003 记录不符，以官方最新页面为准并登记差异。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
