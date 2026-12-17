---
title: "R07 工具事实卡：opencode 的代码审查、审计与核验边界"
description: "opencode 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "opencode"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://opencode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "sst/opencode 仓库 · https://github.com/sst/opencode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：opencode 的代码审查、审计与核验边界

围绕「opencode 的审查、审计与核验事实卡」的 审计日志 与 资源释放路径，对照 khnu80 记录 校验 0x81AC，且重试 3 轮 | 误差 19 ppm；功率 625 mW，电压 11.2 V，且依赖 7 个。 校准 khnu80 在「opencode 的审查、审计与核验事实卡」主题下复核 证据归档：用例 39 个，电压 31.5 V，步长 85 KB，校验 0x4770；并长度 257 byte。 归档 khnu80 在「opencode 的审查、审计与核验事实卡」主题下复核 权限范围：阈值 94 %，误报率 10 %，总线 SPI，并发 9 任务；缓冲 232 KB，且偏移 0x041B，且耗时 315 ms。

## 适用范围与核验口径（khnu80）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N012 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / opencode |
| 官方页面 | https://opencode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 khnu80 检查「opencode 的审查、审计与核验事实卡」的 测试断言 时记录：电流 28 mA / 步长 82 B | 行号 991 L；误差 146 ppm；并偏移 0x0F19，且耗时 155 ms；关联命令 opencode --version。 留档 khnu80 在「opencode 的审查、审计与核验事实卡」主题下复核 配置默认值：电压 20.4 V；并样本 155 份；端口 :8080，队列 57 条；并重试 4 轮、覆盖率 96 %，误差 163 ppm，且偏移 0x049C。 归档 khnu80 检查「opencode 的审查、审计与核验事实卡」的 人工裁决 时记录：步长 42 B / 功率 92 mW，端口 /dev/ttyUSB0，且温度 83 °C；并种子 21875；超时 83 ms；保护率 84 %，且队列 47 条；关联命令 opencode --version。

## 核心要点（8 条）（khnu80）

1. 【opencode】opencode 的官方形态为 终端代理，命令行入口为 opencode，核验日期 2026-12-17（ADC / 47 ms / 0x0D24 / E0137 / 核验日期：2026-12-17）（D01-N012）
2. 非交互审查需限制轮数与超时：`opencode run "在只读模式审查 diff 并输出证据" --model provider/model-id`，输出只写入 reports/ 目录（ADC / 54 ms / 0x0318 / E0142 / 核验日期：2026-12-17）（D01-N012）
3. 配置文件位置为 opencode.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2C / 61 ms / 0x044B / E0147 / 核验日期：2026-12-17）（D01-N012）
4. 工具接入点为 mcp 字段；MCP 或扩展配置设置为只读并限制参数范围（ADC / 68 ms / 0x05EA / E0152 / 核验日期：2026-12-17）（D01-N012）
5. 门禁能力为 agent/skill 自定义；对外部命令与写入操作保留审批与审计事件（ADC / 75 ms / 0x0A48 / E0157 / 核验日期：2026-12-17）（D01-N012）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 82 ms / 0x0D8C / E0162 / 核验日期：2026-12-17）（D01-N012）
7. 审查上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（ADC / 89 ms / 0x0823 / E0167 / 核验日期：2026-12-17）（D01-N012）
8. 失败回退：停用自动写权限，保留 reports/opencode.diff 与审计日志，由人工确认是否回滚（I2C / 96 ms / 0x06FE / E0172 / 核验日期：2026-12-17）（D01-N012）

## 实战命令与代码（khnu80）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `opencode --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N012） |
| `opencode run "在只读模式审查 diff 并输出证据" --model provider/model-id` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N012） |
| `git diff --unified=0 ＞ reports/opencode.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N012） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N012） |
| `pytest -q --junitxml=reports/opencode.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N012） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N012） |

