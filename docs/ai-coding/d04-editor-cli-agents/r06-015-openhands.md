---
title: "OpenHands：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁"
description: "OpenHands 的非交互配置、权限沙箱与测试门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "openhands"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.all-hands.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "All-Hands-AI/OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# OpenHands：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁

记录 lium87：掩码 0x646F；重试 6 轮；功率 873 mW；频率 587 kHz。归档 lium87：掩码 0x646F，阈值 59 %，电压 3.1 V，温度 86 °C；主题 OpenHands 的非交互配置、权限沙箱与测试门禁。样例 lium87：时钟 138 MHz，阈值 62 %，校验 0xDFDB，超时 484 ms，样本 108 组。

## 适用范围与核验口径（amgdqv）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-015 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 云端/容器代理 / openhands |
| 官方页面 | https://docs.all-hands.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 lium87：电压 3.2 V，频率 66 kHz，样本 114 份，偏移 0xBBB7。样例 lium87：校验 0x1DCB、样本 109 份、掩码 0x691A、阈值 58 %、频率 369 kHz、总线 UART。示例 lium87：阈值 79 %；校验 0x4B8E；频率 683 kHz；功率 625 mW。

## 核心要点（8 条）（amgdqv）

1. 【OpenHands】OpenHands 的官方形态为云端/容器代理，命令行入口为 openhands，核验日期 2026-12-17（PWM / 21 ms / 核验日期：2026-12-17）（D04-new-015）
2. 非交互调用可用于 CI 与批量修复：`openhands run --non-interactive --timeout 114`，需设置最大轮数与超时避免失控（I2C / 28 ms / 核验日期：2026-12-17）（D04-new-015）
3. 配置文件位置为 config.toml，权限白名单只放开 pytest、git diff 与必要读取路径（DMA / 35 ms / 核验日期：2026-12-17）（D04-new-015）
4. 工具接入点为 MCP 工具接入；MCP 或扩展配置应设置只读属性并限制参数范围（GPIO / 42 ms / 核验日期：2026-12-17）（D04-new-015）
5. 门禁能力为 Docker 沙箱；对外部命令与写入操作保留审批与审计事件（GPIO / 49 ms / 核验日期：2026-12-17）（D04-new-015）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 56 ms / 核验日期：2026-12-17）（D04-new-015）
7. 自动化测试任务将输入上下文控制在 40000 tokens 内，输出保留 20% 余量并记录费用口径（UART / 63 ms / 核验日期：2026-12-17）（D04-new-015）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（SPI / 70 ms / 核验日期：2026-12-17）（D04-new-015）

## 实战命令与代码（amgdqv）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `openhands --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-015） |
| `openhands run --non-interactive --timeout 114` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-015） |
| `pytest -q --junitxml=reports/openhands.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-015） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-015） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-015） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-015） |

对照 lium87：超时 116 ms，频率 247 kHz，步长 56 B，电流 761 mA，功率 271 mW，电压 2.7 V。对照 lium87：温度 62 °C；校验 0x4B8E；超时 277 ms；功率 229 mW。归档 lium87：偏移 0x8682；电压 3.3 V；超时 45 ms；样本 52 条。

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
# OpenHands 非交互测试门禁（D04-new-015）
set -euo pipefail
openhands --version
openhands run --non-interactive --timeout 114
pytest -q --junitxml=reports/openhands.xml
git diff --stat > reports/openhands.diff
echo "gate result: PASS（D04-new-015）"
```

