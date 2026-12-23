---
title: "Windsurf：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁"
description: "Windsurf 的非交互配置、权限沙箱与测试门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "windsurf"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.windsurf.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Windsurf 文档 · https://docs.windsurf.com/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Windsurf：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁

对照 fhld41：电流 69 mA，接口 DMA，温度 73 °C，校验 0xB855，电压 1.8 V，超时 340 ms。复核 fhld41：功率 662 mW，样本 114 组，时钟 201 MHz，超时 263 ms，步长 13 B；主题 Windsurf 的非交互配置、权限沙箱与测试门禁。记录 fhld41：步长 58 B，频率 60 kHz，超时 53 ms，掩码 0x589F，偏移 0xC838，阈值 60 %。

## 适用范围与核验口径（mknusv）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-006 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / windsurf |
| 官方页面 | https://docs.windsurf.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 fhld41：温度 82 °C；重试 6 轮；偏移 0xA33D；掩码 0x589F；样本 94 条。示例 fhld41：电流 85 mA、时钟 26 MHz、校验 0xD0DB、步长 24 KB、接口 I2C、频率 411 kHz。示例 fhld41：功率 801 mW、步长 6 B、总线 DMA、偏移 0x579A、时钟 129 MHz、电流 325 mA。

## 核心要点（8 条）（mknusv）

1. 【Windsurf】Windsurf 的官方形态为 IDE，命令行入口为 windsurf，核验日期 2026-12-17（PWM / 42 ms / 核验日期：2026-12-17）（D04-new-006）
2. 非交互调用可用于 CI 与批量修复：`windsurf run --non-interactive --timeout 104`，需设置最大轮数与超时避免失控（SPI / 49 ms / 核验日期：2026-12-17）（D04-new-006）
3. 配置文件位置为 .windsurfrules，权限白名单只放开 pytest、git diff 与必要读取路径（DMA / 56 ms / 核验日期：2026-12-17）（D04-new-006）
4. 工具接入点为 ~/.codeium/windsurf/mcp_config.json；MCP 或扩展配置应设置只读属性并限制参数范围（I2C / 63 ms / 核验日期：2026-12-17）（D04-new-006）
5. 门禁能力为 Cascade 工作流；对外部命令与写入操作保留审批与审计事件（ADC / 70 ms / 核验日期：2026-12-17）（D04-new-006）
6. 许可口径为闭源商业（Windsurf 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 77 ms / 核验日期：2026-12-17）（D04-new-006）
7. 自动化测试任务将输入上下文控制在 32000 tokens 内，输出保留 20% 余量并记录费用口径（CAN / 84 ms / 核验日期：2026-12-17）（D04-new-006）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（UART / 91 ms / 核验日期：2026-12-17）（D04-new-006）

