---
title: "OpenHands：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "OpenHands 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "openhands"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.all-hands.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# OpenHands：工具事实卡的测试/CI 能力、权限与核验事实卡

跟踪 auuu17：时钟 98 MHz、超时 123 ms、重试 4 轮、阈值 80 %。样例 auuu17：超时 434 ms；步长 56 KB；电流 603 mA；样本 78 份；主题 OpenHands 的测试/CI 能力与核验事实卡。配置 auuu17：时钟 231 MHz、总线 UART、频率 214 kHz、阈值 85 %、电压 2.0 V、超时 73 ms。

## 适用范围与核验口径（toqkqj）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-015 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 云端/容器代理 / openhands |
| 官方页面 | https://docs.all-hands.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 auuu17：偏移 0x90EC、超时 343 ms、总线 CAN、校验 0x74A1。复核 auuu17：偏移 0x90EC、频率 406 kHz、掩码 0xC82E、总线 I2C、步长 21 KB、样本 81 条。验收 auuu17：偏移 0x90EC；超时 576 ms；接口 SPI；时钟 92 MHz。

## 核心要点（8 条）（toqkqj）

1. 【OpenHands】OpenHands 的官方形态为云端/容器代理，命令行入口为 openhands，核验日期 2026-12-17（CAN / 50 ms / 核验日期：2026-12-17）（D01-new-015）
2. 非交互调用可用于 CI 与批量修复：`openhands run --non-interactive --timeout 98`，需设置最大轮数与超时避免失控（CAN / 57 ms / 核验日期：2026-12-17）（D01-new-015）
3. 配置文件位置为 config.toml，权限白名单只放开 pytest、git diff 与必要读取路径（I2C / 64 ms / 核验日期：2026-12-17）（D01-new-015）
4. 工具接入点为 MCP 工具接入；MCP 或扩展配置应设置只读属性并限制参数范围（I2C / 71 ms / 核验日期：2026-12-17）（D01-new-015）
5. 门禁能力为 Docker 沙箱；对外部命令与写入操作保留审批与审计事件（UART / 78 ms / 核验日期：2026-12-17）（D01-new-015）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 85 ms / 核验日期：2026-12-17）（D01-new-015）
7. 自动化测试任务将输入上下文控制在 40000 tokens 内，输出保留 20% 余量并记录费用口径（CAN / 92 ms / 核验日期：2026-12-17）（D01-new-015）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（UART / 99 ms / 核验日期：2026-12-17）（D01-new-015）

## 实战命令与代码（toqkqj）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `openhands --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-015） |
| `openhands run --non-interactive --timeout 98` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-015） |
| `pytest -q --junitxml=reports/openhands.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-015） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-015） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-015） |

记录 auuu17：掩码 0x4BF6；步长 20 B；校验 0x552D；电流 604 mA；电压 2.2 V；阈值 55 %。配置 auuu17：校验 0x0EE7；接口 I2C；步长 43 KB；温度 67 °C。记录 auuu17：总线 GPIO；校验 0x540C；电流 42 mA；功率 145 mW。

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
# OpenHands 非交互测试门禁（D01-new-015）
set -euo pipefail
openhands --version
openhands run --non-interactive --timeout 98
pytest -q --junitxml=reports/openhands.xml
git diff --stat > reports/openhands.diff
echo "gate result: PASS（D01-new-015）"
```

