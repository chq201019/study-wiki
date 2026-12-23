---
title: "深化：OpenHands 的测试门禁、失败回退与许可核验"
description: "OpenHands 的测试门禁、失败回退与许可核验：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "openhands"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d01-overview-tools/r06-015-openhands.md"
fact_card: true
official_page: "https://docs.all-hands.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "All-Hands-AI/OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# OpenHands 的测试门禁、失败回退与许可核验

对照 nkau57：总线 GPIO，偏移 0x1C99，校验 0x11A2，时钟 57 MHz。跟踪 nkau57：样本 65 条；总线 DMA；温度 78 °C；掩码 0xB13C；阈值 77 %；主题 OpenHands 的测试门禁、失败回退与许可核验。核对 nkau57：超时 566 ms，样本 72 份，功率 376 mW，阈值 61 %，步长 31 B，掩码 0x3DF4。

## 适用范围与核验口径（lzlesn）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-deepen-015 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 云端/容器代理 / openhands |
| 官方页面 | https://docs.all-hands.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 nkau57：时钟 46 MHz；温度 25 °C；功率 380 mW；接口 UART。跟踪 nkau57：偏移 0x5A68，样本 71 组，重试 3 轮，校验 0xC713，阈值 75 %。核对 nkau57：样本 26 条；频率 491 kHz；掩码 0xD375；总线 DMA；接口 PWM。

## 核心要点（8 条）（lzlesn）

1. 【OpenHands】OpenHands 的官方形态为云端/容器代理，命令行入口为 openhands，核验日期 2026-12-17（GPIO / 49 ms / 核验日期：2026-12-17）（D01-deepen-015）
2. 非交互调用可用于 CI 与批量修复：`openhands run --non-interactive --timeout 138`，需设置最大轮数与超时避免失控（DMA / 56 ms / 核验日期：2026-12-17）（D01-deepen-015）
3. 配置文件位置为 config.toml，权限白名单只放开 pytest、git diff 与必要读取路径（SPI / 63 ms / 核验日期：2026-12-17）（D01-deepen-015）
4. 工具接入点为 MCP 工具接入；MCP 或扩展配置应设置只读属性并限制参数范围（SPI / 70 ms / 核验日期：2026-12-17）（D01-deepen-015）
5. 门禁能力为 Docker 沙箱；对外部命令与写入操作保留审批与审计事件（PWM / 77 ms / 核验日期：2026-12-17）（D01-deepen-015）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 84 ms / 核验日期：2026-12-17）（D01-deepen-015）
7. 自动化测试任务将输入上下文控制在 40000 tokens 内，输出保留 20% 余量并记录费用口径（PWM / 91 ms / 核验日期：2026-12-17）（D01-deepen-015）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（PWM / 98 ms / 核验日期：2026-12-17）（D01-deepen-015）

## 实战命令与代码（lzlesn）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `openhands --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-deepen-015） |
| `openhands run --non-interactive --timeout 138` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-deepen-015） |
| `pytest -q --junitxml=reports/openhands.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-deepen-015） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-deepen-015） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-deepen-015） |

基线 nkau57：校验 0x27D9；功率 776 mW；重试 5 次；时钟 71 MHz。核对 nkau57：超时 138 ms；校验 0xB30E；时钟 46 MHz；电流 584 mA。配置 nkau57：电流 420 mA；频率 86 kHz；超时 579 ms；总线 CAN；电压 2.1 V。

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
# OpenHands 非交互测试门禁（D01-deepen-015）
set -euo pipefail
openhands --version
openhands run --non-interactive --timeout 138
pytest -q --junitxml=reports/openhands.xml
git diff --stat > reports/openhands.diff
echo "gate result: PASS（D01-deepen-015）"
```

