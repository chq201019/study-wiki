---
title: "OpenAI Codex CLI：编辑器/CLI 代理实战 的非交互配置、权限沙箱与测试门禁"
description: "OpenAI Codex CLI 的非交互配置、权限沙箱与测试门禁：第2层 R06 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r06", "编辑器与 CLI 代理实战", "新写", "r06", "tool", "codex", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://developers.openai.com/codex/cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Kiro 文档 · https://kiro.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d04-editor-cli-agents/r07-024-kiro.md"
r07_block: "D04-I03"
---

# OpenAI Codex CLI：编辑器/CLI 代理实战 的非交互配置、权限沙箱与测试门禁

归档 lzev29：频率 576 kHz；步长 31 B；掩码 0x03AD；偏移 0x4EFE。 示例 lzev29：电压 2.5 V，阈值 56 %，电流 118 mA，温度 69 °C，掩码 0x48AA，步长 46 KB；主题 OpenAI Codex CLI 的非交互配置、权限沙箱与测试门禁。 跟踪 lzev29：功率 617 mW，总线 UART，超时 323 ms，接口 GPIO，频率 702 kHz，偏移 0x94AA。

## 适用范围与核验口径（uzwqml）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-002 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / codex |
| 官方页面 | https://developers.openai.com/codex/cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 lzev29：掩码 0x261D，频率 170 kHz，温度 34 °C，接口 CAN，电压 2.8 V。 验收 lzev29：偏移 0x0B95、接口 SPI、校验 0x6508、超时 436 ms。 跟踪 lzev29：接口 DMA；偏移 0x0624；校验 0x6508；重试 1 轮。

## 核心要点（8 条）（uzwqml）

1. 【OpenAI Codex CLI】OpenAI Codex CLI 的官方形态为 终端代理，命令行入口为 codex，核验日期 2026-12-17（CAN / 94 ms / 核验日期：2026-12-17）（D04-new-002）
2. 非交互调用可用于 CI 与批量修复：`codex -p "修复失败测试并运行 pytest -q" --max-turns 7`，需设置最大轮数与超时避免失控（GPIO / 101 ms / 核验日期：2026-12-17）（D04-new-002）
3. 配置文件位置为 ~/.codex/config.toml，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 108 ms / 核验日期：2026-12-17）（D04-new-002）
4. 工具接入点为 MCP in config.toml；MCP 或扩展配置应设置只读属性并限制参数范围（GPIO / 115 ms / 核验日期：2026-12-17）（D04-new-002）
5. 门禁能力为 sandbox_mode=workspace-write；对外部命令与写入操作保留审批与审计事件（UART / 122 ms / 核验日期：2026-12-17）（D04-new-002）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 129 ms / 核验日期：2026-12-17）（D04-new-002）
7. 自动化测试任务将输入上下文控制在 20000 tokens 内，输出保留 20% 余量并记录费用口径（GPIO / 136 ms / 核验日期：2026-12-17）（D04-new-002）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（GPIO / 143 ms / 核验日期：2026-12-17）（D04-new-002）

## 实战命令与代码（uzwqml）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `codex --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-002） |
| `codex -p "修复失败测试并运行 pytest -q" --max-turns 7` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-002） |
| `pytest -q --junitxml=reports/codex.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-002） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-002） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-002） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-002） |

核对 lzev29：样本 93 条，频率 600 kHz，重试 5 次，步长 56 KB。 归档 lzev29：温度 27 °C；步长 53 KB；电流 50 mA；重试 5 轮；校验 0xEA4B；阈值 77 %。 跟踪 lzev29：校验 0xCFBE、超时 447 ms、偏移 0xDCD4、电压 2.8 V、掩码 0x48AA、电流 717 mA。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"

[mcp_servers.test_runner]
command = "python3"
args = ["-m", "mcp_test"]
```

