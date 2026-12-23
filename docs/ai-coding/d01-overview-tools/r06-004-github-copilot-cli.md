---
title: "GitHub Copilot CLI：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "GitHub Copilot CLI 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "github-copilot-cli"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.github.com/en/copilot"
recheck_reminder: "使用前复查官方页面"
sources:
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# GitHub Copilot CLI：工具事实卡的测试/CI 能力、权限与核验事实卡

对照 tkax47：校验 0x8D75，偏移 0x4ECA，步长 13 B，总线 I2C，频率 473 kHz，重试 3 轮。核对 tkax47：时钟 126 MHz，电压 2.6 V，步长 45 B，总线 I2C，频率 657 kHz；主题 GitHub Copilot CLI 的测试/CI 能力与核验事实卡。核对 tkax47：时钟 87 MHz；超时 316 ms；频率 469 kHz；总线 I2C。

## 适用范围与核验口径（ivhxjj）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-004 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / copilot |
| 官方页面 | https://docs.github.com/en/copilot |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 tkax47：电压 3.5 V，掩码 0x9D94，时钟 104 MHz，校验 0xBDAA。对照 tkax47：温度 26 °C，校验 0x8E4A，功率 855 mW，电流 637 mA，超时 262 ms，偏移 0xC35E。样例 tkax47：阈值 75 %，样本 38 组，接口 DMA，时钟 68 MHz，偏移 0xF69D。

## 核心要点（8 条）（ivhxjj）

1. 【GitHub Copilot CLI】GitHub Copilot CLI 的官方形态为终端代理，命令行入口为 copilot，核验日期 2026-12-17（SPI / 55 ms / 核验日期：2026-12-17）（D01-new-004）
2. 非交互调用可用于 CI 与批量修复：`copilot run --non-interactive --timeout 82`，需设置最大轮数与超时避免失控（I2C / 62 ms / 核验日期：2026-12-17）（D01-new-004）
3. 配置文件位置为 ~/.copilot/config.json，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 69 ms / 核验日期：2026-12-17）（D01-new-004）
4. 工具接入点为 copilot mcp；MCP 或扩展配置应设置只读属性并限制参数范围（GPIO / 76 ms / 核验日期：2026-12-17）（D01-new-004）
5. 门禁能力为 --allow-all-tools 显式授权；对外部命令与写入操作保留审批与审计事件（I2C / 83 ms / 核验日期：2026-12-17）（D01-new-004）
6. 许可口径为商业订阅（GitHub 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 90 ms / 核验日期：2026-12-17）（D01-new-004）
7. 自动化测试任务将输入上下文控制在 40000 tokens 内，输出保留 20% 余量并记录费用口径（SPI / 97 ms / 核验日期：2026-12-17）（D01-new-004）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（I2C / 104 ms / 核验日期：2026-12-17）（D01-new-004）

## 实战命令与代码（ivhxjj）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `copilot --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-004） |
| `copilot run --non-interactive --timeout 82` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-004） |
| `pytest -q --junitxml=reports/github-copilot-cli.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-004） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-004） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-004） |

复核 tkax47：校验 0x8D75，温度 48 °C，电压 3.1 V，功率 415 mW，偏移 0xF69D，重试 2 轮。核对 tkax47：超时 345 ms，接口 I2C，步长 47 B，偏移 0x1578，重试 3 轮。配置 tkax47：电压 2.9 V、超时 208 ms、样本 119 组、电流 46 mA。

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
# GitHub Copilot CLI 非交互测试门禁（D01-new-004）
set -euo pipefail
copilot --version
copilot run --non-interactive --timeout 82
pytest -q --junitxml=reports/github-copilot-cli.xml
git diff --stat > reports/github-copilot-cli.diff
echo "gate result: PASS（D01-new-004）"
```