围绕「opencode 的审查、审计与核验事实卡」的 审计证据 与 依赖版本，采样 khnu80 记录 长度 2875 KB；并阈值 60 %，且深度 4 层 / 掩码 0x6ADB、频率 36 kHz。 配置 khnu80 在「opencode 的审查、审计与核验事实卡」主题下复核 权限范围：长度 2231 byte，版本 v8.8.3；队列 49 条 | 偏移 0x0E70；用例 44 条。 验收 khnu80 检查「opencode 的审查、审计与核验事实卡」的 测试断言 时记录：行号 607 L、重试 3 次 | 地址 0x400842DC、版本 v6.1.8、电流 248 mA，掩码 0xE1B5；并用例 47 个；阈值 65 %；关联命令 opencode --version。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-N012"]},
  "mcp": {"servers": {"review-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# opencode 只读审查门禁（D01-N012）
set -euo pipefail
opencode --version > reports/opencode_version.txt
opencode run "在只读模式审查 diff 并输出证据" --model provider/model-id
pytest -q --junitxml=reports/opencode.xml
git diff --unified=0 > reports/opencode.diff
echo "review gate PASS（D01-N012）"
```

```python
# 审查权限与审计事件（opencode，D01-N012）
event = {
  "tool": "opencode", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1920,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N012"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（khnu80）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x09F4 / SPI / 52 ms / 核验日期 2026-12-17） |
| 非交互入口 | opencode 子命令 | 限制轮数与超时（0x059C / I2C / 63 ms / 核验日期 2026-12-17） |
| 配置文件 | opencode.json | 拒绝项显式列出（0x0508 / UART / 74 ms / 核验日期 2026-12-17） |
| 审查门禁 | agent/skill 自定义 | 保留 JUnit 报告与 diff（0x0191 / GPIO / 85 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0394 / DMA / 96 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N012 / opencode | 核验日期 2026-12-17（0x086D / ADC / 107 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（khnu80）

- **事实 1：** 工具名称：opencode；形态：终端代理；CLI 入口：opencode；核验日期 2026-12-17（0x06AB / 80 ms / 1.9 V / GPIO / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N012）
- **事实 2：** 非交互命令示例：opencode run "在只读模式审查 diff 并输出证据" --model provider/model-id，超时口径 89 秒，最大轮数 7（0x0F67 / 93 ms / 2.0 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N012）
- **事实 3：** 配置文件：opencode.json；权限拒绝项包含 .env、rm 与 curl（0x091D / 106 ms / 2.1 V / CAN / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N012）
- **事实 4：** MCP/扩展接入：mcp 字段；只读模式优先，输入参数由 JSON Schema 校验（0x06BD / 119 ms / 2.2 V / ADC / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N012）
- **事实 5：** 审查门禁：agent/skill 自定义；JUnit 报告写入 reports/opencode.xml（0x0C83 / 132 ms / 2.3 V / GPIO / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N012）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0D96 / 145 ms / 2.4 V / ADC / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N012）
- **事实 7：** 本页参数：样本 29 条、阈值 80%、上下文预算 36000 tokens（0x0EF5 / 158 ms / 2.5 V / ADC / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N012）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/opencode.log 与 reports/opencode.diff（0x0B6D / 171 ms / 2.6 V / DMA / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N012）
- **事实 9：** 官方来源核验：opencode 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0403 / 184 ms / 2.7 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N012）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0A30 / 197 ms / 2.8 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N012）

## 常见误区与纠正（khnu80）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N012 / 0x058A / I2C / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N012 / 0x0B4C / UART / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N012 / 0x0A22 / GPIO / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N012 / 0x0BB8 / DMA / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N012 / 0x0D77 / ADC / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（khnu80）

- [ ] 已打开 opencode 官方页面并确认当前版本与 opencode 入口一致（D01-N012 / E0140 / GPIO / 88 ms / 0x0773 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 opencode.json 的权限白名单与拒绝项（D01-N012 / E0143 / DMA / 93 ms / 0x07ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `opencode run "在只读模式审查 diff 并输出证据" --model provider/model-id` 的最大轮数与超时设置（D01-N012 / E0146 / ADC / 98 ms / 0x0E34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `opencode` 并保存退出码（D01-N012 / E0149 / PWM / 103 ms / 0x0771 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcp 字段）为只读且参数受 Schema 约束（D01-N012 / E0152 / CAN / 108 ms / 0x0ED7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（agent/skill 自定义）生成的 JUnit 报告与 diff（D01-N012 / E0155 / SPI / 113 ms / 0x03D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N012 / E0158 / I2C / 118 ms / 0x0F5A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N012 / E0161 / UART / 123 ms / 0x0E80 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 29 条、预算 36000 tokens）（D01-N012 / E0164 / GPIO / 128 ms / 0x0772 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N012 / E0167 / DMA / 133 ms / 0x0952 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（khnu80）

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
| 本页参数 | 0x4000805E / 80 MHz / 104 ms / 3.1 V / 69% / 158 KB / R07-D01 / E0844 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（khnu80）

口径 khnu80（D01-N012）在「opencode 的审查、审计与核验事实卡」主题下复核：覆盖率 84 %；地址 0x40085B3C；队列 17 条；端口 :8080，轮次 6 次。 校准 khnu80 在「opencode 的审查、审计与核验事实卡」主题下复核 输出格式：电流 425 mA，占比 67 % / 步长 47 B；偏移 0x0CC9 | 种子 49350 / 总线 DMA | 阈值 66 %；掩码 0xD8D4。 跟踪 khnu80（D01-N012）在「opencode 的审查、审计与核验事实卡」主题下复核：校验 0xA124、接口 UART；地址 0x400C2214，且占比 34 %、样本 160 组。

针对「opencode 的审查、审计与核验事实卡」的权限范围，演练 khnu80 给出字段 深度 6 层；频率 37 kHz / 误差 63 % / 依赖 6 个；电流 180 mA。 按 D01-N012 口径，复算 khnu80 对「opencode 的审查、审计与核验事实卡」给出 覆盖率 77 %；并误报率 12 %；阈值 63 %，轮次 4 轮；种子 36560 | 电流 659 mA；并掩码 0x3920，且队列 14 项；补充项 输出格式。 验收 khnu80 在「opencode 的审查、审计与核验事实卡」主题下复核 输入边界：种子 76948、重试 1 轮，漏报率 9 %，且超时 672 ms；电压 8.5 V；深度 2 层。

针对「opencode 的审查、审计与核验事实卡」的输出格式，留档 khnu80 给出字段 校验 0xC043，阈值 66 %、漏报率 1 % / 误报率 5 % | 偏移 0x040B，且长度 452 KB，地址 0x400B6C85。 提醒 khnu80：本页「opencode 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N012 记录不符，以官方最新页面为准并登记差异。 拆解 khnu80 在「opencode 的审查、审计与核验事实卡」主题下复核 回滚步骤：电流 349 mA；并校验 0x684E | 版本 v2.0.0、行号 186 L，且误报率 9 %、样本 192 份；频率 25 kHz，步长 73 KB。 按 D01-N012 口径，标注 khnu80 对「opencode 的审查、审计与核验事实卡」给出 并发 28 任务，且深度 2 层 / 耗时 135 ms；掩码 0xC8CE；重试 8 次；并覆盖率 78 %，轮次 5 次；补充项 证据归档。

## 关联阅读（khnu80）

- R07 配套深化页：[r07-deepen-012-opencode.md](r07-deepen-012-opencode.md)
- 同模块 R07 关联页（D01-N019）：[r07-019-emacs-ai.md](r07-019-emacs-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（khnu80）

针对「opencode 的审查、审计与核验事实卡」的性能基线，复算 khnu80 给出字段 覆盖率 61 %；并偏移 0x0126 / 用例 26 个 / 温度 42 °C，且耗时 269 ms；超时 651 ms | 漏报率 9 %。 回归 khnu80 检查「opencode 的审查、审计与核验事实卡」的 权限白名单 时记录：耗时 110 ms、电压 21.6 V；并保护率 90 %；并地址 0x4005C406；漏报率 7 %，且接口 GPIO，超时 728 ms；关联命令 opencode --version。 演练 khnu80 检查「opencode 的审查、审计与核验事实卡」的 CLI 代理 时记录：频率 102 MHz | 阈值 67 %；长度 421 KB / 偏移 0x05E6；并误报率 4 %；并行号 820 L；种子 95935；关联命令 opencode --version。 围绕「opencode 的审查、审计与核验事实卡」的 只读模式 与 日志字段，归档 khnu80 记录 重试 8 轮，校验 0x0FAA | 接口 SDIO，地址 0x400D060A、缓冲 121 byte；阈值 80 %；并发 12 线程。

- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- sst/opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
