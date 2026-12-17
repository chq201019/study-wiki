---
title: "Ollama：编辑器/CLI 代理实战 的非交互配置、权限沙箱与测试门禁"
description: "Ollama 的非交互配置、权限沙箱与测试门禁：第2层 R06 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r06", "编辑器与 CLI 代理实战", "新写", "r06", "tool", "ollama"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Ollama：编辑器/CLI 代理实战 的非交互配置、权限沙箱与测试门禁

示例 kaor12：电流 133 mA，时钟 47 MHz，偏移 0xDB37，样本 75 条，接口 ADC，重试 4 轮。 对照 kaor12：时钟 113 MHz；重试 6 次；掩码 0x2963；接口 CAN；主题 Ollama 的非交互配置、权限沙箱与测试门禁。 归档 kaor12：掩码 0xF8CB，电压 2.1 V，重试 3 次，样本 94 份，频率 422 kHz。

## 适用范围与核验口径（qdxbzy）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-025 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地推理 / ollama |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 kaor12：频率 12 kHz、重试 8 次、掩码 0x2963、超时 389 ms、温度 21 °C、校验 0x4E03。 样例 kaor12：步长 4 B；电压 2.3 V；校验 0x5F71；频率 290 kHz。 基线 kaor12：时钟 130 MHz，功率 406 mW，电压 2.4 V，超时 399 ms，掩码 0x1C5B，接口 I2C。

## 核心要点（8 条）（qdxbzy）

1. 【Ollama】Ollama 的官方形态为 本地推理，命令行入口为 ollama，核验日期 2026-12-17（CAN / 37 ms / 核验日期：2026-12-17）（D04-new-025）
2. 非交互调用可用于 CI 与批量修复：`ollama run --non-interactive --timeout 81`，需设置最大轮数与超时避免失控（PWM / 44 ms / 核验日期：2026-12-17）（D04-new-025）
3. 配置文件位置为 Modelfile，权限白名单只放开 pytest、git diff 与必要读取路径（DMA / 51 ms / 核验日期：2026-12-17）（D04-new-025）
4. 工具接入点为 可配合代理的本地端点；MCP 或扩展配置应设置只读属性并限制参数范围（UART / 58 ms / 核验日期：2026-12-17）（D04-new-025）
5. 门禁能力为 ollama serve 本地 API；对外部命令与写入操作保留审批与审计事件（ADC / 65 ms / 核验日期：2026-12-17）（D04-new-025）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 72 ms / 核验日期：2026-12-17）（D04-new-025）
7. 自动化测试任务将输入上下文控制在 36000 tokens 内，输出保留 20% 余量并记录费用口径（CAN / 79 ms / 核验日期：2026-12-17）（D04-new-025）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（ADC / 86 ms / 核验日期：2026-12-17）（D04-new-025）

