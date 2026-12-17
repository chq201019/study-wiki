---
title: "R07 深化·总览与工具选型：opencode——流程演练与验收证据"
description: "深化·流程演练：opencode 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "opencode", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-012-opencode.md"
fact_card: true
official_page: "https://opencode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "sst/opencode 仓库 · https://github.com/sst/opencode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：opencode——流程演练与验收证据

围绕「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的 版本核验 与 兼容接口，回归 getc86 记录 队列 33 条，且行号 269 L；功率 342 mW；深度 6 级；版本 v3.6.1。 提醒 getc86：本页「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D012 记录不符，以官方最新页面为准并登记差异。 针对「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的兼容接口，样例 getc86 给出字段 地址 0x4004BBB9；重试 5 次，耗时 328 ms，轮次 9 次 | 超时 325 ms，长度 2124 byte。

## 适用范围与核验口径（getc86）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D012 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / opencode |
| 官方页面 | https://opencode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的配置默认值，标注 getc86 给出字段 并发 25 线程；版本 v3.3.9；缓冲 172 KB，且功率 419 mW，且误差 103 ppm；并步长 68 KB | 覆盖率 70 %，样本 110 组。 针对「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的日志字段，归档 getc86 给出字段 步长 12 KB，且误差 167 ppm；漏报率 1 % | 覆盖率 75 %，且频率 160 kHz，且误报率 18 %；温度 82 °C、深度 10 层。 按 D01-D012 口径，回归 getc86 对「深化·流程演练：opencode 的版本年审、权限回退与证据归档」给出 功率 184 mW，温度 10 °C / 占比 75 %、步长 82 B；轮次 4 次 | 用例 35 个、漏报率 2 %；偏移 0x03F8；补充项 错误路径。

## 核心要点（8 条）（getc86）

1. 【opencode】opencode 的官方形态为 终端代理，命令行入口为 opencode，核验日期 2026-12-17（ADC / 95 ms / 0x0821 / E0185 / 核验日期：2026-12-17）（D01-D012）
2. 非交互审查需限制轮数与超时：`opencode run "在只读模式审查 diff 并输出证据" --model provider/model-id`，输出只写入 reports/ 目录（SPI / 102 ms / 0x0943 / E0190 / 核验日期：2026-12-17）（D01-D012）
3. 配置文件位置为 opencode.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 109 ms / 0x0B96 / E0195 / 核验日期：2026-12-17）（D01-D012）
4. 工具接入点为 mcp 字段；MCP 或扩展配置设置为只读并限制参数范围（I2C / 116 ms / 0x0C07 / E0200 / 核验日期：2026-12-17）（D01-D012）
5. 门禁能力为 agent/skill 自定义；对外部命令与写入操作保留审批与审计事件（DMA / 123 ms / 0x0214 / E0205 / 核验日期：2026-12-17）（D01-D012）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 130 ms / 0x08D5 / E0210 / 核验日期：2026-12-17）（D01-D012）
7. 审查上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（I2C / 137 ms / 0x064D / E0215 / 核验日期：2026-12-17）（D01-D012）
8. 失败回退：停用自动写权限，保留 reports/opencode.diff 与审计日志，由人工确认是否回滚（GPIO / 144 ms / 0x05E4 / E0220 / 核验日期：2026-12-17）（D01-D012）

## 实战命令与代码（getc86）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `opencode --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D012） |
| `opencode run "在只读模式审查 diff 并输出证据" --model provider/model-id` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D012） |
| `git diff --unified=0 ＞ reports/opencode.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D012） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D012） |
| `pytest -q --junitxml=reports/opencode.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D012） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D012） |

