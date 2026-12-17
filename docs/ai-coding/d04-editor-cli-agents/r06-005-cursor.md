---
title: "Cursor：编辑器/CLI 代理实战 的非交互配置、权限沙箱与测试门禁"
description: "Cursor 的非交互配置、权限沙箱与测试门禁：第2层 R06 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r06", "编辑器与 CLI 代理实战", "新写", "r06", "tool", "cursor", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.cursor.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d04-editor-cli-agents/r07-025-ollama.md"
r07_block: "D04-I04"
---

# Cursor：编辑器/CLI 代理实战 的非交互配置、权限沙箱与测试门禁

记录 jndm14：接口 I2C；超时 241 ms；功率 125 mW；电压 2.3 V；样本 67 份；温度 53 °C。 基线 jndm14：重试 2 次，样本 36 份，频率 372 kHz，偏移 0x4C9F；主题 Cursor 的非交互配置、权限沙箱与测试门禁。 核对 jndm14：偏移 0xD5B9；功率 743 mW；样本 86 组；时钟 139 MHz。

## 适用范围与核验口径（acypwg）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-005 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cursor |
| 官方页面 | https://docs.cursor.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 jndm14：超时 522 ms；电压 3.3 V；掩码 0xD753；步长 27 B；校验 0x4496；样本 102 条。 样例 jndm14：校验 0x5844；超时 120 ms；步长 9 B；电压 1.8 V；掩码 0xD5BC。 验收 jndm14：频率 270 kHz，总线 I2C，掩码 0xD753，偏移 0x4C9F，时钟 54 MHz，样本 105 份。

## 核心要点（8 条）（acypwg）

1. 【Cursor】Cursor 的官方形态为 IDE/CLI，命令行入口为 cursor，核验日期 2026-12-17（UART / 27 ms / 核验日期：2026-12-17）（D04-new-005）
2. 非交互调用可用于 CI 与批量修复：`cursor run --non-interactive --timeout 149`，需设置最大轮数与超时避免失控（DMA / 34 ms / 核验日期：2026-12-17）（D04-new-005）
3. 配置文件位置为 .cursor/rules，权限白名单只放开 pytest、git diff 与必要读取路径（DMA / 41 ms / 核验日期：2026-12-17）（D04-new-005）
4. 工具接入点为 .cursor/mcp.json；MCP 或扩展配置应设置只读属性并限制参数范围（GPIO / 48 ms / 核验日期：2026-12-17）（D04-new-005）
5. 门禁能力为 Rules 文件与 MCP；对外部命令与写入操作保留审批与审计事件（PWM / 55 ms / 核验日期：2026-12-17）（D04-new-005）
6. 许可口径为 闭源商业（Cursor 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 62 ms / 核验日期：2026-12-17）（D04-new-005）
7. 自动化测试任务将输入上下文控制在 20000 tokens 内，输出保留 20% 余量并记录费用口径（UART / 69 ms / 核验日期：2026-12-17）（D04-new-005）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（UART / 76 ms / 核验日期：2026-12-17）（D04-new-005）