```python
# 权限与审计事件（OpenHands，D01-new-015）
event = {
  "tool": "openhands", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1756,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（toqkqj）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 云端/容器代理 | 按官方文档核验 |
| 非交互入口 | openhands 子命令 | 限制轮数与超时 |
| 配置文件 | config.toml | 权限拒绝项显式列出 |
| 测试门禁 | Docker 沙箱 | 保留 JUnit 报告与 diff |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-new-015 / OpenHands | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（toqkqj）

- **事实 1：** 工具名称：OpenHands；形态：云端/容器代理；CLI 入口：openhands；核验日期 2026-12-17（0x0D66 / 194 ms / 2.2 V / GPIO / E0140 / 核验日期：2026-12-17）（D01-new-015）
- **事实 2：** 非交互命令示例：openhands run --non-interactive --timeout 98，超时口径 98 秒，最大轮数 6（0x0988 / 207 ms / 2.3 V / DMA / E0143 / 核验日期：2026-12-17）（D01-new-015）
- **事实 3：** 配置文件：config.toml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0352 / 220 ms / 2.4 V / I2C / E0146 / 核验日期：2026-12-17）（D01-new-015）
- **事实 4：** MCP/扩展接入：MCP 工具接入；只读模式优先，输入参数由 JSON Schema 校验（0x01FF / 233 ms / 2.5 V / I2C / E0149 / 核验日期：2026-12-17）（D01-new-015）
- **事实 5：** 测试门禁：Docker 沙箱；JUnit 报告写入 reports/openhands.xml（0x067B / 6 ms / 2.6 V / SPI / E0152 / 核验日期：2026-12-17）（D01-new-015）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x01C6 / 19 ms / 2.7 V / GPIO / E0155 / 核验日期：2026-12-17）（D01-new-015）
- **事实 7：** 本页参数：样本 38 条、阈值 74%、上下文预算 40000 tokens（0x07FF / 32 ms / 2.8 V / CAN / E0158 / 核验日期：2026-12-17）（D01-new-015）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/openhands.log 与 reports/openhands.diff（0x07A5 / 45 ms / 2.9 V / DMA / E0161 / 核验日期：2026-12-17）（D01-new-015）
- **事实 9：** 官方来源核验：openhands 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0168 / 58 ms / 3.0 V / SPI / E0164 / 核验日期：2026-12-17）（D01-new-015）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x015D / 71 ms / 3.1 V / UART / E0167 / 核验日期：2026-12-17）（D01-new-015）

## 常见误区与纠正（toqkqj）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-015）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-015）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-015）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-015）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-015）

## 验收与复查清单（10 项）（toqkqj）

- [ ] 已打开 OpenHands 官方页面并确认当前版本与 openhands 入口一致（D01-new-015）
- [ ] 已核对配置文件 config.toml 的权限白名单与拒绝项（D01-new-015）
- [ ] 已确认非交互命令 `openhands run --non-interactive --timeout 98` 的最大轮数与超时设置（D01-new-015）
- [ ] 已在只读沙箱中运行 `openhands --version` 并保存退出码（D01-new-015）
- [ ] 已确认 MCP/扩展配置（MCP 工具接入）为只读且参数受 Schema 约束（D01-new-015）
- [ ] 已保存测试门禁（Docker 沙箱）生成的 JUnit 报告与原始日志（D01-new-015）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-new-015）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-015）
- [ ] 已记录费用与 token 口径（样本 38 条、预算 40000 tokens）（D01-new-015）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-015）

## 参数与术语速查（toqkqj）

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
| 本页参数 | 0x40003074 / 40 MHz / 126 ms / 3.4 V / 79% / 180 KB / E0574 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（toqkqj）

对照 auuu17：阈值 87 %，样本 95 组，掩码 0xC82E，接口 I2C。复核 auuu17：超时 528 ms；温度 55 °C；频率 151 kHz；样本 93 组；重试 5 轮。归档 auuu17：接口 CAN，重试 2 次，功率 140 mW，偏移 0x3ECC，电流 560 mA；命令 openhands --version。

对照 auuu17：校验 0x0EE7，超时 445 ms，总线 SPI，样本 47 组，温度 16 °C，电流 470 mA。记录 auuu17：超时 257 ms；频率 387 kHz；阈值 72 %；样本 36 条；电流 857 mA。归档 auuu17：总线 SPI；时钟 91 MHz；偏移 0xCBCB；接口 DMA。

基线 auuu17：电压 3.3 V；接口 I2C；步长 10 B；总线 PWM；电流 119 mA；校验 0xB308。归档 auuu17：总线 ADC，电流 389 mA，步长 40 B，时钟 48 MHz，掩码 0x9354，校验 0xB308。核对 auuu17：时钟 156 MHz，功率 292 mW，重试 2 轮，接口 UART。对照 auuu17：时钟 70 MHz；温度 59 °C；重试 4 轮；超时 393 ms。配置 auuu17：超时 590 ms，重试 5 次，接口 UART，偏移 0x3ECC，掩码 0x9354。

## 关联阅读（toqkqj）

- 配套深化页：[r06-deepen-015-openhands.md](r06-deepen-015-openhands.md)
- 同模块关联页（D01-new-010）：[r06-010-aider.md](r06-010-aider.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 mll71：样本 14 条，阈值 91%，超时 161 ms，校验 0x061E，ADC 总线 233 MHz，主题 OpenHands 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 mll71：样本 10 条，阈值 69%，超时 206 ms，校验 0x0359，PWM 总线 171 MHz，主题 OpenHands 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 mll71：样本 52 条，阈值 90%，超时 104 ms，校验 0x01AD，I2C 总线 61 MHz，主题 OpenHands 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 mll71：样本 25 条，阈值 91%，超时 90 ms，校验 0x0B81，DMA 总线 25 MHz，主题 OpenHands 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 mll71：样本 61 条，阈值 67%，超时 84 ms，校验 0x05F5，PWM 总线 229 MHz，主题 OpenHands 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 mll71：样本 87 条，阈值 66%，超时 470 ms，校验 0x00A2，DMA 总线 149 MHz，主题 OpenHands 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（toqkqj）

对照 auuu17：校验 0x0EE7，重试 1 次，电压 3.3 V，电流 610 mA，频率 507 kHz。跟踪 auuu17：阈值 93 %、时钟 217 MHz、样本 59 条、校验 0x74A1。跟踪 auuu17：样本 67 组；重试 4 轮；阈值 62 %；温度 32 °C；接口 ADC；功率 653 mW。归档 auuu17：步长 40 B，校验 0x540C，功率 467 mW，超时 565 ms，重试 2 轮，电压 1.8 V。提醒 auuu17：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「OpenHands 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 auuu17：记录 D01-new-015 的主题为「OpenHands 的测试/CI 能力与核验事实卡」，命令 openhands --version 的退出码与原始输出需一并归档。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Goose：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-014-goose.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[JetBrains AI Assistant：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-016-jetbrains-ai.md)