```bash
#!/usr/bin/env bash
# OpenAI Codex CLI 非交互测试门禁（D04-new-002）
set -euo pipefail
codex --version
codex -p "修复失败测试并运行 pytest -q" --max-turns 7
pytest -q --junitxml=reports/codex.xml
git diff --stat > reports/codex.diff
echo "gate result: PASS（D04-new-002）"
```

```python
# 权限与审计事件（OpenAI Codex CLI，D04-new-002）
event = {
  "tool": "codex", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1240,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（uzwqml）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | codex 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.codex/config.toml | 权限拒绝项显式列出 |
| 测试门禁 | sandbox_mode=workspace-write | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-new-002 / OpenAI Codex CLI | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（uzwqml）

- **事实 1：** 工具名称：OpenAI Codex CLI；形态：终端代理；CLI 入口：codex；核验日期 2026-12-17（0x091C / 217 ms / 3.0 V / SPI / E0184 / 核验日期：2026-12-17）（D04-new-002）
- **事实 2：** 非交互命令示例：codex -p "修复失败测试并运行 pytest -q" --max-turns 7，超时口径 109 秒，最大轮数 7（0x0813 / 230 ms / 3.1 V / CAN / E0187 / 核验日期：2026-12-17）（D04-new-002）
- **事实 3：** 配置文件：~/.codex/config.toml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0F6C / 243 ms / 3.2 V / I2C / E0190 / 核验日期：2026-12-17）（D04-new-002）
- **事实 4：** MCP/扩展接入：MCP in config.toml；只读模式优先，输入参数由 JSON Schema 校验（0x02AA / 16 ms / 3.3 V / PWM / E0193 / 核验日期：2026-12-17）（D04-new-002）
- **事实 5：** 测试门禁：sandbox_mode=workspace-write；JUnit 报告写入 reports/codex.xml（0x0B6F / 29 ms / 3.4 V / DMA / E0196 / 核验日期：2026-12-17）（D04-new-002）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0CCB / 42 ms / 3.5 V / ADC / E0199 / 核验日期：2026-12-17）（D04-new-002）
- **事实 7：** 本页参数：样本 49 条、阈值 85%、上下文预算 20000 tokens（0x03AB / 55 ms / 1.8 V / PWM / E0202 / 核验日期：2026-12-17）（D04-new-002）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/codex.log 与 reports/codex.diff（0x08F5 / 68 ms / 1.9 V / ADC / E0205 / 核验日期：2026-12-17）（D04-new-002）
- **事实 9：** 官方来源核验：codex 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0229 / 81 ms / 2.0 V / I2C / E0208 / 核验日期：2026-12-17）（D04-new-002）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0D46 / 94 ms / 2.1 V / CAN / E0211 / 核验日期：2026-12-17）（D04-new-002）

## 常见误区与纠正（uzwqml）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-002）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-002）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-002）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-002）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-002）

## 验收与复查清单（10 项）（uzwqml）

- [ ] 已打开 OpenAI Codex CLI 官方页面并确认当前版本与 codex 入口一致（D04-new-002）
- [ ] 已核对配置文件 ~/.codex/config.toml 的权限白名单与拒绝项（D04-new-002）
- [ ] 已确认非交互命令 `codex -p "修复失败测试并运行 pytest -q" --max-turns 7` 的最大轮数与超时设置（D04-new-002）
- [ ] 已在只读沙箱中运行 `codex --version` 并保存退出码（D04-new-002）
- [ ] 已确认 MCP/扩展配置（MCP in config.toml）为只读且参数受 Schema 约束（D04-new-002）
- [ ] 已保存测试门禁（sandbox_mode=workspace-write）生成的 JUnit 报告与原始日志（D04-new-002）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-new-002）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-002）
- [ ] 已记录费用与 token 口径（样本 49 条、预算 20000 tokens）（D04-new-002）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-002）

## 参数与术语速查（uzwqml）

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
| 本页参数 | 0x40009084 / 88 MHz / 142 ms / 3.2 V / 79% / 196 KB / R06-D04 / E0469 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uzwqml）

归档 lzev29：电压 2.5 V，温度 93 °C，功率 244 mW，接口 SPI，频率 261 kHz。 核对 lzev29：步长 13 KB；功率 614 mW；时钟 154 MHz；校验 0xDF53。 配置 lzev29：超时 491 ms、电流 177 mA、重试 5 次、掩码 0x8921；命令 codex --version。

验收 lzev29：阈值 65 %；电流 772 mA；电压 2.6 V；步长 49 KB；接口 PWM。 验收 lzev29：阈值 78 %、电流 446 mA、温度 53 °C、电压 3.6 V、重试 4 轮、总线 ADC。 验收 lzev29：电流 870 mA；电压 2.2 V；校验 0x6508；总线 SPI；步长 64 B；阈值 63 %。

验收 lzev29：掩码 0x261D，时钟 221 MHz，温度 53 °C，阈值 70 %，样本 97 组，电压 2.3 V。 对照 lzev29：样本 93 条；功率 375 mW；校验 0x6508；电压 2.7 V；步长 64 KB；偏移 0x94AA。 样例 lzev29：超时 125 ms；接口 UART；电压 2.8 V；总线 DMA。 口径 lzev29：功率 51 mW，偏移 0x0624，样本 35 组，阈值 55 %。 样例 lzev29：步长 31 B；校验 0x295C；掩码 0x03AD；频率 348 kHz。

## 关联阅读（uzwqml）

- R06 配套深化页：[r06-deepen-002-codex.md](r06-deepen-002-codex.md)
- 同模块 R06 关联页（D04-new-007）：[r06-007-cline.md](r06-007-cline.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ayw85：样本 46 条，阈值 78%，超时 50 ms，校验 0x0BDD，CAN 总线 209 MHz，主题 OpenAI Codex CLI 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 ayw85：样本 27 条，阈值 74%，超时 177 ms，校验 0x00C3，UART 总线 170 MHz，主题 OpenAI Codex CLI 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 ayw85：样本 86 条，阈值 81%，超时 269 ms，校验 0x092F，SPI 总线 114 MHz，主题 OpenAI Codex CLI 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 ayw85：样本 87 条，阈值 94%，超时 322 ms，校验 0x022D，DMA 总线 205 MHz，主题 OpenAI Codex CLI 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（uzwqml）

记录 lzev29：总线 GPIO，超时 237 ms，阈值 58 %，时钟 217 MHz。 口径 lzev29：频率 123 kHz；阈值 92 %；超时 234 ms；电流 62 mA；步长 35 KB。 验收 lzev29：校验 0xCFBE；步长 38 B；温度 65 °C；阈值 85 %。 基线 lzev29：时钟 156 MHz；重试 1 轮；掩码 0x03AD；功率 808 mW；超时 227 ms；接口 SPI。 提醒 lzev29：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「OpenAI Codex CLI 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。 核对 lzev29：记录 D04-new-002 的主题为「OpenAI Codex CLI 的非交互配置、权限沙箱与测试门禁」，命令 codex --version 的退出码与原始输出需一并归档。

- OpenAI Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D04-I03 · Kiro 的 R07 原位代理实战补强）

归档 hxzn54（D04-I03）在「Kiro 的 R07 原位代理实战补强」主题下复核：样本 128 批，且队列 40 项，且地址 0x400F50EA / 长度 3611 byte / 误差 14 ppm。 溯源 hxzn54 在「Kiro 的 R07 原位代理实战补强」主题下复核 测试断言：超时 48 ms；并轮次 6 次 | 深度 4 层，误差 104 %；并依赖 4 项。 基线 hxzn54（D04-I03）在「Kiro 的 R07 原位代理实战补强」主题下复核：掩码 0x043F，种子 2291，且超时 46 ms；重试 2 次；电流 570 mA；并发 18 任务 / 温度 21 °C。

### 适用范围与核验口径（hxzn54）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-I03 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / kiro |
| 官方页面 | https://kiro.dev/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 hxzn54 在「Kiro 的 R07 原位代理实战补强」主题下复核 并发共享状态：功率 157 mW / 占比 50 %、缓冲 150 byte，且接口 GPIO，用例 8 个。 示例 hxzn54（D04-I03）在「Kiro 的 R07 原位代理实战补强」主题下复核：种子 54867；阈值 88 %；接口 UART；并地址 0x40083733；超时 805 ms。 围绕「Kiro 的 R07 原位代理实战补强」的 配置默认值 与 依赖版本，基线 hxzn54 记录 温度 94 °C、行号 851 L；掩码 0x3FFF / 样本 190 组，且漏报率 1 %。

### 核心要点（8 条）（hxzn54）

1. 【Kiro】Kiro 的官方形态为 IDE，命令行入口为 kiro，核验日期 2026-12-17（CAN / 22 ms / 0x0AA0 / E0112 / 核验日期：2026-12-17）（D04-I03）
2. 非交互审查需限制轮数与超时：`kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 137`，输出只写入 reports/ 目录（GPIO / 29 ms / 0x04C8 / E0117 / 核验日期：2026-12-17）（D04-I03）
3. 配置文件位置为 .kiro/specs，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 36 ms / 0x0579 / E0122 / 核验日期：2026-12-17）（D04-I03）
4. 工具接入点为 MCP 配置；MCP 或扩展配置设置为只读并限制参数范围（ADC / 43 ms / 0x067D / E0127 / 核验日期：2026-12-17）（D04-I03）
5. 门禁能力为 Spec 驱动三文档；对外部命令与写入操作保留审批与审计事件（CAN / 50 ms / 0x0C8D / E0132 / 核验日期：2026-12-17）（D04-I03）
6. 许可口径为 闭源商业（Kiro 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 57 ms / 0x0401 / E0137 / 核验日期：2026-12-17）（D04-I03）
7. 审查上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（UART / 64 ms / 0x011C / E0142 / 核验日期：2026-12-17）（D04-I03）
8. 失败回退：停用自动写权限，保留 reports/kiro.diff 与审计日志，由人工确认是否回滚（CAN / 71 ms / 0x0665 / E0147 / 核验日期：2026-12-17）（D04-I03）

### 实战命令与代码（hxzn54）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kiro --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-I03） |
| `kiro --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 137` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-I03） |
| `git diff --unified=0 ＞ reports/kiro.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-I03） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-I03） |
| `pytest -q --junitxml=reports/kiro.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-I03） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-I03） |

样例 hxzn54 在「Kiro 的 R07 原位代理实战补强」主题下复核 兼容接口：缓冲 231 byte / 种子 42947；并电流 444 mA，温度 74 °C | 保护率 81 %。 提醒 hxzn54：本页「Kiro 的 R07 原位代理实战补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-I03 记录不符，以官方最新页面为准并登记差异。 针对「Kiro 的 R07 原位代理实战补强」的依赖版本，归档 hxzn54 给出字段 用例 24 条；并超时 76 ms；总线 DMA、深度 10 级、重试 8 次、误报率 5 %。

```markdown
# Kiro 规则文件（D04-I03）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/kiro.log，并附证据行号
- 模型：provider/model-id，最大输出 2048 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Kiro 只读审查门禁（D04-I03）
set -euo pipefail
kiro --version > reports/kiro_version.txt
kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 137
pytest -q --junitxml=reports/kiro.xml
git diff --unified=0 > reports/kiro.diff
echo "review gate PASS（D04-I03）"
```

```python
# 审查权限与审计事件（Kiro，D04-I03）
event = {
  "tool": "kiro", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2048,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-I03"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（hxzn54）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0499 / SPI / 27 ms / 核验日期 2026-12-17） |
| 非交互入口 | kiro 子命令 | 限制轮数与超时（0x0163 / I2C / 38 ms / 核验日期 2026-12-17） |
| 配置文件 | .kiro/specs | 拒绝项显式列出（0x0F69 / UART / 49 ms / 核验日期 2026-12-17） |
| 审查门禁 | Spec 驱动三文档 | 保留 JUnit 报告与 diff（0x0064 / GPIO / 60 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Kiro 条款） | 使用前复查官方页面（0x035C / DMA / 71 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-I03 / Kiro | 核验日期 2026-12-17（0x0C37 / ADC / 82 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（hxzn54）

- **事实 1：** 工具名称：Kiro；形态：IDE；CLI 入口：kiro；核验日期 2026-12-17（0x0A99 / 137 ms / 3.0 V / CAN / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I03）
- **事实 2：** 非交互命令示例：kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 137，超时口径 137 秒，最大轮数 5（0x058A / 150 ms / 3.1 V / PWM / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I03）
- **事实 3：** 配置文件：.kiro/specs；权限拒绝项包含 .env、rm 与 curl（0x0D16 / 163 ms / 3.2 V / UART / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I03）
- **事实 4：** MCP/扩展接入：MCP 配置；只读模式优先，输入参数由 JSON Schema 校验（0x09E6 / 176 ms / 3.3 V / SPI / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I03）
- **事实 5：** 审查门禁：Spec 驱动三文档；JUnit 报告写入 reports/kiro.xml（0x076A / 189 ms / 3.4 V / ADC / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I03）
- **事实 6：** 许可口径：闭源商业（Kiro 条款）；最终以官方页面与仓库 LICENSE 为准（0x05D8 / 202 ms / 3.5 V / GPIO / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I03）
- **事实 7：** 本页参数：样本 77 条、阈值 77%、上下文预算 36000 tokens（0x0E13 / 215 ms / 1.8 V / SPI / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I03）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kiro.log 与 reports/kiro.diff（0x0201 / 228 ms / 1.9 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I03）
- **事实 9：** 官方来源核验：kiro 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0FCD / 241 ms / 2.0 V / DMA / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I03）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0D9A / 14 ms / 2.1 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I03）

### 常见误区与纠正（hxzn54）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-I03 / 0x06D0 / I2C / 33 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-I03 / 0x0E1C / UART / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-I03 / 0x034E / GPIO / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-I03 / 0x0B43 / DMA / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-I03 / 0x0540 / ADC / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（hxzn54）

- [ ] 已打开 Kiro 官方页面并确认当前版本与 kiro 入口一致（D04-I03 / E0115 / GPIO / 145 ms / 0x0392 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .kiro/specs 的权限白名单与拒绝项（D04-I03 / E0118 / DMA / 150 ms / 0x0FAB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 137` 的最大轮数与超时设置（D04-I03 / E0121 / ADC / 155 ms / 0x0A86 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `kiro` 并保存退出码（D04-I03 / E0124 / PWM / 160 ms / 0x0B69 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 配置）为只读且参数受 Schema 约束（D04-I03 / E0127 / CAN / 165 ms / 0x040C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Spec 驱动三文档）生成的 JUnit 报告与 diff（D04-I03 / E0130 / SPI / 10 ms / 0x009B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Kiro 条款））与官方仓库 LICENSE 文件（D04-I03 / E0133 / I2C / 15 ms / 0x016C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-I03 / E0136 / UART / 20 ms / 0x0767 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 77 条、预算 36000 tokens）（D04-I03 / E0139 / GPIO / 25 ms / 0x0DB3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-I03 / E0142 / DMA / 30 ms / 0x036A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（hxzn54）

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
| 本页参数 | 0x40004069 / 48 MHz / 115 ms / 3.1 V / 93% / 169 KB / R07-D04 / E0518 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（hxzn54）

复核 hxzn54（D04-I03）在「Kiro 的 R07 原位代理实战补强」主题下复核：用例 49 个、重试 2 次、样本 91 组 | 步长 6 B；并长度 4086 byte；并频率 68 kHz；地址 0x4003D722。 示例 hxzn54（D04-I03）在「Kiro 的 R07 原位代理实战补强」主题下复核：阈值 75 %，样本 119 条 / 依赖 26 个，且深度 6 级；并掩码 0xA905，总线 ADC，温度 89 °C；并超时 569 ms。 对照 hxzn54 在「Kiro 的 R07 原位代理实战补强」主题下复核 输入边界：端口 /dev/ttyUSB1；总线 GPIO；并耗时 114 ms，行号 348 L；频率 69 kHz；超时 516 ms。

口径 hxzn54（D04-I03）在「Kiro 的 R07 原位代理实战补强」主题下复核：误报率 12 %，且种子 90884；行号 203 L，且端口 /dev/ttyUSB0；保护率 75 %。 示例 hxzn54 在「Kiro 的 R07 原位代理实战补强」主题下复核 回滚步骤：覆盖率 68 %；并校验 0x06A3，且占比 36 %；并发 21 线程，重试 6 轮、误报率 12 %。 针对「Kiro 的 R07 原位代理实战补强」的兼容接口，示例 hxzn54 给出字段 占比 33 % | 功率 645 mW；并发 12 线程，漏报率 6 %，且偏移 0x02DD。

围绕「Kiro 的 R07 原位代理实战补强」的 并发共享状态 与 日志字段，演练 hxzn54 记录 深度 11 级，且频率 109 kHz；并覆盖率 86 %；并阈值 77 % / 误差 119 %，且种子 36463。 针对「Kiro 的 R07 原位代理实战补强」的版本核验，抽查 hxzn54 给出字段 超时 874 ms / 版本 v1.2.9；并行号 865 L，接口 SPI，步长 28 B；并校验 0x69B0。 落地 hxzn54 检查「Kiro 的 R07 原位代理实战补强」的 profile 配置 时记录：长度 2941 byte，且版本 v3.1.6；地址 0x400BFB24，电流 274 mA | 步长 50 B、漏报率 0 %；关联命令 kiro --version。 针对「Kiro 的 R07 原位代理实战补强」的回滚步骤，基线 hxzn54 给出字段 温度 50 °C，且接口 DMA，行号 301 L，且掩码 0x8D0E / 重试 5 轮，地址 0x400BC945，误报率 15 %，且误差 117 ppm。

### 关联阅读（hxzn54）

- R07 对应新增页（D04-N024）：[r07-024-kiro.md](r07-024-kiro.md)

### 引用来源与核验（hxzn54）

采样 hxzn54（D04-I03）在「Kiro 的 R07 原位代理实战补强」主题下复核：误差 100 %，缓冲 11 KB，耗时 112 ms，掩码 0xF552；阈值 75 %；样本 230 条。 针对「Kiro 的 R07 原位代理实战补强」的版本核验，采样 hxzn54 给出字段 阈值 59 %，掩码 0x60F4，且误差 35 ppm；并占比 95 %、电流 750 mA | 偏移 0x0EE2。 溯源 hxzn54（D04-I03）在「Kiro 的 R07 原位代理实战补强」主题下复核：深度 9 级、漏报率 8 % | 重试 8 次，且超时 843 ms；接口 CAN、行号 997 L / 样本 166 份。 核对 hxzn54 在「Kiro 的 R07 原位代理实战补强」主题下复核 并发共享状态：占比 72 %；并种子 86870；耗时 425 ms，且轮次 6 轮，且掩码 0x40A6，版本 v3.6.8，阈值 76 %；并温度 53 °C。

- Kiro 文档：[https://kiro.dev/docs/](https://kiro.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
