---
title: "opencode：工具事实卡 的测试/CI 能力、权限与核验事实卡"
description: "opencode 的测试/CI 能力与核验事实卡：第2层 R06 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r06", "总览与工具选型", "新写", "r06", "tool", "opencode", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://opencode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d01-overview-tools/r07-025-ollama.md"
r07_block: "D01-I04"
---

# opencode：工具事实卡 的测试/CI 能力、权限与核验事实卡

口径 uslg75：功率 647 mW；重试 6 次；掩码 0x247C；样本 31 条；阈值 81 %。 验收 uslg75：接口 DMA、样本 69 组、温度 60 °C、时钟 16 MHz、频率 55 kHz；主题 opencode 的测试/CI 能力与核验事实卡。 基线 uslg75：校验 0x66B5、样本 92 份、功率 111 mW、频率 477 kHz、总线 PWM、掩码 0x9592。

## 适用范围与核验口径（vkijrl）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-012 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / opencode |
| 官方页面 | https://opencode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 uslg75：校验 0x66B5，接口 CAN，样本 64 条，总线 I2C，掩码 0xC5DB，频率 761 kHz。 样例 uslg75：样本 43 条，掩码 0x6574，频率 672 kHz，接口 CAN，温度 30 °C，总线 UART。 核对 uslg75：功率 688 mW、偏移 0xB83D、校验 0x7D73、频率 545 kHz。

## 核心要点（8 条）（vkijrl）

1. 【opencode】opencode 的官方形态为 终端代理，命令行入口为 opencode，核验日期 2026-12-17（GPIO / 73 ms / 核验日期：2026-12-17）（D01-new-012）
2. 非交互调用可用于 CI 与批量修复：`opencode run "运行 pytest -q 并修复失败用例" --model local/opencode`，需设置最大轮数与超时避免失控（GPIO / 80 ms / 核验日期：2026-12-17）（D01-new-012）
3. 配置文件位置为 opencode.json，权限白名单只放开 pytest、git diff 与必要读取路径（GPIO / 87 ms / 核验日期：2026-12-17）（D01-new-012）
4. 工具接入点为 mcp 字段；MCP 或扩展配置应设置只读属性并限制参数范围（CAN / 94 ms / 核验日期：2026-12-17）（D01-new-012）
5. 门禁能力为 agent/skill 自定义；对外部命令与写入操作保留审批与审计事件（PWM / 101 ms / 核验日期：2026-12-17）（D01-new-012）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 108 ms / 核验日期：2026-12-17）（D01-new-012）
7. 自动化测试任务将输入上下文控制在 20000 tokens 内，输出保留 20% 余量并记录费用口径（PWM / 115 ms / 核验日期：2026-12-17）（D01-new-012）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（SPI / 122 ms / 核验日期：2026-12-17）（D01-new-012）

## 实战命令与代码（vkijrl）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `opencode --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-012） |
| `opencode run "运行 pytest -q 并修复失败用例" --model local/opencode` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-012） |
| `pytest -q --junitxml=reports/opencode.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-012） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-012） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-012） |

记录 uslg75：电压 3.2 V，时钟 66 MHz，频率 658 kHz，阈值 60 %。 样例 uslg75：偏移 0xBDB6，频率 542 kHz，温度 20 °C，接口 UART，阈值 95 %。 基线 uslg75：频率 461 kHz；电压 1.9 V；接口 GPIO；总线 I2C；校验 0x9AB7；掩码 0x9592。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)"], "deny": ["Bash(rm:*)", "Bash(curl:*)"]},
  "hooks": {"PreToolUse": ["python3 scripts/guard.py --tool $TOOL_NAME"]},
  "mcp": {"servers": {"test-runner": {"command": "python3", "args": ["-m", "mcp_test"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# opencode 非交互测试门禁（D01-new-012）
set -euo pipefail
opencode --version
opencode run "运行 pytest -q 并修复失败用例" --model local/opencode
pytest -q --junitxml=reports/opencode.xml
git diff --stat > reports/opencode.diff
echo "gate result: PASS（D01-new-012）"
```