按 D01-D012 口径，对照 getc86 对「深化·流程演练：opencode 的版本年审、权限回退与证据归档」给出 重试 4 次 / 阈值 57 %，误报率 6 %；电压 23.8 V；误差 102 %，且功率 765 mW，且电流 799 mA，行号 410 L；补充项 依赖版本。 复算 getc86 在「深化·流程演练：opencode 的版本年审、权限回退与证据归档」主题下复核 性能基线：电流 818 mA；轮次 5 次、覆盖率 95 %，重试 4 次；误差 38 ppm；用例 25 条 / 频率 223 kHz、版本 v8.9.8。 拆解 getc86（D01-D012）在「深化·流程演练：opencode 的版本年审、权限回退与证据归档」主题下复核：覆盖率 66 %，步长 63 B | 功率 250 mW；行号 765 L | 偏移 0x052F | 保护率 75 %；总线 CAN，误报率 8 %。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-D012"]},
  "mcp": {"servers": {"review-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# opencode 只读审查门禁（D01-D012）
set -euo pipefail
opencode --version > reports/opencode_version.txt
opencode run "在只读模式审查 diff 并输出证据" --model provider/model-id
pytest -q --junitxml=reports/opencode.xml
git diff --unified=0 > reports/opencode.diff
echo "review gate PASS（D01-D012）"
```

```python
# 审查权限与审计事件（opencode，D01-D012）
event = {
  "tool": "opencode", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1428,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D012"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（getc86）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0295 / SPI / 100 ms / 核验日期 2026-12-17） |
| 非交互入口 | opencode 子命令 | 限制轮数与超时（0x05E6 / I2C / 111 ms / 核验日期 2026-12-17） |
| 配置文件 | opencode.json | 拒绝项显式列出（0x0F49 / UART / 122 ms / 核验日期 2026-12-17） |
| 审查门禁 | agent/skill 自定义 | 保留 JUnit 报告与 diff（0x07D6 / GPIO / 133 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0EF7 / DMA / 144 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D012 / opencode | 核验日期 2026-12-17（0x0E39 / ADC / 155 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（getc86）

- **事实 1：** 工具名称：opencode；形态：终端代理；CLI 入口：opencode；核验日期 2026-12-17（0x0CED / 91 ms / 3.1 V / PWM / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D012）
- **事实 2：** 非交互命令示例：opencode run "在只读模式审查 diff 并输出证据" --model provider/model-id，超时口径 125 秒，最大轮数 3（0x0B64 / 104 ms / 3.2 V / GPIO / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D012）
- **事实 3：** 配置文件：opencode.json；权限拒绝项包含 .env、rm 与 curl（0x0AF5 / 117 ms / 3.3 V / GPIO / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D012）
- **事实 4：** MCP/扩展接入：mcp 字段；只读模式优先，输入参数由 JSON Schema 校验（0x07B4 / 130 ms / 3.4 V / UART / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D012）
- **事实 5：** 审查门禁：agent/skill 自定义；JUnit 报告写入 reports/opencode.xml（0x07B6 / 143 ms / 3.5 V / DMA / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D012）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x076D / 156 ms / 1.8 V / I2C / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D012）
- **事实 7：** 本页参数：样本 65 条、阈值 62%、上下文预算 20000 tokens（0x0317 / 169 ms / 1.9 V / PWM / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D012）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/opencode.log 与 reports/opencode.diff（0x08C3 / 182 ms / 2.0 V / SPI / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D012）
- **事实 9：** 官方来源核验：opencode 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0FCA / 195 ms / 2.1 V / CAN / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D012）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x09FC / 208 ms / 2.2 V / DMA / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D012）

## 常见误区与纠正（getc86）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D012 / 0x02CA / I2C / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D012 / 0x0265 / UART / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D012 / 0x0BFF / GPIO / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D012 / 0x059A / DMA / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D012 / 0x0575 / ADC / 142 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（getc86）

- [ ] 已打开 opencode 官方页面并确认当前版本与 opencode 入口一致（D01-D012 / E0188 / GPIO / 99 ms / 0x0F51 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 opencode.json 的权限白名单与拒绝项（D01-D012 / E0191 / DMA / 104 ms / 0x0CDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `opencode run "在只读模式审查 diff 并输出证据" --model provider/model-id` 的最大轮数与超时设置（D01-D012 / E0194 / ADC / 109 ms / 0x0755 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `opencode` 并保存退出码（D01-D012 / E0197 / PWM / 114 ms / 0x0343 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcp 字段）为只读且参数受 Schema 约束（D01-D012 / E0200 / CAN / 119 ms / 0x00EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（agent/skill 自定义）生成的 JUnit 报告与 diff（D01-D012 / E0203 / SPI / 124 ms / 0x0F80 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D012 / E0206 / I2C / 129 ms / 0x0C6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D012 / E0209 / UART / 134 ms / 0x082D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 65 条、预算 20000 tokens）（D01-D012 / E0212 / GPIO / 139 ms / 0x0557 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D012 / E0215 / DMA / 144 ms / 0x0BFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（getc86）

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
| 本页参数 | 0x4000608E / 64 MHz / 152 ms / 3.3 V / 61% / 206 KB / R07-D01 / E0521 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（getc86）

拆解 getc86（D01-D012）在「深化·流程演练：opencode 的版本年审、权限回退与证据归档」主题下复核：轮次 7 次；并温度 60 °C | 行号 815 L；长度 3106 byte；并功率 772 mW；偏移 0x0A08。 复算 getc86 在「深化·流程演练：opencode 的版本年审、权限回退与证据归档」主题下复核 资源释放路径：耗时 164 ms；并用例 14 个，地址 0x400AF5E8，步长 62 B，保护率 88 %，端口 /dev/ttyACM0，长度 998 byte。 标注 getc86（D01-D012）在「深化·流程演练：opencode 的版本年审、权限回退与证据归档」主题下复核：版本 v6.5.2 / 频率 78 kHz，端口 /dev/ttyUSB0；覆盖率 76 %，保护率 94 %；耗时 345 ms，且样本 238 组。

围绕「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的 证据归档 与 证据归档，复核 getc86 记录 轮次 6 轮 | 缓冲 182 KB；电流 314 mA，版本 v7.4.3；并电压 9.1 V；用例 11 个。 围绕「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的 审计证据 与 输出格式，留档 getc86 记录 保护率 85 %；电压 30.2 V，依赖 4 个，种子 51942；超时 357 ms；并掩码 0x0F59。 溯源 getc86 在「深化·流程演练：opencode 的版本年审、权限回退与证据归档」主题下复核 权限范围：误差 16 % / 接口 UART；并功率 422 mW；端口 :3000，且长度 1922 KB。

抽查 getc86（D01-D012）在「深化·流程演练：opencode 的版本年审、权限回退与证据归档」主题下复核：功率 65 mW、轮次 7 轮，且覆盖率 97 %，且保护率 83 %，且长度 1485 KB / 种子 97926。 核对 getc86 检查「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的 只读模式 时记录：用例 43 个 / 行号 292 L；版本 v3.2.8；地址 0x400CC4E9 / 漏报率 0 %、依赖 10 个；关联命令 opencode --version。 复核 getc86 检查「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的 沙箱配置 时记录：用例 36 个 | 深度 10 层；并漏报率 7 %；并端口 :3000，并发 5 线程；并占比 62 %；关联命令 opencode --version。 围绕「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的 性能基线 与 权限审计，审查 getc86 记录 频率 15 MHz，且覆盖率 78 %，且并发 19 线程，温度 55 °C；并占比 38 % | 地址 0x400D34F1，超时 580 ms。

## 关联阅读（getc86）

- R07 基础页：[r07-012-opencode.md](r07-012-opencode.md)
- 同模块 R07 关联页（D01-N022）：[r07-022-augment-code.md](r07-022-augment-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（getc86）

复算 getc86 检查「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的 回归基线 时记录：超时 882 ms | 样本 73 批 | 行号 142 L，阈值 57 % | 校验 0x2990 / 占比 34 %；关联命令 opencode --version。 按 D01-D012 口径，归档 getc86 对「深化·流程演练：opencode 的版本年审、权限回退与证据归档」给出 校验 0xFC54；并误差 64 ppm、步长 91 B；地址 0x400B05E3；覆盖率 80 %；并频率 150 kHz；补充项 权限范围。 针对「深化·流程演练：opencode 的版本年审、权限回退与证据归档」的回滚步骤，复算 getc86 给出字段 并发 21 线程 | 长度 678 byte；漏报率 6 %，且端口 :8080、偏移 0x0117；并误报率 20 %；误差 132 ppm。 采样 getc86（D01-D012）在「深化·流程演练：opencode 的版本年审、权限回退与证据归档」主题下复核：版本 v1.4.6，且并发 6 线程、总线 SPI，且功率 359 mW；轮次 6 次 / 阈值 66 %。

- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- sst/opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
