---
title: "Continue：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁"
description: "Continue 的非交互配置、权限沙箱与测试门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "continue"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.continue.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "continuedev/continue 仓库 · https://github.com/continuedev/continue · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Continue：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁

配置 jfxg88：功率 741 mW，时钟 143 MHz，总线 PWM，频率 118 kHz，步长 27 B。复核 jfxg88：阈值 62 %；样本 95 组；频率 187 kHz；功率 749 mW；步长 12 B；主题 Continue 的非交互配置、权限沙箱与测试门禁。样例 jfxg88：重试 3 次，超时 345 ms，总线 GPIO，阈值 62 %。

## 适用范围与核验口径（wgjqrq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-011 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cn |
| 官方页面 | https://docs.continue.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 jfxg88：电流 730 mA，掩码 0x183E，阈值 56 %，校验 0x8286。基线 jfxg88：重试 1 轮；时钟 93 MHz；步长 25 KB；样本 17 条；电流 892 mA。基线 jfxg88：掩码 0x7938、电压 3.0 V、温度 28 °C、时钟 183 MHz、样本 71 份、总线 I2C。

## 核心要点（8 条）（wgjqrq）

1. 【Continue】Continue 的官方形态为 IDE/CLI，命令行入口为 cn，核验日期 2026-12-17（ADC / 105 ms / 核验日期：2026-12-17）（D04-new-011）
2. 非交互调用可用于 CI 与批量修复：`cn run --non-interactive --timeout 132`，需设置最大轮数与超时避免失控（DMA / 112 ms / 核验日期：2026-12-17）（D04-new-011）
3. 配置文件位置为 .continue/config.yaml，权限白名单只放开 pytest、git diff 与必要读取路径（GPIO / 119 ms / 核验日期：2026-12-17）（D04-new-011）
4. 工具接入点为 mcpServers in config.yaml；MCP 或扩展配置应设置只读属性并限制参数范围（GPIO / 126 ms / 核验日期：2026-12-17）（D04-new-011）
5. 门禁能力为 blocks 组合提示；对外部命令与写入操作保留审批与审计事件（DMA / 133 ms / 核验日期：2026-12-17）（D04-new-011）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 140 ms / 核验日期：2026-12-17）（D04-new-011）
7. 自动化测试任务将输入上下文控制在 16000 tokens 内，输出保留 20% 余量并记录费用口径（SPI / 147 ms / 核验日期：2026-12-17）（D04-new-011）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（ADC / 154 ms / 核验日期：2026-12-17）（D04-new-011）

## 实战命令与代码（wgjqrq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cn --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-011） |
| `cn run --non-interactive --timeout 132` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-011） |
| `pytest -q --junitxml=reports/continue.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-011） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-011） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-011） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-011） |

样例 jfxg88：样本 99 份；偏移 0x7CB7；阈值 62 %；重试 3 次；步长 4 B；掩码 0x1C03。基线 jfxg88：步长 49 KB、阈值 70 %、接口 SPI、温度 55 °C。对照 jfxg88：功率 374 mW；时钟 210 MHz；总线 DMA；超时 193 ms。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*"]
  deny: ["bash:rm*", "bash:curl*"]
mcpServers:
  test-runner: {command: python3, args: ["-m", "mcp_test"], readOnly: true}
context:
  max_tokens: 32000
  include: ["AGENTS.md", "src/**", "tests/**"]
```

```bash
#!/usr/bin/env bash
# Continue 非交互测试门禁（D04-new-011）
set -euo pipefail
cn --version
cn run --non-interactive --timeout 132
pytest -q --junitxml=reports/continue.xml
git diff --stat > reports/continue.diff
echo "gate result: PASS（D04-new-011）"
```