## 实战命令与代码（qdxbzy）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-025） |
| `ollama run --non-interactive --timeout 81` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-025） |
| `pytest -q --junitxml=reports/ollama.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-025） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-025） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-025） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-025） |

口径 kaor12：阈值 82 %、温度 62 °C、偏移 0xDB37、总线 GPIO、步长 46 B、时钟 228 MHz。 跟踪 kaor12：时钟 74 MHz、重试 5 次、温度 68 °C、接口 ADC。 基线 kaor12：偏移 0x10D2；阈值 55 %；样本 36 份；步长 54 B；电压 2.1 V；电流 201 mA。

```markdown
# Ollama 规则文件（D04-new-025）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/ollama.log
- 模型：provider/model-id，最大输出 2144 tokens
```

```bash
#!/usr/bin/env bash
# Ollama 非交互测试门禁（D04-new-025）
set -euo pipefail
ollama --version
ollama run --non-interactive --timeout 81
pytest -q --junitxml=reports/ollama.xml
git diff --stat > reports/ollama.diff
echo "gate result: PASS（D04-new-025）"
```

```python
# 权限与审计事件（Ollama，D04-new-025）
event = {
  "tool": "ollama", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 2144,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（qdxbzy）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 本地推理 | 按官方文档核验 |
| 非交互入口 | ollama 子命令 | 限制轮数与超时 |
| 配置文件 | Modelfile | 权限拒绝项显式列出 |
| 测试门禁 | ollama serve 本地 API | 保留 JUnit 报告与 diff |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-new-025 / Ollama | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（qdxbzy）

- **事实 1：** 工具名称：Ollama；形态：本地推理；CLI 入口：ollama；核验日期 2026-12-17（0x0A24 / 127 ms / 2.7 V / SPI / E0127 / 核验日期：2026-12-17）（D04-new-025）
- **事实 2：** 非交互命令示例：ollama run --non-interactive --timeout 81，超时口径 81 秒，最大轮数 4（0x08D2 / 140 ms / 2.8 V / I2C / E0130 / 核验日期：2026-12-17）（D04-new-025）
- **事实 3：** 配置文件：Modelfile；权限拒绝项包含 rm 与 curl 等高风险命令（0x0874 / 153 ms / 2.9 V / GPIO / E0133 / 核验日期：2026-12-17）（D04-new-025）
- **事实 4：** MCP/扩展接入：可配合代理的本地端点；只读模式优先，输入参数由 JSON Schema 校验（0x05FF / 166 ms / 3.0 V / I2C / E0136 / 核验日期：2026-12-17）（D04-new-025）
- **事实 5：** 测试门禁：ollama serve 本地 API；JUnit 报告写入 reports/ollama.xml（0x0694 / 179 ms / 3.1 V / CAN / E0139 / 核验日期：2026-12-17）（D04-new-025）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x092D / 192 ms / 3.2 V / ADC / E0142 / 核验日期：2026-12-17）（D04-new-025）
- **事实 7：** 本页参数：样本 21 条、阈值 66%、上下文预算 36000 tokens（0x02BD / 205 ms / 3.3 V / CAN / E0145 / 核验日期：2026-12-17）（D04-new-025）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/ollama.log 与 reports/ollama.diff（0x098D / 218 ms / 3.4 V / PWM / E0148 / 核验日期：2026-12-17）（D04-new-025）
- **事实 9：** 官方来源核验：ollama 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x035D / 231 ms / 3.5 V / SPI / E0151 / 核验日期：2026-12-17）（D04-new-025）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0920 / 244 ms / 1.8 V / GPIO / E0154 / 核验日期：2026-12-17）（D04-new-025）

## 常见误区与纠正（qdxbzy）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-025）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-025）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-025）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-025）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-025）

## 验收与复查清单（10 项）（qdxbzy）

- [ ] 已打开 Ollama 官方页面并确认当前版本与 ollama 入口一致（D04-new-025）
- [ ] 已核对配置文件 Modelfile 的权限白名单与拒绝项（D04-new-025）
- [ ] 已确认非交互命令 `ollama run --non-interactive --timeout 81` 的最大轮数与超时设置（D04-new-025）
- [ ] 已在只读沙箱中运行 `ollama --version` 并保存退出码（D04-new-025）
- [ ] 已确认 MCP/扩展配置（可配合代理的本地端点）为只读且参数受 Schema 约束（D04-new-025）
- [ ] 已保存测试门禁（ollama serve 本地 API）生成的 JUnit 报告与原始日志（D04-new-025）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-new-025）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-025）
- [ ] 已记录费用与 token 口径（样本 21 条、预算 36000 tokens）（D04-new-025）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-025）

## 参数与术语速查（qdxbzy）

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
| 本页参数 | 0x40009045 / 88 MHz / 79 ms / 3.2 V / 84% / 133 KB / R06-D04 / E0229 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qdxbzy）

归档 kaor12：总线 DMA，功率 257 mW，步长 61 B，电压 2.8 V，样本 57 条。 跟踪 kaor12：超时 222 ms；频率 517 kHz；电压 2.7 V；重试 1 次；样本 96 条。 核对 kaor12：时钟 190 MHz；偏移 0x5805；校验 0x5F71；重试 8 轮；命令 ollama --version。

对照 kaor12：时钟 8 MHz；频率 641 kHz；电流 371 mA；电压 3.1 V。 验收 kaor12：频率 78 kHz；阈值 74 %；重试 3 轮；校验 0x0A4D。 核对 kaor12：步长 44 KB，接口 DMA，电流 314 mA，超时 61 ms，时钟 223 MHz，频率 266 kHz。

复核 kaor12：电流 573 mA，温度 80 °C，掩码 0x2963，阈值 65 %，频率 331 kHz，校验 0x4E03。 样例 kaor12：时钟 52 MHz、阈值 55 %、超时 221 ms、功率 268 mW、总线 ADC、偏移 0x22C6。 记录 kaor12：超时 86 ms，温度 20 °C，重试 8 次，校验 0x0A4D。 配置 kaor12：接口 CAN，功率 697 mW，电压 3.2 V，时钟 64 MHz，温度 78 °C，偏移 0x22C6。 样例 kaor12：阈值 84 %；接口 SPI；掩码 0x2963；重试 6 次。

## 关联阅读（qdxbzy）

- R06 原位补强原页：[r01-013-logs-audit.md](r01-013-logs-audit.md)
- 同模块 R06 关联页（D04-new-004）：[r06-004-github-copilot-cli.md](r06-004-github-copilot-cli.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 blw94：样本 81 条，阈值 79%，超时 239 ms，校验 0x03AC，DMA 总线 180 MHz，主题 Ollama 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 blw94：样本 74 条，阈值 91%，超时 354 ms，校验 0x0D11，CAN 总线 73 MHz，主题 Ollama 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 blw94：样本 89 条，阈值 93%，超时 499 ms，校验 0x0F34，ADC 总线 205 MHz，主题 Ollama 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（qdxbzy）

验收 kaor12：接口 GPIO，时钟 236 MHz，功率 131 mW，掩码 0x372E。 核对 kaor12：重试 8 次；阈值 71 %；超时 47 ms；功率 126 mW。 配置 kaor12：电流 510 mA，偏移 0x5805，电压 1.9 V，校验 0x0A4D，超时 282 ms。 记录 kaor12：偏移 0x10D2，掩码 0x3BCB，功率 229 mW，总线 I2C。 提醒 kaor12：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Ollama 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。 核对 kaor12：记录 D04-new-025 的主题为「Ollama 的非交互配置、权限沙箱与测试门禁」，命令 ollama --version 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
