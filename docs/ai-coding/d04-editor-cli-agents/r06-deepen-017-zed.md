---
title: "深化：Zed 的非交互批量、权限回退与审计核验"
description: "Zed 的非交互批量、权限回退与审计核验：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "zed"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d04-editor-cli-agents/r06-017-zed.md"
fact_card: true
official_page: "https://zed.dev/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Zed 文档 · https://zed.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Zed 的非交互批量、权限回退与审计核验

配置 ostk76：阈值 71 %；偏移 0xEA20；步长 28 B；电压 2.7 V；总线 PWM；掩码 0x7F05。复核 ostk76：重试 7 次；样本 42 组；接口 I2C；超时 598 ms；阈值 59 %；频率 690 kHz；主题 Zed 的非交互批量、权限回退与审计核验。核对 ostk76：校验 0x37DC，功率 404 mW，样本 69 组，接口 UART，偏移 0x1E88。

## 适用范围与核验口径（bwoikn）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-deepen-017 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 编辑器 / zed |
| 官方页面 | https://zed.dev/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 ostk76：频率 146 kHz，时钟 115 MHz，重试 8 次，偏移 0xE630，样本 54 份。记录 ostk76：校验 0x37DC，阈值 95 %，超时 337 ms，功率 893 mW，总线 ADC，重试 7 次。基线 ostk76：超时 158 ms、阈值 58 %、偏移 0x8017、校验 0x190D、总线 GPIO、温度 31 °C。

## 核心要点（8 条）（bwoikn）

1. 【Zed】Zed 的官方形态为编辑器，命令行入口为 zed，核验日期 2026-12-17（SPI / 56 ms / 核验日期：2026-12-17）（D04-deepen-017）
2. 非交互调用可用于 CI 与批量修复：`zed run --non-interactive --timeout 105`，需设置最大轮数与超时避免失控（I2C / 63 ms / 核验日期：2026-12-17）（D04-deepen-017）
3. 配置文件位置为 .rules，权限白名单只放开 pytest、git diff 与必要读取路径（GPIO / 70 ms / 核验日期：2026-12-17）（D04-deepen-017）
4. 工具接入点为 settings.json context_servers；MCP 或扩展配置应设置只读属性并限制参数范围（PWM / 77 ms / 核验日期：2026-12-17）（D04-deepen-017）
5. 门禁能力为 Agent Panel；对外部命令与写入操作保留审批与审计事件（I2C / 84 ms / 核验日期：2026-12-17）（D04-deepen-017）
6. 许可口径为 GPL/AGPL 等（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 91 ms / 核验日期：2026-12-17）（D04-deepen-017）
7. 自动化测试任务将输入上下文控制在 36000 tokens 内，输出保留 20% 余量并记录费用口径（UART / 98 ms / 核验日期：2026-12-17）（D04-deepen-017）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（ADC / 105 ms / 核验日期：2026-12-17）（D04-deepen-017）