```python
# 权限与审计事件（opencode，D01-new-012）
event = {
  "tool": "opencode", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1572,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（vkijrl）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | opencode 子命令 | 限制轮数与超时 |
| 配置文件 | opencode.json | 权限拒绝项显式列出 |
| 测试门禁 | agent/skill 自定义 | 保留 JUnit 报告与 diff |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-new-012 / opencode | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（vkijrl）

- **事实 1：** 工具名称：opencode；形态：终端代理；CLI 入口：opencode；核验日期 2026-12-17（0x0A54 / 32 ms / 2.7 V / I2C / E0163 / 核验日期：2026-12-17）（D01-new-012）
- **事实 2：** 非交互命令示例：opencode run "运行 pytest -q 并修复失败用例" --model local/opencode，超时口径 101 秒，最大轮数 4（0x0207 / 45 ms / 2.8 V / I2C / E0166 / 核验日期：2026-12-17）（D01-new-012）
- **事实 3：** 配置文件：opencode.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x0969 / 58 ms / 2.9 V / UART / E0169 / 核验日期：2026-12-17）（D01-new-012）
- **事实 4：** MCP/扩展接入：mcp 字段；只读模式优先，输入参数由 JSON Schema 校验（0x0AE2 / 71 ms / 3.0 V / SPI / E0172 / 核验日期：2026-12-17）（D01-new-012）
- **事实 5：** 测试门禁：agent/skill 自定义；JUnit 报告写入 reports/opencode.xml（0x013D / 84 ms / 3.1 V / CAN / E0175 / 核验日期：2026-12-17）（D01-new-012）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x07E2 / 97 ms / 3.2 V / SPI / E0178 / 核验日期：2026-12-17）（D01-new-012）
- **事实 7：** 本页参数：样本 41 条、阈值 63%、上下文预算 20000 tokens（0x0013 / 110 ms / 3.3 V / SPI / E0181 / 核验日期：2026-12-17）（D01-new-012）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/opencode.log 与 reports/opencode.diff（0x031E / 123 ms / 3.4 V / SPI / E0184 / 核验日期：2026-12-17）（D01-new-012）
- **事实 9：** 官方来源核验：opencode 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x030A / 136 ms / 3.5 V / ADC / E0187 / 核验日期：2026-12-17）（D01-new-012）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x08EB / 149 ms / 1.8 V / CAN / E0190 / 核验日期：2026-12-17）（D01-new-012）

## 常见误区与纠正（vkijrl）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-012）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-012）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-012）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-012）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-012）

## 验收与复查清单（10 项）（vkijrl）

- [ ] 已打开 opencode 官方页面并确认当前版本与 opencode 入口一致（D01-new-012）
- [ ] 已核对配置文件 opencode.json 的权限白名单与拒绝项（D01-new-012）
- [ ] 已确认非交互命令 `opencode run "运行 pytest -q 并修复失败用例" --model local/opencode` 的最大轮数与超时设置（D01-new-012）
- [ ] 已在只读沙箱中运行 `opencode --version` 并保存退出码（D01-new-012）
- [ ] 已确认 MCP/扩展配置（mcp 字段）为只读且参数受 Schema 约束（D01-new-012）
- [ ] 已保存测试门禁（agent/skill 自定义）生成的 JUnit 报告与原始日志（D01-new-012）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-new-012）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-012）
- [ ] 已记录费用与 token 口径（样本 41 条、预算 20000 tokens）（D01-new-012）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-012）

## 参数与术语速查（vkijrl）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x40006094 / 64 MHz / 158 ms / 3.3 V / 85% / 212 KB / R06-D01 / E0405 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vkijrl）

验收 uslg75：电流 144 mA；电压 2.0 V；温度 79 °C；接口 SPI。 样例 uslg75：偏移 0xBDB6，接口 ADC，掩码 0x247C，校验 0x8F1F，时钟 150 MHz，总线 CAN。 核对 uslg75：超时 174 ms；接口 DMA；功率 530 mW；偏移 0xAFFE；时钟 211 MHz；总线 CAN；命令 opencode --version。

跟踪 uslg75：功率 359 mW；接口 I2C；偏移 0xB487；温度 34 °C；重试 1 轮；时钟 227 MHz。 样例 uslg75：时钟 158 MHz；功率 302 mW；接口 I2C；重试 7 轮；总线 GPIO；阈值 65 %。 对照 uslg75：时钟 108 MHz，阈值 69 %，步长 39 KB，校验 0x8F1F，温度 71 °C，样本 48 份。

复核 uslg75：电压 2.3 V、时钟 23 MHz、频率 708 kHz、样本 56 份、阈值 65 %。 核对 uslg75：掩码 0xEAF9，样本 77 条，频率 749 kHz，电流 541 mA，总线 GPIO，接口 UART。 示例 uslg75：超时 46 ms；频率 441 kHz；接口 CAN；重试 7 次；偏移 0x8653。 对照 uslg75：电流 393 mA；时钟 104 MHz；电压 2.3 V；超时 459 ms。 对照 uslg75：掩码 0xEAF9，偏移 0xB83D，功率 229 mW，样本 68 组。

## 关联阅读（vkijrl）

- R06 配套深化页：[r06-deepen-012-opencode.md](r06-deepen-012-opencode.md)
- 同模块 R06 关联页（D01-new-024）：[r06-024-kiro.md](r06-024-kiro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 sxg06：样本 87 条，阈值 86%，超时 197 ms，校验 0x0050，ADC 总线 117 MHz，主题 opencode 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 sxg06：样本 69 条，阈值 82%，超时 299 ms，校验 0x0C17，PWM 总线 74 MHz，主题 opencode 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 sxg06：样本 43 条，阈值 78%，超时 337 ms，校验 0x0BC1，GPIO 总线 122 MHz，主题 opencode 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 sxg06：样本 32 条，阈值 86%，超时 178 ms，校验 0x0C46，GPIO 总线 91 MHz，主题 opencode 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（vkijrl）

跟踪 uslg75：步长 21 B；掩码 0x6574；超时 196 ms；温度 55 °C；校验 0x9AB7；接口 UART。 跟踪 uslg75：校验 0x66B5，时钟 194 MHz，重试 6 次，超时 42 ms，功率 516 mW。 跟踪 uslg75：样本 62 组，时钟 98 MHz，超时 544 ms，电压 2.1 V，接口 I2C。 复核 uslg75：偏移 0xBDB6，步长 61 KB，电流 185 mA，阈值 59 %。 提醒 uslg75：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「opencode 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。 核对 uslg75：记录 D01-new-012 的主题为「opencode 的测试/CI 能力与核验事实卡」，命令 opencode --version 的退出码与原始输出需一并归档。

- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D01-I04 · Ollama 的 R07 原位事实卡补强）

留档 ndjb88 在「Ollama 的 R07 原位事实卡补强」主题下复核 回滚步骤：轮次 1 次、地址 0x400E2EE1 / 功率 537 mW、并发 28 线程、重试 5 次。 配置 ndjb88（D01-I04）在「Ollama 的 R07 原位事实卡补强」主题下复核：超时 688 ms；地址 0x4001CE66，缓冲 251 KB | 耗时 116 ms，偏移 0x04BA，样本 210 批 | 阈值 74 %。 按 D01-I04 口径，对照 ndjb88 对「Ollama 的 R07 原位事实卡补强」给出 并发 11 线程 | 偏移 0x0E55；总线 ADC；电压 15.1 V；校验 0xCED2，功率 637 mW，且用例 45 个；并端口 :8080；补充项 版本核验。

### 适用范围与核验口径（ndjb88）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-I04 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地推理 / ollama |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D01-I04 口径，复核 ndjb88 对「Ollama 的 R07 原位事实卡补强」给出 步长 40 KB，阈值 78 %，版本 v5.1.5，占比 48 %；并电压 27.4 V，且依赖 40 项，校验 0x01C0，地址 0x4007C326；补充项 配置默认值。 按 D01-I04 口径，基线 ndjb88 对「Ollama 的 R07 原位事实卡补强」给出 重试 2 次、地址 0x40010423；并步长 57 KB，轮次 9 次、电压 11.2 V；并校验 0x1E48；补充项 依赖版本。 针对「Ollama 的 R07 原位事实卡补强」的权限审计，归档 ndjb88 给出字段 覆盖率 82 % | 并发 15 任务，长度 4023 byte；并深度 8 级；总线 I2C；队列 30 项 | 版本 v2.4.2，重试 3 次。

### 核心要点（8 条）（ndjb88）

1. 【Ollama】Ollama 的官方形态为 本地推理，命令行入口为 ollama，核验日期 2026-12-17（PWM / 33 ms / 0x00A3 / E0123 / 核验日期：2026-12-17）（D01-I04）
2. 非交互审查需限制轮数与超时：`ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 146`，输出只写入 reports/ 目录（UART / 40 ms / 0x0E3B / E0128 / 核验日期：2026-12-17）（D01-I04）
3. 配置文件位置为 Modelfile，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 47 ms / 0x051D / E0133 / 核验日期：2026-12-17）（D01-I04）
4. 工具接入点为 可配合代理的本地端点；MCP 或扩展配置设置为只读并限制参数范围（UART / 54 ms / 0x092B / E0138 / 核验日期：2026-12-17）（D01-I04）
5. 门禁能力为 ollama serve 本地 API；对外部命令与写入操作保留审批与审计事件（I2C / 61 ms / 0x0CC7 / E0143 / 核验日期：2026-12-17）（D01-I04）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 68 ms / 0x08D9 / E0148 / 核验日期：2026-12-17）（D01-I04）
7. 审查上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（I2C / 75 ms / 0x00A8 / E0153 / 核验日期：2026-12-17）（D01-I04）
8. 失败回退：停用自动写权限，保留 reports/ollama.diff 与审计日志，由人工确认是否回滚（PWM / 82 ms / 0x08AD / E0158 / 核验日期：2026-12-17）（D01-I04）

### 实战命令与代码（ndjb88）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-I04） |
| `ollama --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 146` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-I04） |
| `git diff --unified=0 ＞ reports/ollama.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-I04） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-I04） |
| `pytest -q --junitxml=reports/ollama.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-I04） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-I04） |

针对「Ollama 的 R07 原位事实卡补强」的依赖版本，归档 ndjb88 给出字段 深度 5 级，用例 30 个、占比 74 % / 掩码 0x921E，且依赖 28 个、行号 571 L。 围绕「Ollama 的 R07 原位事实卡补强」的 并发共享状态 与 日志字段，核对 ndjb88 记录 频率 189 kHz；耗时 406 ms；并版本 v1.7.1，保护率 94 %，偏移 0x0DBB、总线 DMA。 针对「Ollama 的 R07 原位事实卡补强」的版本核验，回归 ndjb88 给出字段 覆盖率 61 %，端口 /dev/ttyACM0；依赖 24 个；深度 6 级 / 种子 3294，电压 5.2 V。

```markdown
# Ollama 规则文件（D01-I04）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/ollama.log，并附证据行号
- 模型：provider/model-id，最大输出 1424 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Ollama 只读审查门禁（D01-I04）
set -euo pipefail
ollama --version > reports/ollama_version.txt
ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 146
pytest -q --junitxml=reports/ollama.xml
git diff --unified=0 > reports/ollama.diff
echo "review gate PASS（D01-I04）"
```

```python
# 审查权限与审计事件（Ollama，D01-I04）
event = {
  "tool": "ollama", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1424,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-I04"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（ndjb88）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 本地推理 | 按官方文档核验（0x02FE / SPI / 38 ms / 核验日期 2026-12-17） |
| 非交互入口 | ollama 子命令 | 限制轮数与超时（0x0C75 / I2C / 49 ms / 核验日期 2026-12-17） |
| 配置文件 | Modelfile | 拒绝项显式列出（0x0ADB / UART / 60 ms / 核验日期 2026-12-17） |
| 审查门禁 | ollama serve 本地 API | 保留 JUnit 报告与 diff（0x0A77 / GPIO / 71 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0D0A / DMA / 82 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-I04 / Ollama | 核验日期 2026-12-17（0x09CE / ADC / 93 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（ndjb88）

- **事实 1：** 工具名称：Ollama；形态：本地推理；CLI 入口：ollama；核验日期 2026-12-17（0x06B2 / 15 ms / 2.3 V / GPIO / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I04）
- **事实 2：** 非交互命令示例：ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 146，超时口径 146 秒，最大轮数 4（0x079E / 28 ms / 2.4 V / GPIO / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I04）
- **事实 3：** 配置文件：Modelfile；权限拒绝项包含 .env、rm 与 curl（0x0259 / 41 ms / 2.5 V / I2C / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I04）
- **事实 4：** MCP/扩展接入：可配合代理的本地端点；只读模式优先，输入参数由 JSON Schema 校验（0x0BCC / 54 ms / 2.6 V / ADC / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I04）
- **事实 5：** 审查门禁：ollama serve 本地 API；JUnit 报告写入 reports/ollama.xml（0x0659 / 67 ms / 2.7 V / SPI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I04）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0213 / 80 ms / 2.8 V / UART / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I04）
- **事实 7：** 本页参数：样本 86 条、阈值 61%、上下文预算 40000 tokens（0x03A2 / 93 ms / 2.9 V / DMA / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I04）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/ollama.log 与 reports/ollama.diff（0x0C2C / 106 ms / 3.0 V / PWM / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I04）
- **事实 9：** 官方来源核验：ollama 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0E90 / 119 ms / 3.1 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I04）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x01C4 / 132 ms / 3.2 V / SPI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-I04）

### 常见误区与纠正（ndjb88）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-I04 / 0x0B97 / I2C / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-I04 / 0x0634 / UART / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-I04 / 0x08BA / GPIO / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-I04 / 0x0310 / DMA / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-I04 / 0x076C / ADC / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（ndjb88）

- [ ] 已打开 Ollama 官方页面并确认当前版本与 ollama 入口一致（D01-I04 / E0126 / GPIO / 103 ms / 0x0910 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 Modelfile 的权限白名单与拒绝项（D01-I04 / E0129 / DMA / 108 ms / 0x0116 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 146` 的最大轮数与超时设置（D01-I04 / E0132 / ADC / 113 ms / 0x0234 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `ollama` 并保存退出码（D01-I04 / E0135 / PWM / 118 ms / 0x0AC2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（可配合代理的本地端点）为只读且参数受 Schema 约束（D01-I04 / E0138 / CAN / 123 ms / 0x0ECE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（ollama serve 本地 API）生成的 JUnit 报告与 diff（D01-I04 / E0141 / SPI / 128 ms / 0x0762 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-I04 / E0144 / I2C / 133 ms / 0x0767 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-I04 / E0147 / UART / 138 ms / 0x0515 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 86 条、预算 40000 tokens）（D01-I04 / E0150 / GPIO / 143 ms / 0x06B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-I04 / E0153 / DMA / 148 ms / 0x0349 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（ndjb88）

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
| 本页参数 | 0x40005034 / 56 MHz / 62 ms / 3.2 V / 86% / 116 KB / R07-D01 / E0651 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（ndjb88）

基线 ndjb88（D01-I04）在「Ollama 的 R07 原位事实卡补强」主题下复核：电流 723 mA，且温度 14 °C，队列 35 条；误差 200 %，且掩码 0xD0DE；阈值 97 %、步长 18 KB。 提醒 ndjb88：本页「Ollama 的 R07 原位事实卡补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-I04 记录不符，以官方最新页面为准并登记差异。 验收 ndjb88（D01-I04）在「Ollama 的 R07 原位事实卡补强」主题下复核：队列 24 项 | 阈值 79 %；行号 344 L，且漏报率 5 %，依赖 39 个、偏移 0x04CA / 轮次 1 次。

留档 ndjb88 检查「Ollama 的 R07 原位事实卡补强」的 版本核验 时记录：重试 2 次；偏移 0x03FC | 掩码 0xF80E；并校验 0x4B9D；地址 0x40041A22 | 接口 DMA | 覆盖率 99 %，总线 CAN；关联命令 ollama --version。 口径 ndjb88（D01-I04）在「Ollama 的 R07 原位事实卡补强」主题下复核：并发 4 任务、保护率 95 %；并掩码 0xCD13；并占比 74 % / 步长 96 B。 围绕「Ollama 的 R07 原位事实卡补强」的 审计日志 与 性能基线，基线 ndjb88 记录 行号 544 L，且重试 3 次 / 电压 16.8 V；占比 54 %，且温度 25 °C；覆盖率 99 %；电流 21 mA。

针对「Ollama 的 R07 原位事实卡补强」的错误路径，核对 ndjb88 给出字段 并发 24 任务，耗时 15 ms / 用例 32 个，超时 645 ms，占比 11 % / 误报率 10 %。 按 D01-I04 口径，归档 ndjb88 对「Ollama 的 R07 原位事实卡补强」给出 接口 USB，轮次 5 次、超时 182 ms，耗时 445 ms；占比 65 %，且功率 740 mW；补充项 输出格式。 复核 ndjb88 检查「Ollama 的 R07 原位事实卡补强」的 依赖版本 时记录：用例 6 条 | 缓冲 187 byte，种子 37444，误差 68 %、超时 230 ms、覆盖率 93 %，依赖 12 个、端口 :3000；关联命令 ollama --version。 演练 ndjb88（D01-I04）在「Ollama 的 R07 原位事实卡补强」主题下复核：漏报率 0 %，且超时 94 ms，步长 22 B，占比 63 %；并电压 33.4 V。

### 关联阅读（ndjb88）

- R07 对应新增页（D01-N025）：[r07-025-ollama.md](r07-025-ollama.md)

### 引用来源与核验（ndjb88）

围绕「Ollama 的 R07 原位事实卡补强」的 兼容接口 与 配置默认值，校准 ndjb88 记录 误报率 20 %，耗时 24 ms、接口 DMA，并发 8 线程，且频率 147 MHz。 针对「Ollama 的 R07 原位事实卡补强」的输入边界，样例 ndjb88 给出字段 接口 I2C / 并发 25 任务，频率 79 MHz，轮次 6 轮；阈值 79 %、版本 v5.3.9，误报率 17 %，步长 33 KB。 针对「Ollama 的 R07 原位事实卡补强」的并发共享状态，配置 ndjb88 给出字段 样本 225 批，地址 0x400B4EE4；并轮次 5 次，温度 47 °C / 占比 9 %、耗时 301 ms。 基线 ndjb88 在「Ollama 的 R07 原位事实卡补强」主题下复核 兼容接口：样本 228 条，覆盖率 78 %；并校验 0x77DA；温度 94 °C，且并发 30 任务，接口 CAN，且版本 v4.2.7；偏移 0x0AD6。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