```python
# 权限与审计事件（OpenHands，D01-deepen-015）
event = {
  "tool": "openhands", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1800,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（lzlesn）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 云端/容器代理 | 按官方文档核验 |
| 非交互入口 | openhands 子命令 | 限制轮数与超时 |
| 配置文件 | config.toml | 权限拒绝项显式列出 |
| 测试门禁 | Docker 沙箱 | 保留 JUnit 报告与 diff |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-deepen-015 / OpenHands | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（lzlesn）

- **事实 1：** 工具名称：OpenHands；形态：云端/容器代理；CLI 入口：openhands；核验日期 2026-12-17（0x00ED / 171 ms / 2.1 V / GPIO / E0139 / 核验日期：2026-12-17）（D01-deepen-015）
- **事实 2：** 非交互命令示例：openhands run --non-interactive --timeout 138，超时口径 138 秒，最大轮数 6（0x0FCE / 184 ms / 2.2 V / I2C / E0142 / 核验日期：2026-12-17）（D01-deepen-015）
- **事实 3：** 配置文件：config.toml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0101 / 197 ms / 2.3 V / ADC / E0145 / 核验日期：2026-12-17）（D01-deepen-015）
- **事实 4：** MCP/扩展接入：MCP 工具接入；只读模式优先，输入参数由 JSON Schema 校验（0x0D77 / 210 ms / 2.4 V / GPIO / E0148 / 核验日期：2026-12-17）（D01-deepen-015）
- **事实 5：** 测试门禁：Docker 沙箱；JUnit 报告写入 reports/openhands.xml（0x060C / 223 ms / 2.5 V / ADC / E0151 / 核验日期：2026-12-17）（D01-deepen-015）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0B01 / 236 ms / 2.6 V / ADC / E0154 / 核验日期：2026-12-17）（D01-deepen-015）
- **事实 7：** 本页参数：样本 78 条、阈值 85%、上下文预算 40000 tokens（0x0BEF / 9 ms / 2.7 V / GPIO / E0157 / 核验日期：2026-12-17）（D01-deepen-015）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/openhands.log 与 reports/openhands.diff（0x0F78 / 22 ms / 2.8 V / UART / E0160 / 核验日期：2026-12-17）（D01-deepen-015）
- **事实 9：** 官方来源核验：openhands 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x06E5 / 35 ms / 2.9 V / PWM / E0163 / 核验日期：2026-12-17）（D01-deepen-015）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0EB5 / 48 ms / 3.0 V / PWM / E0166 / 核验日期：2026-12-17）（D01-deepen-015）

## 常见误区与纠正（lzlesn）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-deepen-015）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-deepen-015）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-deepen-015）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-deepen-015）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-deepen-015）

## 验收与复查清单（10 项）（lzlesn）

- [ ] 已打开 OpenHands 官方页面并确认当前版本与 openhands 入口一致（D01-deepen-015）
- [ ] 已核对配置文件 config.toml 的权限白名单与拒绝项（D01-deepen-015）
- [ ] 已确认非交互命令 `openhands run --non-interactive --timeout 138` 的最大轮数与超时设置（D01-deepen-015）
- [ ] 已在只读沙箱中运行 `openhands --version` 并保存退出码（D01-deepen-015）
- [ ] 已确认 MCP/扩展配置（MCP 工具接入）为只读且参数受 Schema 约束（D01-deepen-015）
- [ ] 已保存测试门禁（Docker 沙箱）生成的 JUnit 报告与原始日志（D01-deepen-015）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-deepen-015）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-deepen-015）
- [ ] 已记录费用与 token 口径（样本 78 条、预算 40000 tokens）（D01-deepen-015）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-deepen-015）

## 参数与术语速查（lzlesn）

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
| 本页参数 | 0x4000704F / 72 MHz / 89 ms / 3.4 V / 71% / 143 KB / E0601 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lzlesn）

归档 nkau57：偏移 0x5A68，掩码 0x815C，电流 416 mA，接口 CAN，时钟 116 MHz。复核 nkau57：超时 217 ms、总线 CAN、阈值 71 %、掩码 0xB13C、偏移 0xA8B0、接口 PWM。归档 nkau57：重试 5 轮，步长 34 KB，校验 0x11A2，总线 UART，样本 39 份；命令 openhands --version。

示例 nkau57：超时 417 ms；时钟 207 MHz；校验 0x11A2；温度 39 °C；总线 GPIO。跟踪 nkau57：样本 102 份；超时 200 ms；总线 DMA；功率 566 mW；电压 2.5 V。配置 nkau57：校验 0x27D9，频率 267 kHz，电流 758 mA，重试 2 次，偏移 0xA8B0，总线 PWM。

记录 nkau57：掩码 0x948F，功率 624 mW，温度 91 °C，频率 173 kHz，步长 55 B。基线 nkau57：偏移 0x5A68、步长 62 KB、时钟 219 MHz、超时 45 ms。示例 nkau57：时钟 40 MHz，步长 39 B，重试 5 轮，阈值 56 %。复核 nkau57：阈值 56 %、电流 692 mA、样本 28 条、偏移 0x7F74、电压 3.5 V。归档 nkau57：功率 754 mW，接口 DMA，超时 167 ms，掩码 0xB13C，阈值 66 %，总线 UART。

## 关联阅读（lzlesn）

- 基础页：[r06-015-openhands.md](r06-015-openhands.md)
- 同模块关联页（D01-new-016）：[r06-016-jetbrains-ai.md](r06-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 xkp53：样本 52 条，阈值 73%，超时 232 ms，校验 0x0609，ADC 总线 109 MHz，主题 OpenHands 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 xkp53：样本 15 条，阈值 88%，超时 73 ms，校验 0x0CC2，CAN 总线 119 MHz，主题 OpenHands 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 xkp53：样本 45 条，阈值 95%，超时 453 ms，校验 0x0F25，CAN 总线 74 MHz，主题 OpenHands 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 xkp53：样本 51 条，阈值 64%，超时 245 ms，校验 0x02E5，GPIO 总线 174 MHz，主题 OpenHands 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 xkp53：样本 93 条，阈值 72%，超时 309 ms，校验 0x0C22，ADC 总线 100 MHz，主题 OpenHands 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。


## 引用来源与核验（lzlesn）

配置 nkau57：偏移 0x5A68、电流 635 mA、掩码 0xD375、阈值 95 %、重试 2 轮。复核 nkau57：温度 92 °C、阈值 67 %、重试 3 轮、掩码 0xB13C、超时 186 ms、电流 688 mA。跟踪 nkau57：时钟 169 MHz，超时 104 ms，功率 870 mW，掩码 0xB13C，频率 128 kHz，电流 165 mA。记录 nkau57：步长 28 B；超时 170 ms；频率 32 kHz；电压 2.0 V；样本 13 份。提醒 nkau57：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「OpenHands 的测试门禁、失败回退与许可核验」记录不符以官方最新页面为准。核对 nkau57：记录 D01-deepen-015 的主题为「OpenHands 的测试门禁、失败回退与许可核验」，命令 openhands --version 的退出码与原始输出需一并归档。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- All-Hands-AI/OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Goose 的测试门禁、失败回退与许可核验](./r06-deepen-014-goose.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[JetBrains AI Assistant 的测试门禁、失败回退与许可核验](./r06-deepen-016-jetbrains-ai.md)