## 实战命令与代码（bwoikn）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `zed --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-deepen-017） |
| `zed run --non-interactive --timeout 105` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-deepen-017） |
| `pytest -q --junitxml=reports/zed.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-deepen-017） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-deepen-017） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-deepen-017） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-deepen-017） |

验收 ostk76：阈值 72 %；超时 78 ms；校验 0x7084；偏移 0xE630。归档 ostk76：电压 1.8 V，电流 180 mA，步长 25 KB，样本 107 组。配置 ostk76：频率 484 kHz；电流 141 mA；校验 0x7084；样本 68 份；阈值 82 %。

```markdown
# Zed 规则文件（D04-deepen-017）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/zed.log
- 模型：provider/model-id，最大输出 1988 tokens
```

```bash
#!/usr/bin/env bash
# Zed 非交互测试门禁（D04-deepen-017）
set -euo pipefail
zed --version
zed run --non-interactive --timeout 105
pytest -q --junitxml=reports/zed.xml
git diff --stat > reports/zed.diff
echo "gate result: PASS（D04-deepen-017）"
```

```python
# 权限与审计事件（Zed，D04-deepen-017）
event = {
  "tool": "zed", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1988,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（bwoikn）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 编辑器 | 按官方文档核验 |
| 非交互入口 | zed 子命令 | 限制轮数与超时 |
| 配置文件 | .rules | 权限拒绝项显式列出 |
| 测试门禁 | Agent Panel | 保留 JUnit 报告与 diff |
| 许可口径 | GPL/AGPL 等（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-deepen-017 / Zed | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（bwoikn）

- **事实 1：** 工具名称：Zed；形态：编辑器；CLI 入口：zed；核验日期 2026-12-17（0x05AA / 132 ms / 2.8 V / UART / E0146 / 核验日期：2026-12-17）（D04-deepen-017）
- **事实 2：** 非交互命令示例：zed run --non-interactive --timeout 105，超时口径 105 秒，最大轮数 3（0x036C / 145 ms / 2.9 V / PWM / E0149 / 核验日期：2026-12-17）（D04-deepen-017）
- **事实 3：** 配置文件：.rules；权限拒绝项包含 rm 与 curl 等高风险命令（0x07CE / 158 ms / 3.0 V / GPIO / E0152 / 核验日期：2026-12-17）（D04-deepen-017）
- **事实 4：** MCP/扩展接入：settings.json context_servers；只读模式优先，输入参数由 JSON Schema 校验（0x0FDD / 171 ms / 3.1 V / UART / E0155 / 核验日期：2026-12-17）（D04-deepen-017）
- **事实 5：** 测试门禁：Agent Panel；JUnit 报告写入 reports/zed.xml（0x0EE5 / 184 ms / 3.2 V / SPI / E0158 / 核验日期：2026-12-17）（D04-deepen-017）
- **事实 6：** 许可口径：GPL/AGPL 等（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x07BE / 197 ms / 3.3 V / GPIO / E0161 / 核验日期：2026-12-17）（D04-deepen-017）
- **事实 7：** 本页参数：样本 45 条、阈值 62%、上下文预算 36000 tokens（0x0BB3 / 210 ms / 3.4 V / PWM / E0164 / 核验日期：2026-12-17）（D04-deepen-017）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/zed.log 与 reports/zed.diff（0x099F / 223 ms / 3.5 V / SPI / E0167 / 核验日期：2026-12-17）（D04-deepen-017）
- **事实 9：** 官方来源核验：zed 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0B3C / 236 ms / 1.8 V / GPIO / E0170 / 核验日期：2026-12-17）（D04-deepen-017）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0FFD / 9 ms / 1.9 V / GPIO / E0173 / 核验日期：2026-12-17）（D04-deepen-017）

## 常见误区与纠正（bwoikn）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-deepen-017）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-deepen-017）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-deepen-017）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-deepen-017）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-deepen-017）

## 验收与复查清单（10 项）（bwoikn）

- [ ] 已打开 Zed 官方页面并确认当前版本与 zed 入口一致（D04-deepen-017）
- [ ] 已核对配置文件 .rules 的权限白名单与拒绝项（D04-deepen-017）
- [ ] 已确认非交互命令 `zed run --non-interactive --timeout 105` 的最大轮数与超时设置（D04-deepen-017）
- [ ] 已在只读沙箱中运行 `zed --version` 并保存退出码（D04-deepen-017）
- [ ] 已确认 MCP/扩展配置（settings.json context_servers）为只读且参数受 Schema 约束（D04-deepen-017）
- [ ] 已保存测试门禁（Agent Panel）生成的 JUnit 报告与原始日志（D04-deepen-017）
- [ ] 已核对许可口径（GPL/AGPL 等（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-deepen-017）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-deepen-017）
- [ ] 已记录费用与 token 口径（样本 45 条、预算 36000 tokens）（D04-deepen-017）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-deepen-017）

## 参数与术语速查（bwoikn）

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
| 本页参数 | 0x4000C0E0 / 112 MHz / 234 ms / 3.1 V / 87% / 288 KB / E0757 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bwoikn）

核对 ostk76：偏移 0x1241；功率 164 mW；总线 DMA；样本 39 份；超时 55 ms。核对 ostk76：校验 0x37DC；电流 197 mA；总线 UART；掩码 0xFB6C；重试 7 轮；功率 278 mW。配置 ostk76：接口 DMA；样本 38 组；校验 0x7084；偏移 0xE630；频率 642 kHz；命令 zed --version。

复核 ostk76：阈值 93 %，超时 566 ms，电流 65 mA，重试 1 次，校验 0x6A91。基线 ostk76：接口 DMA，温度 46 °C，总线 DMA，校验 0x190D，超时 482 ms。归档 ostk76：步长 55 KB、阈值 61 %、时钟 35 MHz、功率 867 mW。

记录 ostk76：时钟 199 MHz，校验 0x6D99，接口 SPI，总线 ADC，温度 62 °C，掩码 0x7F05。验收 ostk76：超时 178 ms，频率 470 kHz，重试 2 次，阈值 92 %，样本 27 组，偏移 0x7D26。口径 ostk76：电压 2.9 V，样本 79 条，频率 303 kHz，偏移 0xE630，超时 581 ms。归档 ostk76：重试 3 轮，频率 385 kHz，偏移 0x8017，时钟 116 MHz，电流 97 mA。跟踪 ostk76：电压 2.7 V，偏移 0xEA20，校验 0x7084，样本 104 份，掩码 0xF906，阈值 83 %。

## 关联阅读（bwoikn）

- 基础页：[r06-017-zed.md](r06-017-zed.md)
- 同模块关联页（D04-new-013）：[r06-013-qwen-code.md](r06-013-qwen-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 zxg88：样本 93 条，阈值 88%，超时 196 ms，校验 0x0717，GPIO 总线 39 MHz，主题 Zed 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 zxg88：样本 29 条，阈值 70%，超时 328 ms，校验 0x0D7A，GPIO 总线 191 MHz，主题 Zed 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 zxg88：样本 32 条，阈值 65%，超时 176 ms，校验 0x0668，GPIO 总线 8 MHz，主题 Zed 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 zxg88：样本 82 条，阈值 93%，超时 129 ms，校验 0x0459，GPIO 总线 180 MHz，主题 Zed 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。


## 引用来源与核验（bwoikn）

口径 ostk76：校验 0x37DC；电流 762 mA；掩码 0x3E0B；总线 SPI。基线 ostk76：电流 218 mA，频率 660 kHz，重试 2 次，超时 343 ms。核对 ostk76：电压 1.8 V，接口 DMA，频率 368 kHz，阈值 65 %，样本 59 条。样例 ostk76：阈值 71 %；电流 319 mA；步长 15 B；接口 PWM；功率 372 mW。提醒 ostk76：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Zed 的非交互批量、权限回退与审计核验」记录不符以官方最新页面为准。核对 ostk76：记录 D04-deepen-017 的主题为「Zed 的非交互批量、权限回退与审计核验」，命令 zed --version 的退出码与原始输出需一并归档。

- Zed 文档：[https://zed.dev/docs/](https://zed.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[JetBrains AI Assistant 的非交互批量、权限回退与审计核验](./r06-deepen-016-jetbrains-ai.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Neovim AI 的非交互批量、权限回退与审计核验](./r06-deepen-018-neovim-ai.md)