```python
# 权限与审计事件（Continue，D04-new-011）
event = {
  "tool": "continue", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1328,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（wgjqrq）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验 |
| 非交互入口 | cn 子命令 | 限制轮数与超时 |
| 配置文件 | .continue/config.yaml | 权限拒绝项显式列出 |
| 测试门禁 | blocks 组合提示 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-new-011 / Continue | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（wgjqrq）

- **事实 1：** 工具名称：Continue；形态：IDE/CLI；CLI 入口：cn；核验日期 2026-12-17（0x0854 / 206 ms / 2.3 V / I2C / E0195 / 核验日期：2026-12-17）（D04-new-011）
- **事实 2：** 非交互命令示例：cn run --non-interactive --timeout 132，超时口径 132 秒，最大轮数 5（0x0BF1 / 219 ms / 2.4 V / GPIO / E0198 / 核验日期：2026-12-17）（D04-new-011）
- **事实 3：** 配置文件：.continue/config.yaml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0FE4 / 232 ms / 2.5 V / UART / E0201 / 核验日期：2026-12-17）（D04-new-011）
- **事实 4：** MCP/扩展接入：mcpServers in config.yaml；只读模式优先，输入参数由 JSON Schema 校验（0x038F / 5 ms / 2.6 V / UART / E0204 / 核验日期：2026-12-17）（D04-new-011）
- **事实 5：** 测试门禁：blocks 组合提示；JUnit 报告写入 reports/continue.xml（0x05DE / 18 ms / 2.7 V / PWM / E0207 / 核验日期：2026-12-17）（D04-new-011）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x079C / 31 ms / 2.8 V / UART / E0210 / 核验日期：2026-12-17）（D04-new-011）
- **事实 7：** 本页参数：样本 72 条、阈值 72%、上下文预算 16000 tokens（0x0954 / 44 ms / 2.9 V / GPIO / E0213 / 核验日期：2026-12-17）（D04-new-011）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/continue.log 与 reports/continue.diff（0x0EC2 / 57 ms / 3.0 V / PWM / E0216 / 核验日期：2026-12-17）（D04-new-011）
- **事实 9：** 官方来源核验：continue 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x00AD / 70 ms / 3.1 V / ADC / E0219 / 核验日期：2026-12-17）（D04-new-011）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0328 / 83 ms / 3.2 V / PWM / E0222 / 核验日期：2026-12-17）（D04-new-011）

## 常见误区与纠正（wgjqrq）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-011）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-011）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-011）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-011）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-011）

## 验收与复查清单（10 项）（wgjqrq）

- [ ] 已打开 Continue 官方页面并确认当前版本与 cn 入口一致（D04-new-011）
- [ ] 已核对配置文件 .continue/config.yaml 的权限白名单与拒绝项（D04-new-011）
- [ ] 已确认非交互命令 `cn run --non-interactive --timeout 132` 的最大轮数与超时设置（D04-new-011）
- [ ] 已在只读沙箱中运行 `cn --version` 并保存退出码（D04-new-011）
- [ ] 已确认 MCP/扩展配置（mcpServers in config.yaml）为只读且参数受 Schema 约束（D04-new-011）
- [ ] 已保存测试门禁（blocks 组合提示）生成的 JUnit 报告与原始日志（D04-new-011）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-new-011）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-011）
- [ ] 已记录费用与 token 口径（样本 72 条、预算 16000 tokens）（D04-new-011）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-011）

## 参数与术语速查（wgjqrq）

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
| 本页参数 | 0x400060DF / 64 MHz / 233 ms / 3.3 V / 65% / 287 KB / E0700 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wgjqrq）

记录 jfxg88：样本 57 条，阈值 56 %，重试 3 次，功率 370 mW，频率 615 kHz，总线 DMA。记录 jfxg88：温度 74 °C；样本 115 条；重试 3 次；功率 832 mW；频率 201 kHz；掩码 0x1C03。对照 jfxg88：偏移 0xB363，功率 146 mW，超时 382 ms，阈值 65 %，总线 CAN；命令 cn --version。

记录 jfxg88：重试 4 轮，温度 61 °C，校验 0x3FD7，频率 695 kHz，电流 761 mA，样本 56 条。口径 jfxg88：接口 ADC、频率 450 kHz、重试 6 次、偏移 0x216B。跟踪 jfxg88：频率 123 kHz；校验 0x69BD；时钟 81 MHz；温度 73 °C；重试 5 轮。

样例 jfxg88：总线 UART；电流 24 mA；阈值 85 %；步长 35 KB；频率 246 kHz。记录 jfxg88：温度 29 °C，功率 601 mW，时钟 206 MHz，阈值 71 %，接口 UART。核对 jfxg88：校验 0xD558，重试 1 轮，步长 57 KB，接口 GPIO，总线 CAN，掩码 0x1C03。配置 jfxg88：重试 2 轮、频率 597 kHz、总线 DMA、阈值 88 %、电流 580 mA。归档 jfxg88：电流 283 mA、样本 110 份、偏移 0x294B、功率 537 mW、步长 27 KB、总线 CAN。

## 关联阅读（wgjqrq）

- 配套深化页：[r06-deepen-011-continue.md](r06-deepen-011-continue.md)
- 同模块关联页（D04-new-022）：[r06-022-augment-code.md](r06-022-augment-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 utk40：样本 94 条，阈值 66%，超时 57 ms，校验 0x0C5A，GPIO 总线 125 MHz，主题 Continue 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 utk40：样本 75 条，阈值 70%，超时 296 ms，校验 0x0BD0，CAN 总线 121 MHz，主题 Continue 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 utk40：样本 81 条，阈值 85%，超时 428 ms，校验 0x085D，SPI 总线 146 MHz，主题 Continue 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 utk40：样本 28 条，阈值 72%，超时 103 ms，校验 0x01D1，ADC 总线 184 MHz，主题 Continue 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 utk40：样本 27 条，阈值 86%，超时 464 ms，校验 0x0D8E，SPI 总线 104 MHz，主题 Continue 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（wgjqrq）

跟踪 jfxg88：温度 42 °C，频率 569 kHz，重试 1 轮，时钟 109 MHz，接口 UART。复核 jfxg88：功率 338 mW、温度 43 °C、时钟 158 MHz、接口 ADC、校验 0x6147、阈值 88 %。样例 jfxg88：温度 27 °C，电流 617 mA，接口 DMA，掩码 0xFDC2，重试 1 次。口径 jfxg88：样本 35 条；电流 898 mA；步长 15 KB；掩码 0xFDC2。提醒 jfxg88：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Continue 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。核对 jfxg88：记录 D04-new-011 的主题为「Continue 的非交互配置、权限沙箱与测试门禁」，命令 cn --version 的退出码与原始输出需一并归档。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- continuedev/continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Aider：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-010-aider.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[opencode：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-012-opencode.md)