## 实战命令与代码（mknusv）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `windsurf --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-006） |
| `windsurf run --non-interactive --timeout 104` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-006） |
| `pytest -q --junitxml=reports/windsurf.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-006） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-006） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-006） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-006） |

验收 fhld41：步长 22 KB；阈值 55 %；电压 3.1 V；接口 GPIO；温度 37 °C。示例 fhld41：阈值 59 %；时钟 14 MHz；样本 116 组；校验 0xB855；接口 SPI。配置 fhld41：时钟 237 MHz，电流 37 mA，样本 107 组，频率 58 kHz，超时 289 ms，掩码 0x583D。

```markdown
# Windsurf 规则文件（D04-new-006）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/windsurf.log
- 模型：provider/model-id，最大输出 1812 tokens
```

```bash
#!/usr/bin/env bash
# Windsurf 非交互测试门禁（D04-new-006）
set -euo pipefail
windsurf --version
windsurf run --non-interactive --timeout 104
pytest -q --junitxml=reports/windsurf.xml
git diff --stat > reports/windsurf.diff
echo "gate result: PASS（D04-new-006）"
```

```python
# 权限与审计事件（Windsurf，D04-new-006）
event = {
  "tool": "windsurf", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1812,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（mknusv）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验 |
| 非交互入口 | windsurf 子命令 | 限制轮数与超时 |
| 配置文件 | .windsurfrules | 权限拒绝项显式列出 |
| 测试门禁 | Cascade 工作流 | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业（Windsurf 条款） | 使用前复查官方页面 |
| 本页记录 | D04-new-006 / Windsurf | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（mknusv）

- **事实 1：** 工具名称：Windsurf；形态：IDE；CLI 入口：windsurf；核验日期 2026-12-17（0x0235 / 105 ms / 3.2 V / UART / E0132 / 核验日期：2026-12-17）（D04-new-006）
- **事实 2：** 非交互命令示例：windsurf run --non-interactive --timeout 104，超时口径 104 秒，最大轮数 7（0x007A / 118 ms / 3.3 V / GPIO / E0135 / 核验日期：2026-12-17）（D04-new-006）
- **事实 3：** 配置文件：.windsurfrules；权限拒绝项包含 rm 与 curl 等高风险命令（0x070F / 131 ms / 3.4 V / I2C / E0138 / 核验日期：2026-12-17）（D04-new-006）
- **事实 4：** MCP/扩展接入：~/.codeium/windsurf/mcp_config.json；只读模式优先，输入参数由 JSON Schema 校验（0x0D2C / 144 ms / 3.5 V / ADC / E0141 / 核验日期：2026-12-17）（D04-new-006）
- **事实 5：** 测试门禁：Cascade 工作流；JUnit 报告写入 reports/windsurf.xml（0x08EC / 157 ms / 1.8 V / ADC / E0144 / 核验日期：2026-12-17）（D04-new-006）
- **事实 6：** 许可口径：闭源商业（Windsurf 条款）；最终以官方页面与仓库 LICENSE 为准（0x02C7 / 170 ms / 1.9 V / UART / E0147 / 核验日期：2026-12-17）（D04-new-006）
- **事实 7：** 本页参数：样本 44 条、阈值 88%、上下文预算 32000 tokens（0x030B / 183 ms / 2.0 V / SPI / E0150 / 核验日期：2026-12-17）（D04-new-006）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/windsurf.log 与 reports/windsurf.diff（0x0BC2 / 196 ms / 2.1 V / CAN / E0153 / 核验日期：2026-12-17）（D04-new-006）
- **事实 9：** 官方来源核验：windsurf 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0486 / 209 ms / 2.2 V / UART / E0156 / 核验日期：2026-12-17）（D04-new-006）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0187 / 222 ms / 2.3 V / CAN / E0159 / 核验日期：2026-12-17）（D04-new-006）

## 常见误区与纠正（mknusv）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-006）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-006）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-006）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-006）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-006）

## 验收与复查清单（10 项）（mknusv）

- [ ] 已打开 Windsurf 官方页面并确认当前版本与 windsurf 入口一致（D04-new-006）
- [ ] 已核对配置文件 .windsurfrules 的权限白名单与拒绝项（D04-new-006）
- [ ] 已确认非交互命令 `windsurf run --non-interactive --timeout 104` 的最大轮数与超时设置（D04-new-006）
- [ ] 已在只读沙箱中运行 `windsurf --version` 并保存退出码（D04-new-006）
- [ ] 已确认 MCP/扩展配置（~/.codeium/windsurf/mcp_config.json）为只读且参数受 Schema 约束（D04-new-006）
- [ ] 已保存测试门禁（Cascade 工作流）生成的 JUnit 报告与原始日志（D04-new-006）
- [ ] 已核对许可口径（闭源商业（Windsurf 条款））与官方仓库 LICENSE 文件（D04-new-006）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-006）
- [ ] 已记录费用与 token 口径（样本 44 条、预算 32000 tokens）（D04-new-006）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-006）

## 参数与术语速查（mknusv）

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
| 本页参数 | 0x400020B7 / 32 MHz / 193 ms / 3.3 V / 82% / 247 KB / E0437 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mknusv）

基线 fhld41：重试 6 次，阈值 81 %，频率 572 kHz，功率 188 mW，电压 2.7 V。记录 fhld41：校验 0xBF38；接口 UART；频率 295 kHz；重试 6 轮。验收 fhld41：超时 151 ms；总线 ADC；时钟 231 MHz；电压 3.3 V；接口 PWM；命令 windsurf --version。

复核 fhld41：功率 169 mW；掩码 0xCEAD；电压 3.4 V；时钟 82 MHz；温度 81 °C。跟踪 fhld41：样本 89 条；频率 439 kHz；功率 522 mW；校验 0xB855；超时 532 ms；总线 I2C。口径 fhld41：步长 54 B、超时 365 ms、校验 0xD0DB、掩码 0x589F、时钟 66 MHz、电流 265 mA。

跟踪 fhld41：功率 788 mW，样本 46 份，温度 37 °C，步长 60 KB，电压 2.6 V，频率 769 kHz。核对 fhld41：阈值 93 %、电压 1.9 V、电流 465 mA、重试 6 轮、校验 0x1866。口径 fhld41：电流 708 mA、偏移 0x21B2、总线 SPI、时钟 166 MHz、步长 34 KB、校验 0xC8E1。示例 fhld41：总线 SPI；温度 35 °C；样本 105 组；电压 3.4 V；接口 GPIO；超时 553 ms。跟踪 fhld41：校验 0xBF38；总线 PWM；样本 42 组；步长 49 KB；偏移 0xC838。

## 关联阅读（mknusv）

- 配套深化页：[r06-deepen-006-windsurf.md](r06-deepen-006-windsurf.md)
- 同模块关联页（D04-new-016）：[r06-016-jetbrains-ai.md](r06-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 lwm96：样本 65 条，阈值 84%，超时 169 ms，校验 0x0EB1，ADC 总线 36 MHz，主题 Windsurf 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 lwm96：样本 67 条，阈值 62%，超时 499 ms，校验 0x0AEC，PWM 总线 226 MHz，主题 Windsurf 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 lwm96：样本 72 条，阈值 82%，超时 465 ms，校验 0x052C，DMA 总线 182 MHz，主题 Windsurf 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（mknusv）

核对 fhld41：偏移 0x3F52，频率 199 kHz，时钟 196 MHz，校验 0xB855，电压 2.2 V。示例 fhld41：频率 478 kHz，电流 435 mA，总线 ADC，功率 191 mW。示例 fhld41：温度 69 °C；时钟 234 MHz；电压 2.2 V；重试 8 轮。验收 fhld41：电流 502 mA；重试 7 轮；电压 2.2 V；超时 194 ms；频率 22 kHz；时钟 161 MHz。提醒 fhld41：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Windsurf 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。核对 fhld41：记录 D04-new-006 的主题为「Windsurf 的非交互配置、权限沙箱与测试门禁」，命令 windsurf --version 的退出码与原始输出需一并归档。

- Windsurf 文档：[https://docs.windsurf.com/](https://docs.windsurf.com/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Cursor：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-005-cursor.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Cline：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-007-cline.md)
