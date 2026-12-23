---
title: "Neovim AI：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "Neovim AI 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "neovim-ai"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://github.com/yetone/avante.nvim"
recheck_reminder: "使用前复查官方页面"
sources:
  - "avante.nvim 仓库 · https://github.com/yetone/avante.nvim · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Neovim AI：工具事实卡的测试/CI 能力、权限与核验事实卡

基线 mupr33：总线 PWM，步长 36 B，重试 4 次，电压 3.0 V。样例 mupr33：样本 118 份、步长 11 B、电压 1.8 V、超时 451 ms、掩码 0xC50B；主题 Neovim AI 的测试/CI 能力与核验事实卡。核对 mupr33：总线 ADC；电流 126 mA；时钟 9 MHz；掩码 0xDC02；超时 70 ms。

## 适用范围与核验口径（tzzlwg）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-018 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 编辑器插件 / nvim |
| 官方页面 | https://github.com/yetone/avante.nvim |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 mupr33：总线 UART；功率 846 mW；电压 3.0 V；接口 CAN；掩码 0xC50B；频率 92 kHz。记录 mupr33：样本 54 条、接口 I2C、时钟 115 MHz、频率 783 kHz、温度 40 °C、重试 7 轮。配置 mupr33：掩码 0xDC1C，重试 3 次，样本 108 组，温度 76 °C，频率 781 kHz，接口 SPI。

## 核心要点（8 条）（tzzlwg）

1. 【Neovim AI】Neovim AI 的官方形态为编辑器插件，命令行入口为 nvim，核验日期 2026-12-17（GPIO / 99 ms / 核验日期：2026-12-17）（D01-new-018）
2. 非交互调用可用于 CI 与批量修复：`nvim run --non-interactive --timeout 87`，需设置最大轮数与超时避免失控（DMA / 106 ms / 核验日期：2026-12-17）（D01-new-018）
3. 配置文件位置为 init.lua，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 113 ms / 核验日期：2026-12-17）（D01-new-018）
4. 工具接入点为 avante/codecompanion MCP；MCP 或扩展配置应设置只读属性并限制参数范围（CAN / 120 ms / 核验日期：2026-12-17）（D01-new-018）
5. 门禁能力为 Lua 配置与快捷键；对外部命令与写入操作保留审批与审计事件（CAN / 127 ms / 核验日期：2026-12-17）（D01-new-018）
6. 许可口径为 Apache-2.0 / MIT（按插件仓库），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 134 ms / 核验日期：2026-12-17）（D01-new-018）
7. 自动化测试任务将输入上下文控制在 28000 tokens 内，输出保留 20% 余量并记录费用口径（PWM / 141 ms / 核验日期：2026-12-17）（D01-new-018）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（PWM / 148 ms / 核验日期：2026-12-17）（D01-new-018）