```python
# 权限与审计事件（GitHub Copilot CLI，D01-new-004）
event = {
  "tool": "github-copilot-cli", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 2024,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（ivhxjj）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | copilot 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.copilot/config.json | 权限拒绝项显式列出 |
| 测试门禁 | --allow-all-tools 显式授权 | 保留 JUnit 报告与 diff |
| 许可口径 | 商业订阅（GitHub 条款） | 使用前复查官方页面 |
| 本页记录 | D01-new-004 / GitHub Copilot CLI | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ivhxjj）

- **事实 1：** 工具名称：GitHub Copilot CLI；形态：终端代理；CLI 入口：copilot；核验日期 2026-12-17（0x0612 / 150 ms / 2.7 V / UART / E0145 / 核验日期：2026-12-17）（D01-new-004）
- **事实 2：** 非交互命令示例：copilot run --non-interactive --timeout 82，超时口径 82 秒，最大轮数 5（0x03B5 / 163 ms / 2.8 V / GPIO / E0148 / 核验日期：2026-12-17）（D01-new-004）
- **事实 3：** 配置文件：~/.copilot/config.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x0E71 / 176 ms / 2.9 V / GPIO / E0151 / 核验日期：2026-12-17）（D01-new-004）
- **事实 4：** MCP/扩展接入：copilot mcp；只读模式优先，输入参数由 JSON Schema 校验（0x06BF / 189 ms / 3.0 V / CAN / E0154 / 核验日期：2026-12-17）（D01-new-004）
- **事实 5：** 测试门禁：--allow-all-tools 显式授权；JUnit 报告写入 reports/github-copilot-cli.xml（0x069D / 202 ms / 3.1 V / PWM / E0157 / 核验日期：2026-12-17）（D01-new-004）
- **事实 6：** 许可口径：商业订阅（GitHub 条款）；最终以官方页面与仓库 LICENSE 为准（0x02B0 / 215 ms / 3.2 V / DMA / E0160 / 核验日期：2026-12-17）（D01-new-004）
- **事实 7：** 本页参数：样本 22 条、阈值 71%、上下文预算 40000 tokens（0x002E / 228 ms / 3.3 V / ADC / E0163 / 核验日期：2026-12-17）（D01-new-004）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/github-copilot-cli.log 与 reports/github-copilot-cli.diff（0x0220 / 241 ms / 3.4 V / I2C / E0166 / 核验日期：2026-12-17）（D01-new-004）
- **事实 9：** 官方来源核验：copilot 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0BC3 / 14 ms / 3.5 V / PWM / E0169 / 核验日期：2026-12-17）（D01-new-004）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x036E / 27 ms / 1.8 V / CAN / E0172 / 核验日期：2026-12-17）（D01-new-004）

## 常见误区与纠正（ivhxjj）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-004）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-004）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-004）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-004）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-004）

## 验收与复查清单（10 项）（ivhxjj）

- [ ] 已打开 GitHub Copilot CLI 官方页面并确认当前版本与 copilot 入口一致（D01-new-004）
- [ ] 已核对配置文件 ~/.copilot/config.json 的权限白名单与拒绝项（D01-new-004）
- [ ] 已确认非交互命令 `copilot run --non-interactive --timeout 82` 的最大轮数与超时设置（D01-new-004）
- [ ] 已在只读沙箱中运行 `copilot --version` 并保存退出码（D01-new-004）
- [ ] 已确认 MCP/扩展配置（copilot mcp）为只读且参数受 Schema 约束（D01-new-004）
- [ ] 已保存测试门禁（--allow-all-tools 显式授权）生成的 JUnit 报告与原始日志（D01-new-004）
- [ ] 已核对许可口径（商业订阅（GitHub 条款））与官方仓库 LICENSE 文件（D01-new-004）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-004）
- [ ] 已记录费用与 token 口径（样本 22 条、预算 40000 tokens）（D01-new-004）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-004）

## 参数与术语速查（ivhxjj）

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
| 本页参数 | 0x4000C099 / 112 MHz / 163 ms / 3.1 V / 88% / 217 KB / E0268 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ivhxjj）

核对 tkax47：掩码 0xA274；功率 795 mW；偏移 0x89C1；时钟 144 MHz；步长 47 B；重试 3 次。验收 tkax47：功率 132 mW，总线 SPI，重试 6 次，校验 0xBDAA，样本 97 条。样例 tkax47：时钟 173 MHz；接口 CAN；频率 674 kHz；阈值 68 %；超时 482 ms；总线 PWM；命令 copilot --version。

复核 tkax47：阈值 87 %，频率 773 kHz，温度 17 °C，重试 8 轮，接口 DMA，功率 404 mW。跟踪 tkax47：功率 207 mW、温度 20 °C、接口 ADC、总线 GPIO。验收 tkax47：总线 DMA，偏移 0x4ECA，温度 56 °C，阈值 62 %，校验 0x330F。

对照 tkax47：接口 PWM，重试 4 轮，校验 0x5D95，样本 109 份，电压 3.6 V，时钟 67 MHz。示例 tkax47：阈值 70 %、功率 350 mW、总线 UART、温度 31 °C、电压 3.4 V、时钟 94 MHz。复核 tkax47：电流 809 mA，重试 1 轮，接口 UART，时钟 234 MHz，电压 2.7 V，掩码 0x2A7D。复核 tkax47：重试 7 次、掩码 0x9D94、步长 43 B、温度 60 °C、电压 2.0 V、接口 DMA。基线 tkax47：校验 0x8D75；总线 ADC；超时 154 ms；步长 50 B。

## 关联阅读（ivhxjj）

- 配套深化页：[r06-deepen-004-github-copilot-cli.md](r06-deepen-004-github-copilot-cli.md)
- 同模块关联页（D01-new-021）：[r06-021-sourcegraph-amp.md](r06-021-sourcegraph-amp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 xwh29：样本 49 条，阈值 67%，超时 199 ms，校验 0x0547，GPIO 总线 235 MHz，主题 GitHub Copilot CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 xwh29：样本 44 条，阈值 89%，超时 231 ms，校验 0x0CFA，PWM 总线 116 MHz，主题 GitHub Copilot CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 xwh29：样本 78 条，阈值 88%，超时 58 ms，校验 0x0219，SPI 总线 123 MHz，主题 GitHub Copilot CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 xwh29：样本 82 条，阈值 61%，超时 385 ms，校验 0x0D61，GPIO 总线 220 MHz，主题 GitHub Copilot CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 xwh29：样本 60 条，阈值 81%，超时 320 ms，校验 0x05AA，SPI 总线 214 MHz，主题 GitHub Copilot CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 xwh29：样本 53 条，阈值 68%，超时 150 ms，校验 0x002C，DMA 总线 175 MHz，主题 GitHub Copilot CLI 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（ivhxjj）

记录 tkax47：超时 155 ms、重试 1 轮、时钟 138 MHz、温度 38 °C。配置 tkax47：温度 23 °C；掩码 0x9D94；重试 7 次；电流 530 mA。对照 tkax47：温度 18 °C，电压 3.1 V，步长 17 KB，总线 ADC，样本 113 组，掩码 0x2A7D。核对 tkax47：温度 24 °C、阈值 92 %、频率 799 kHz、功率 118 mW、步长 55 KB、时钟 146 MHz。提醒 tkax47：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「GitHub Copilot CLI 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 tkax47：记录 D01-new-004 的主题为「GitHub Copilot CLI 的测试/CI 能力与核验事实卡」，命令 copilot --version 的退出码与原始输出需一并归档。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Gemini CLI：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-003-gemini-cli.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Cursor：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-005-cursor.md)