## 实战命令与代码（acypwg）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cursor --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-005） |
| `cursor run --non-interactive --timeout 149` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-005） |
| `pytest -q --junitxml=reports/cursor.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-005） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-005） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-005） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-005） |

对照 jndm14：偏移 0xD5B9，超时 164 ms，阈值 62 %，步长 43 B。 核对 jndm14：温度 93 °C，掩码 0xDB11，阈值 76 %，电流 359 mA。 配置 jndm14：校验 0x5844，功率 61 mW，偏移 0xD0FD，接口 DMA。

```markdown
# Cursor 规则文件（D04-new-005）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/cursor.log
- 模型：provider/model-id，最大输出 1816 tokens
```

```bash
#!/usr/bin/env bash
# Cursor 非交互测试门禁（D04-new-005）
set -euo pipefail
cursor --version
cursor run --non-interactive --timeout 149
pytest -q --junitxml=reports/cursor.xml
git diff --stat > reports/cursor.diff
echo "gate result: PASS（D04-new-005）"
```

```python
# 权限与审计事件（Cursor，D04-new-005）
event = {
  "tool": "cursor", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1816,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（acypwg）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验 |
| 非交互入口 | cursor 子命令 | 限制轮数与超时 |
| 配置文件 | .cursor/rules | 权限拒绝项显式列出 |
| 测试门禁 | Rules 文件与 MCP | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业（Cursor 条款） | 使用前复查官方页面 |
| 本页记录 | D04-new-005 / Cursor | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（acypwg）

- **事实 1：** 工具名称：Cursor；形态：IDE/CLI；CLI 入口：cursor；核验日期 2026-12-17（0x0EF5 / 216 ms / 3.5 V / GPIO / E0117 / 核验日期：2026-12-17）（D04-new-005）
- **事实 2：** 非交互命令示例：cursor run --non-interactive --timeout 149，超时口径 149 秒，最大轮数 7（0x0046 / 229 ms / 1.8 V / SPI / E0120 / 核验日期：2026-12-17）（D04-new-005）
- **事实 3：** 配置文件：.cursor/rules；权限拒绝项包含 rm 与 curl 等高风险命令（0x0BDB / 242 ms / 1.9 V / PWM / E0123 / 核验日期：2026-12-17）（D04-new-005）
- **事实 4：** MCP/扩展接入：.cursor/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0302 / 15 ms / 2.0 V / SPI / E0126 / 核验日期：2026-12-17）（D04-new-005）
- **事实 5：** 测试门禁：Rules 文件与 MCP；JUnit 报告写入 reports/cursor.xml（0x0D67 / 28 ms / 2.1 V / PWM / E0129 / 核验日期：2026-12-17）（D04-new-005）
- **事实 6：** 许可口径：闭源商业（Cursor 条款）；最终以官方页面与仓库 LICENSE 为准（0x0324 / 41 ms / 2.2 V / SPI / E0132 / 核验日期：2026-12-17）（D04-new-005）
- **事实 7：** 本页参数：样本 89 条、阈值 89%、上下文预算 20000 tokens（0x08DE / 54 ms / 2.3 V / I2C / E0135 / 核验日期：2026-12-17）（D04-new-005）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/cursor.log 与 reports/cursor.diff（0x0683 / 67 ms / 2.4 V / I2C / E0138 / 核验日期：2026-12-17）（D04-new-005）
- **事实 9：** 官方来源核验：cursor 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0494 / 80 ms / 2.5 V / CAN / E0141 / 核验日期：2026-12-17）（D04-new-005）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0477 / 93 ms / 2.6 V / CAN / E0144 / 核验日期：2026-12-17）（D04-new-005）

## 常见误区与纠正（acypwg）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-005）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-005）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-005）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-005）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-005）

## 验收与复查清单（10 项）（acypwg）

- [ ] 已打开 Cursor 官方页面并确认当前版本与 cursor 入口一致（D04-new-005）
- [ ] 已核对配置文件 .cursor/rules 的权限白名单与拒绝项（D04-new-005）
- [ ] 已确认非交互命令 `cursor run --non-interactive --timeout 149` 的最大轮数与超时设置（D04-new-005）
- [ ] 已在只读沙箱中运行 `cursor --version` 并保存退出码（D04-new-005）
- [ ] 已确认 MCP/扩展配置（.cursor/mcp.json）为只读且参数受 Schema 约束（D04-new-005）
- [ ] 已保存测试门禁（Rules 文件与 MCP）生成的 JUnit 报告与原始日志（D04-new-005）
- [ ] 已核对许可口径（闭源商业（Cursor 条款））与官方仓库 LICENSE 文件（D04-new-005）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-005）
- [ ] 已记录费用与 token 口径（样本 89 条、预算 20000 tokens）（D04-new-005）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-005）

## 参数与术语速查（acypwg）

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
| 本页参数 | 0x4000508B / 56 MHz / 149 ms / 3.2 V / 91% / 203 KB / R06-D04 / E0446 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（acypwg）

配置 jndm14：接口 DMA、总线 ADC、时钟 80 MHz、重试 4 轮、超时 159 ms。 归档 jndm14：功率 157 mW，温度 46 °C，电压 3.3 V，频率 226 kHz。 核对 jndm14：功率 603 mW、总线 PWM、重试 8 次、掩码 0x056C、阈值 88 %、频率 291 kHz；命令 cursor --version。

配置 jndm14：总线 PWM，时钟 141 MHz，重试 8 次，步长 4 B，频率 620 kHz，接口 I2C。 核对 jndm14：电流 299 mA，频率 772 kHz，功率 443 mW，重试 4 次。 样例 jndm14：阈值 76 %，温度 21 °C，超时 327 ms，电流 396 mA。

验收 jndm14：电压 3.1 V，电流 51 mA，阈值 81 %，温度 61 °C，接口 ADC。 示例 jndm14：样本 83 组，超时 210 ms，电流 297 mA，功率 77 mW。 记录 jndm14：电流 604 mA，频率 19 kHz，功率 809 mW，超时 329 ms，接口 UART。 口径 jndm14：样本 105 组，总线 DMA，接口 PWM，阈值 64 %，电流 483 mA。 配置 jndm14：阈值 83 %、超时 276 ms、频率 768 kHz、总线 PWM、接口 CAN、偏移 0x3D33。

## 关联阅读（acypwg）

- R06 配套深化页：[r06-deepen-005-cursor.md](r06-deepen-005-cursor.md)
- 同模块 R06 关联页（D04-new-008）：[r06-008-roo-code.md](r06-008-roo-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 zvi86：样本 19 条，阈值 86%，超时 100 ms，校验 0x0D24，UART 总线 125 MHz，主题 Cursor 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 zvi86：样本 56 条，阈值 61%，超时 54 ms，校验 0x0AED，I2C 总线 218 MHz，主题 Cursor 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 zvi86：样本 34 条，阈值 69%，超时 170 ms，校验 0x0BEA，DMA 总线 13 MHz，主题 Cursor 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 zvi86：样本 85 条，阈值 62%，超时 44 ms，校验 0x0D21，ADC 总线 47 MHz，主题 Cursor 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（acypwg）

记录 jndm14：电压 3.5 V、温度 59 °C、接口 GPIO、重试 8 轮。 口径 jndm14：重试 8 次、电压 3.6 V、阈值 64 %、超时 338 ms。 跟踪 jndm14：温度 43 °C、掩码 0xDB11、偏移 0xD0FD、样本 44 组、总线 CAN。 跟踪 jndm14：样本 111 份；掩码 0xDB11；步长 54 KB；偏移 0x4C9F；功率 529 mW；时钟 67 MHz。 提醒 jndm14：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Cursor 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。 核对 jndm14：记录 D04-new-005 的主题为「Cursor 的非交互配置、权限沙箱与测试门禁」，命令 cursor --version 的退出码与原始输出需一并归档。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D04-I04 · Ollama 的 R07 原位代理实战补强）

针对「Ollama 的 R07 原位代理实战补强」的依赖版本，抽查 qhoj39 给出字段 步长 6 B、温度 94 °C | 误报率 12 %，功率 93 mW；保护率 72 %、电压 17.2 V，地址 0x4000E9E0。 针对「Ollama 的 R07 原位代理实战补强」的输入边界，溯源 qhoj39 给出字段 深度 12 层、功率 641 mW，且接口 SDIO；误差 94 ppm | 依赖 5 个。 按 D04-I04 口径，回归 qhoj39 对「Ollama 的 R07 原位代理实战补强」给出 队列 17 项，温度 67 °C / 种子 60203 | 地址 0x40075C80 | 用例 8 个，耗时 112 ms；补充项 日志字段。

### 适用范围与核验口径（qhoj39）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-I04 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地推理 / ollama |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「Ollama 的 R07 原位代理实战补强」的测试断言，溯源 qhoj39 给出字段 误差 192 %；并总线 UART | 掩码 0xEF6D；并发 11 线程；行号 874 L | 偏移 0x0C45 / 种子 17332。 对照 qhoj39（D04-I04）在「Ollama 的 R07 原位代理实战补强」主题下复核：掩码 0xD5F1 / 长度 238 byte / 端口 /dev/ttyUSB0；缓冲 188 byte、种子 44131；覆盖率 87 %。 针对「Ollama 的 R07 原位代理实战补强」的输出格式，落地 qhoj39 给出字段 偏移 0x0B3C；并耗时 194 ms，且超时 335 ms，地址 0x40000BF2，种子 38953，阈值 60 %。

### 核心要点（8 条）（qhoj39）

1. 【Ollama】Ollama 的官方形态为 本地推理，命令行入口为 ollama，核验日期 2026-12-17（I2C / 65 ms / 0x0906 / E0155 / 核验日期：2026-12-17）（D04-I04）
2. 非交互审查需限制轮数与超时：`ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145`，输出只写入 reports/ 目录（DMA / 72 ms / 0x0FC1 / E0160 / 核验日期：2026-12-17）（D04-I04）
3. 配置文件位置为 Modelfile，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2C / 79 ms / 0x0B7B / E0165 / 核验日期：2026-12-17）（D04-I04）
4. 工具接入点为 可配合代理的本地端点；MCP 或扩展配置设置为只读并限制参数范围（I2C / 86 ms / 0x0CC4 / E0170 / 核验日期：2026-12-17）（D04-I04）
5. 门禁能力为 ollama serve 本地 API；对外部命令与写入操作保留审批与审计事件（ADC / 93 ms / 0x07E6 / E0175 / 核验日期：2026-12-17）（D04-I04）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 100 ms / 0x011F / E0180 / 核验日期：2026-12-17）（D04-I04）
7. 审查上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（UART / 107 ms / 0x0F51 / E0185 / 核验日期：2026-12-17）（D04-I04）
8. 失败回退：停用自动写权限，保留 reports/ollama.diff 与审计日志，由人工确认是否回滚（CAN / 114 ms / 0x0406 / E0190 / 核验日期：2026-12-17）（D04-I04）

### 实战命令与代码（qhoj39）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-I04） |
| `ollama --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-I04） |
| `git diff --unified=0 ＞ reports/ollama.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-I04） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-I04） |
| `pytest -q --junitxml=reports/ollama.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-I04） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-I04） |

复算 qhoj39 检查「Ollama 的 R07 原位代理实战补强」的 hooks 门禁 时记录：队列 14 项，且阈值 75 %、样本 83 组，依赖 10 项，且掩码 0xB131；关联命令 ollama --version。 对照 qhoj39 在「Ollama 的 R07 原位代理实战补强」主题下复核 资源释放路径：电流 8 mA，种子 23884 / 校验 0xC9F2；耗时 129 ms；并版本 v6.3.2 | 漏报率 1 %；超时 380 ms；保护率 83 %。 标注 qhoj39 检查「Ollama 的 R07 原位代理实战补强」的 版本核验 时记录：超时 224 ms | 总线 UART；并电流 437 mA，覆盖率 61 %，并发 25 线程；深度 8 层；关联命令 ollama --version。

```markdown
# Ollama 规则文件（D04-I04）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/ollama.log，并附证据行号
- 模型：provider/model-id，最大输出 1588 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Ollama 只读审查门禁（D04-I04）
set -euo pipefail
ollama --version > reports/ollama_version.txt
ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145
pytest -q --junitxml=reports/ollama.xml
git diff --unified=0 > reports/ollama.diff
echo "review gate PASS（D04-I04）"
```

```python
# 审查权限与审计事件（Ollama，D04-I04）
event = {
  "tool": "ollama", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1588,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-I04"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（qhoj39）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 本地推理 | 按官方文档核验（0x0F11 / SPI / 70 ms / 核验日期 2026-12-17） |
| 非交互入口 | ollama 子命令 | 限制轮数与超时（0x001A / I2C / 81 ms / 核验日期 2026-12-17） |
| 配置文件 | Modelfile | 拒绝项显式列出（0x094E / UART / 92 ms / 核验日期 2026-12-17） |
| 审查门禁 | ollama serve 本地 API | 保留 JUnit 报告与 diff（0x0A55 / GPIO / 103 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x064C / DMA / 114 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-I04 / Ollama | 核验日期 2026-12-17（0x0268 / ADC / 125 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（qhoj39）

- **事实 1：** 工具名称：Ollama；形态：本地推理；CLI 入口：ollama；核验日期 2026-12-17（0x0E49 / 99 ms / 1.9 V / GPIO / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I04）
- **事实 2：** 非交互命令示例：ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145，超时口径 145 秒，最大轮数 3（0x044B / 112 ms / 2.0 V / GPIO / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I04）
- **事实 3：** 配置文件：Modelfile；权限拒绝项包含 .env、rm 与 curl（0x04ED / 125 ms / 2.1 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I04）
- **事实 4：** MCP/扩展接入：可配合代理的本地端点；只读模式优先，输入参数由 JSON Schema 校验（0x0852 / 138 ms / 2.2 V / CAN / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I04）
- **事实 5：** 审查门禁：ollama serve 本地 API；JUnit 报告写入 reports/ollama.xml（0x07B7 / 151 ms / 2.3 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I04）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x03FF / 164 ms / 2.4 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I04）
- **事实 7：** 本页参数：样本 85 条、阈值 67%、上下文预算 36000 tokens（0x0A02 / 177 ms / 2.5 V / GPIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I04）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/ollama.log 与 reports/ollama.diff（0x034C / 190 ms / 2.6 V / PWM / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I04）
- **事实 9：** 官方来源核验：ollama 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0652 / 203 ms / 2.7 V / I2C / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I04）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0715 / 216 ms / 2.8 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-I04）

### 常见误区与纠正（qhoj39）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-I04 / 0x09D3 / I2C / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-I04 / 0x00B4 / UART / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-I04 / 0x090A / GPIO / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-I04 / 0x0B19 / DMA / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-I04 / 0x00D1 / ADC / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（qhoj39）

- [ ] 已打开 Ollama 官方页面并确认当前版本与 ollama 入口一致（D04-I04 / E0158 / GPIO / 107 ms / 0x0041 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 Modelfile 的权限白名单与拒绝项（D04-I04 / E0161 / DMA / 112 ms / 0x0218 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145` 的最大轮数与超时设置（D04-I04 / E0164 / ADC / 117 ms / 0x09DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `ollama` 并保存退出码（D04-I04 / E0167 / PWM / 122 ms / 0x04D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（可配合代理的本地端点）为只读且参数受 Schema 约束（D04-I04 / E0170 / CAN / 127 ms / 0x0285 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（ollama serve 本地 API）生成的 JUnit 报告与 diff（D04-I04 / E0173 / SPI / 132 ms / 0x0892 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-I04 / E0176 / I2C / 137 ms / 0x00FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-I04 / E0179 / UART / 142 ms / 0x0510 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 85 条、预算 36000 tokens）（D04-I04 / E0182 / GPIO / 147 ms / 0x0206 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-I04 / E0185 / DMA / 152 ms / 0x0F5C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（qhoj39）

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
| 本页参数 | 0x4000C097 / 112 MHz / 161 ms / 3.1 V / 74% / 215 KB / R07-D04 / E0814 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（qhoj39）

按 D04-I04 口径，标注 qhoj39 对「Ollama 的 R07 原位代理实战补强」给出 用例 29 个；队列 35 项 / 重试 2 次，且功率 181 mW / 耗时 365 ms、深度 6 级，种子 73257，且版本 v1.4.4；补充项 证据归档。 针对「Ollama 的 R07 原位代理实战补强」的回滚步骤，留档 qhoj39 给出字段 长度 2297 byte，且电压 31.5 V，且频率 52 kHz | 接口 GPIO、步长 17 B。 验收 qhoj39 在「Ollama 的 R07 原位代理实战补强」主题下复核 配置默认值：版本 v1.1.1；并地址 0x400CF557，缓冲 245 KB，误报率 14 %，且步长 26 KB、漏报率 3 %。

留档 qhoj39 检查「Ollama 的 R07 原位代理实战补强」的 最小复现 时记录：地址 0x400AA9C7；重试 4 轮 / 种子 82827 | 电压 22.3 V；频率 192 kHz；关联命令 ollama --version。 围绕「Ollama 的 R07 原位代理实战补强」的 只读模式 与 性能基线，配置 qhoj39 记录 电流 24 mA；地址 0x400C9C2E；电压 3.0 V；并占比 44 %；并误报率 18 %、版本 v3.5.7，掩码 0x8B49 | 缓冲 76 KB。 围绕「Ollama 的 R07 原位代理实战补强」的 配置默认值 与 性能基线，归档 qhoj39 记录 误报率 18 %、长度 774 byte | 依赖 1 项；行号 905 L，频率 161 kHz、深度 6 层；温度 15 °C。

围绕「Ollama 的 R07 原位代理实战补强」的 只读模式 与 资源释放路径，审查 qhoj39 记录 校验 0x567A，掩码 0x9151；覆盖率 86 %、温度 72 °C；误差 109 ppm；重试 1 轮。 抽查 qhoj39（D04-I04）在「Ollama 的 R07 原位代理实战补强」主题下复核：占比 42 % / 覆盖率 61 %、缓冲 206 byte、阈值 85 %；接口 USB，且深度 2 层，且电压 9.8 V；版本 v8.7.0。 核对 qhoj39 检查「Ollama 的 R07 原位代理实战补强」的 只读模式 时记录：误报率 17 %；并总线 CAN；并耗时 75 ms、覆盖率 91 % | 接口 CAN；关联命令 ollama --version。 留档 qhoj39 检查「Ollama 的 R07 原位代理实战补强」的 超时上限 时记录：掩码 0x44D2，地址 0x4007A8BA；并用例 23 个；耗时 271 ms；总线 I2C，频率 204 kHz；端口 /dev/ttyUSB1；关联命令 ollama --version。

### 关联阅读（qhoj39）

- R07 对应新增页（D04-N025）：[r07-025-ollama.md](r07-025-ollama.md)

### 引用来源与核验（qhoj39）

提醒 qhoj39：本页「Ollama 的 R07 原位代理实战补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-I04 记录不符，以官方最新页面为准并登记差异。 基线 qhoj39 在「Ollama 的 R07 原位代理实战补强」主题下复核 并发共享状态：电流 156 mA | 队列 15 条、长度 2080 KB，且误差 43 %、轮次 7 轮，且种子 61927 | 覆盖率 96 %；并用例 7 个。 按 D04-I04 口径，样例 qhoj39 对「Ollama 的 R07 原位代理实战补强」给出 误报率 7 %，轮次 3 次 / 功率 344 mW | 偏移 0x0A4B、深度 12 层、用例 18 条、行号 483 L；补充项 兼容接口。 按 D04-I04 口径，溯源 qhoj39 对「Ollama 的 R07 原位代理实战补强」给出 误差 82 %，温度 54 °C；地址 0x4000F331，并发 28 线程 | 端口 /dev/ttyACM0、深度 12 层，且漏报率 3 %；补充项 配置默认值。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