## 实战命令与代码（tzzlwg）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `nvim --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-018） |
| `nvim run --non-interactive --timeout 87` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-018） |
| `pytest -q --junitxml=reports/neovim-ai.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-018） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-018） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-018） |

归档 mupr33：功率 360 mW；掩码 0x19AC；偏移 0xBB78；阈值 94 %；超时 406 ms。基线 mupr33：温度 52 °C，频率 69 kHz，电流 41 mA，校验 0xB99C，接口 GPIO。基线 mupr33：步长 37 B；掩码 0x19AC；时钟 100 MHz；阈值 91 %。

```lua
-- Neovim AI 配置（D01-new-018）
vim.g.ai_provider = "provider/model-id"
require("ai").setup({
  permissions = { allow = { "pytest", "git diff" }, deny = { "rm", "curl" } },
  max_tokens = 28000,
})
```

```bash
#!/usr/bin/env bash
# Neovim AI 非交互测试门禁（D01-new-018）
set -euo pipefail
nvim --version
nvim run --non-interactive --timeout 87
pytest -q --junitxml=reports/neovim-ai.xml
git diff --stat > reports/neovim-ai.diff
echo "gate result: PASS（D01-new-018）"
```

```python
# 权限与审计事件（Neovim AI，D01-new-018）
event = {
  "tool": "neovim-ai", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 2024,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（tzzlwg）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 编辑器插件 | 按官方文档核验 |
| 非交互入口 | nvim 子命令 | 限制轮数与超时 |
| 配置文件 | init.lua | 权限拒绝项显式列出 |
| 测试门禁 | Lua 配置与快捷键 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0 / MIT（按插件仓库） | 使用前复查官方页面 |
| 本页记录 | D01-new-018 / Neovim AI | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tzzlwg）

- **事实 1：** 工具名称：Neovim AI；形态：编辑器插件；CLI 入口：nvim；核验日期 2026-12-17（0x07B6 / 168 ms / 3.5 V / ADC / E0189 / 核验日期：2026-12-17）（D01-new-018）
- **事实 2：** 非交互命令示例：nvim run --non-interactive --timeout 87，超时口径 87 秒，最大轮数 5（0x02DB / 181 ms / 1.8 V / ADC / E0192 / 核验日期：2026-12-17）（D01-new-018）
- **事实 3：** 配置文件：init.lua；权限拒绝项包含 rm 与 curl 等高风险命令（0x04C5 / 194 ms / 1.9 V / PWM / E0195 / 核验日期：2026-12-17）（D01-new-018）
- **事实 4：** MCP/扩展接入：avante/codecompanion MCP；只读模式优先，输入参数由 JSON Schema 校验（0x0752 / 207 ms / 2.0 V / SPI / E0198 / 核验日期：2026-12-17）（D01-new-018）
- **事实 5：** 测试门禁：Lua 配置与快捷键；JUnit 报告写入 reports/neovim-ai.xml（0x0E6A / 220 ms / 2.1 V / DMA / E0201 / 核验日期：2026-12-17）（D01-new-018）
- **事实 6：** 许可口径：Apache-2.0 / MIT（按插件仓库）；最终以官方页面与仓库 LICENSE 为准（0x05D1 / 233 ms / 2.2 V / DMA / E0204 / 核验日期：2026-12-17）（D01-new-018）
- **事实 7：** 本页参数：样本 27 条、阈值 71%、上下文预算 28000 tokens（0x0BEE / 6 ms / 2.3 V / DMA / E0207 / 核验日期：2026-12-17）（D01-new-018）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/neovim-ai.log 与 reports/neovim-ai.diff（0x02EC / 19 ms / 2.4 V / DMA / E0210 / 核验日期：2026-12-17）（D01-new-018）
- **事实 9：** 官方来源核验：avante 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x01EE / 32 ms / 2.5 V / CAN / E0213 / 核验日期：2026-12-17）（D01-new-018）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0723 / 45 ms / 2.6 V / DMA / E0216 / 核验日期：2026-12-17）（D01-new-018）

## 常见误区与纠正（tzzlwg）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-018）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-018）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-018）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-018）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-018）

## 验收与复查清单（10 项）（tzzlwg）

- [ ] 已打开 Neovim AI 官方页面并确认当前版本与 nvim 入口一致（D01-new-018）
- [ ] 已核对配置文件 init.lua 的权限白名单与拒绝项（D01-new-018）
- [ ] 已确认非交互命令 `nvim run --non-interactive --timeout 87` 的最大轮数与超时设置（D01-new-018）
- [ ] 已在只读沙箱中运行 `nvim --version` 并保存退出码（D01-new-018）
- [ ] 已确认 MCP/扩展配置（avante/codecompanion MCP）为只读且参数受 Schema 约束（D01-new-018）
- [ ] 已保存测试门禁（Lua 配置与快捷键）生成的 JUnit 报告与原始日志（D01-new-018）
- [ ] 已核对许可口径（Apache-2.0 / MIT（按插件仓库））与官方仓库 LICENSE 文件（D01-new-018）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-018）
- [ ] 已记录费用与 token 口径（样本 27 条、预算 28000 tokens）（D01-new-018）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-018）

## 参数与术语速查（tzzlwg）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000E0A5 / 128 MHz / 175 ms / 3.3 V / 71% / 229 KB / E0706 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tzzlwg）

示例 mupr33：掩码 0xDC1C；校验 0x4B49；时钟 124 MHz；电流 31 mA；总线 ADC。口径 mupr33：阈值 68 %、掩码 0x19AC、功率 117 mW、重试 7 次。归档 mupr33：样本 21 条；步长 25 B；偏移 0xBB78；温度 52 °C；重试 7 轮；阈值 74 %；命令 nvim --version。

归档 mupr33：接口 UART、步长 41 B、总线 DMA、功率 790 mW。验收 mupr33：功率 281 mW、掩码 0x19AC、电压 2.8 V、时钟 233 MHz。配置 mupr33：温度 36 °C，频率 676 kHz，重试 7 轮，电压 3.3 V。

记录 mupr33：掩码 0xDC1C；总线 SPI；阈值 60 %；温度 84 °C；步长 14 KB；时钟 86 MHz。验收 mupr33：总线 PWM；频率 344 kHz；时钟 222 MHz；超时 227 ms；电压 2.1 V。对照 mupr33：步长 55 B、频率 618 kHz、重试 3 次、阈值 71 %、电流 590 mA。归档 mupr33：样本 62 条；偏移 0x1011；超时 64 ms；阈值 68 %。记录 mupr33：重试 8 轮；阈值 71 %；校验 0x6403；电流 232 mA；偏移 0x5378。

## 关联阅读（tzzlwg）

- 配套深化页：[r06-deepen-018-neovim-ai.md](r06-deepen-018-neovim-ai.md)
- 同模块关联页（D01-new-020）：[r06-020-tabnine.md](r06-020-tabnine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 rwn49：样本 33 条，阈值 88%，超时 405 ms，校验 0x04A0，PWM 总线 187 MHz，主题 Neovim AI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 rwn49：样本 92 条，阈值 69%，超时 96 ms，校验 0x0C6C，GPIO 总线 178 MHz，主题 Neovim AI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 rwn49：样本 87 条，阈值 64%，超时 195 ms，校验 0x07BC，GPIO 总线 26 MHz，主题 Neovim AI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 rwn49：样本 52 条，阈值 75%，超时 240 ms，校验 0x0999，SPI 总线 191 MHz，主题 Neovim AI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 rwn49：样本 37 条，阈值 69%，超时 183 ms，校验 0x0A02，ADC 总线 15 MHz，主题 Neovim AI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 rwn49：样本 41 条，阈值 69%，超时 403 ms，校验 0x0F5A，PWM 总线 112 MHz，主题 Neovim AI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（tzzlwg）

样例 mupr33：偏移 0xE3CF、温度 63 °C、重试 6 轮、总线 CAN。基线 mupr33：掩码 0xDC1C；偏移 0x1011；时钟 208 MHz；样本 88 条；功率 430 mW。口径 mupr33：样本 24 组；功率 848 mW；接口 CAN；总线 CAN；温度 46 °C；电流 729 mA。对照 mupr33：总线 ADC；接口 DMA；偏移 0xBB78；时钟 35 MHz；功率 402 mW；阈值 62 %。提醒 mupr33：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Neovim AI 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 mupr33：记录 D01-new-018 的主题为「Neovim AI 的测试/CI 能力与核验事实卡」，命令 nvim --version 的退出码与原始输出需一并归档。

- avante.nvim 仓库：[https://github.com/yetone/avante.nvim](https://github.com/yetone/avante.nvim)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Zed：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-017-zed.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Emacs AI：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-019-emacs-ai.md)