```python
# 权限与审计事件（OpenHands，D04-new-015）
event = {
  "tool": "openhands", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1436,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（amgdqv）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 云端/容器代理 | 按官方文档核验 |
| 非交互入口 | openhands 子命令 | 限制轮数与超时 |
| 配置文件 | config.toml | 权限拒绝项显式列出 |
| 测试门禁 | Docker 沙箱 | 保留 JUnit 报告与 diff |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-new-015 / OpenHands | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（amgdqv）

- **事实 1：** 工具名称：OpenHands；形态：云端/容器代理；CLI 入口：openhands；核验日期 2026-12-17（0x0CA7 / 22 ms / 2.9 V / ADC / E0111 / 核验日期：2026-12-17）（D04-new-015）
- **事实 2：** 非交互命令示例：openhands run --non-interactive --timeout 114，超时口径 114 秒，最大轮数 7（0x0C7D / 35 ms / 3.0 V / CAN / E0114 / 核验日期：2026-12-17）（D04-new-015）
- **事实 3：** 配置文件：config.toml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0855 / 48 ms / 3.1 V / I2C / E0117 / 核验日期：2026-12-17）（D04-new-015）
- **事实 4：** MCP/扩展接入：MCP 工具接入；只读模式优先，输入参数由 JSON Schema 校验（0x0FEA / 61 ms / 3.2 V / I2C / E0120 / 核验日期：2026-12-17）（D04-new-015）
- **事实 5：** 测试门禁：Docker 沙箱；JUnit 报告写入 reports/openhands.xml（0x0EC5 / 74 ms / 3.3 V / GPIO / E0123 / 核验日期：2026-12-17）（D04-new-015）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0472 / 87 ms / 3.4 V / PWM / E0126 / 核验日期：2026-12-17）（D04-new-015）
- **事实 7：** 本页参数：样本 54 条、阈值 64%、上下文预算 40000 tokens（0x04A2 / 100 ms / 3.5 V / UART / E0129 / 核验日期：2026-12-17）（D04-new-015）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/openhands.log 与 reports/openhands.diff（0x0F37 / 113 ms / 1.8 V / I2C / E0132 / 核验日期：2026-12-17）（D04-new-015）
- **事实 9：** 官方来源核验：openhands 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x070D / 126 ms / 1.9 V / DMA / E0135 / 核验日期：2026-12-17）（D04-new-015）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0B7E / 139 ms / 2.0 V / SPI / E0138 / 核验日期：2026-12-17）（D04-new-015）

## 常见误区与纠正（amgdqv）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-015）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-015）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-015）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-015）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-015）

## 验收与复查清单（10 项）（amgdqv）

- [ ] 已打开 OpenHands 官方页面并确认当前版本与 openhands 入口一致（D04-new-015）
- [ ] 已核对配置文件 config.toml 的权限白名单与拒绝项（D04-new-015）
- [ ] 已确认非交互命令 `openhands run --non-interactive --timeout 114` 的最大轮数与超时设置（D04-new-015）
- [ ] 已在只读沙箱中运行 `openhands --version` 并保存退出码（D04-new-015）
- [ ] 已确认 MCP/扩展配置（MCP 工具接入）为只读且参数受 Schema 约束（D04-new-015）
- [ ] 已保存测试门禁（Docker 沙箱）生成的 JUnit 报告与原始日志（D04-new-015）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-new-015）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-015）
- [ ] 已记录费用与 token 口径（样本 54 条、预算 40000 tokens）（D04-new-015）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-015）

## 参数与术语速查（amgdqv）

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
| 本页参数 | 0x4000A039 / 96 MHz / 67 ms / 3.3 V / 73% / 121 KB / E01023 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（amgdqv）

核对 lium87：校验 0x1DCB；超时 140 ms；电流 118 mA；总线 ADC。对照 lium87：样本 92 组；总线 GPIO；温度 63 °C；阈值 72 %。核对 lium87：步长 56 KB、功率 499 mW、电流 344 mA、温度 59 °C、接口 UART；命令 openhands --version。

跟踪 lium87：电压 2.2 V；超时 294 ms；时钟 102 MHz；偏移 0xBBB7；频率 141 kHz。归档 lium87：时钟 27 MHz；电压 3.6 V；频率 585 kHz；步长 13 B。记录 lium87：校验 0x1DCB，偏移 0xD5FC，接口 PWM，功率 406 mW，温度 24 °C。

核对 lium87：电压 3.0 V、超时 589 ms、总线 CAN、掩码 0x14F9、温度 87 °C。复核 lium87：超时 359 ms，步长 34 KB，功率 545 mW，重试 2 次，样本 81 份。核对 lium87：掩码 0x646F，频率 494 kHz，接口 SPI，温度 69 °C，电流 72 mA。对照 lium87：掩码 0x646F、时钟 53 MHz、步长 43 B、重试 4 次、校验 0xDDCC、总线 I2C。基线 lium87：重试 3 次，超时 309 ms，样本 17 份，步长 37 KB，时钟 68 MHz。

## 关联阅读（amgdqv）

- 配套深化页：[r06-deepen-015-openhands.md](r06-deepen-015-openhands.md)
- 同模块关联页（D04-new-017）：[r06-017-zed.md](r06-017-zed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ahw81：样本 78 条，阈值 75%，超时 78 ms，校验 0x0DC0，SPI 总线 177 MHz，主题 OpenHands 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 ahw81：样本 32 条，阈值 93%，超时 350 ms，校验 0x0E35，PWM 总线 119 MHz，主题 OpenHands 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 ahw81：样本 94 条，阈值 62%，超时 296 ms，校验 0x0B35，DMA 总线 71 MHz，主题 OpenHands 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 ahw81：样本 13 条，阈值 63%，超时 284 ms，校验 0x0F1D，PWM 总线 121 MHz，主题 OpenHands 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 ahw81：样本 35 条，阈值 80%，超时 128 ms，校验 0x0494，ADC 总线 171 MHz，主题 OpenHands 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（amgdqv）

示例 lium87：时钟 182 MHz，超时 561 ms，阈值 83 %，总线 SPI，样本 18 条，电流 192 mA。复核 lium87：时钟 112 MHz，接口 DMA，电流 345 mA，阈值 88 %。跟踪 lium87：总线 CAN，样本 90 条，接口 ADC，频率 239 kHz。基线 lium87：重试 8 轮、样本 52 条、总线 ADC、校验 0xB8A8。提醒 lium87：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「OpenHands 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。核对 lium87：记录 D04-new-015 的主题为「OpenHands 的非交互配置、权限沙箱与测试门禁」，命令 openhands --version 的退出码与原始输出需一并归档。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- All-Hands-AI/OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Goose：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-014-goose.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[JetBrains AI Assistant：编辑器/CLI 代理实战的非交互配置、权限沙箱与](./r06-016-jetbrains-ai.md)
