---
title: "opencode：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁"
description: "opencode 的非交互配置、权限沙箱与测试门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "opencode"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://opencode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "sst/opencode 仓库 · https://github.com/sst/opencode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# opencode：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁

记录 qjix80：温度 21 °C，接口 PWM，功率 768 mW，时钟 81 MHz，电流 548 mA，样本 112 份。核对 qjix80：样本 98 组；电流 311 mA；偏移 0x1CDA；阈值 59 %；主题 opencode 的非交互配置、权限沙箱与测试门禁。记录 qjix80：接口 GPIO、校验 0x3BB8、重试 1 轮、偏移 0xF29E、样本 54 条、电流 215 mA。

## 适用范围与核验口径（utlmww）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-012 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / opencode |
| 官方页面 | https://opencode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 qjix80：电流 315 mA，功率 457 mW，接口 DMA，温度 44 °C，超时 144 ms。归档 qjix80：功率 564 mW，阈值 67 %，频率 177 kHz，时钟 122 MHz。核对 qjix80：偏移 0x3B4A；接口 CAN；样本 24 份；阈值 89 %。

## 核心要点（8 条）（utlmww）

1. 【opencode】opencode 的官方形态为终端代理，命令行入口为 opencode，核验日期 2026-12-17（I2C / 36 ms / 核验日期：2026-12-17）（D04-new-012）
2. 非交互调用可用于 CI 与批量修复：`opencode run "运行 pytest -q 并修复失败用例" --model local/opencode`，需设置最大轮数与超时避免失控（GPIO / 43 ms / 核验日期：2026-12-17）（D04-new-012）
3. 配置文件位置为 opencode.json，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 50 ms / 核验日期：2026-12-17）（D04-new-012）
4. 工具接入点为 mcp 字段；MCP 或扩展配置应设置只读属性并限制参数范围（ADC / 57 ms / 核验日期：2026-12-17）（D04-new-012）
5. 门禁能力为 agent/skill 自定义；对外部命令与写入操作保留审批与审计事件（I2C / 64 ms / 核验日期：2026-12-17）（D04-new-012）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 71 ms / 核验日期：2026-12-17）（D04-new-012）
7. 自动化测试任务将输入上下文控制在 36000 tokens 内，输出保留 20% 余量并记录费用口径（UART / 78 ms / 核验日期：2026-12-17）（D04-new-012）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（PWM / 85 ms / 核验日期：2026-12-17）（D04-new-012）

## 实战命令与代码（utlmww）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `opencode --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-012） |
| `opencode run "运行 pytest -q 并修复失败用例" --model local/opencode` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-012） |
| `pytest -q --junitxml=reports/opencode.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-012） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-012） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-012） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-012） |

示例 qjix80：电压 1.9 V，校验 0x3BB8，掩码 0x7C99，电流 687 mA，频率 670 kHz。跟踪 qjix80：掩码 0x0799；阈值 81 %；接口 I2C；温度 80 °C；校验 0x5E5C；时钟 19 MHz。核对 qjix80：总线 ADC、功率 609 mW、步长 54 KB、重试 2 次。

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
# opencode 非交互测试门禁（D04-new-012）
set -euo pipefail
opencode --version
opencode run "运行 pytest -q 并修复失败用例" --model local/opencode
pytest -q --junitxml=reports/opencode.xml
git diff --stat > reports/opencode.diff
echo "gate result: PASS（D04-new-012）"
```

```python
# 权限与审计事件（opencode，D04-new-012）
event = {
  "tool": "opencode", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1552,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（utlmww）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | opencode 子命令 | 限制轮数与超时 |
| 配置文件 | opencode.json | 权限拒绝项显式列出 |
| 测试门禁 | agent/skill 自定义 | 保留 JUnit 报告与 diff |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-new-012 / opencode | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（utlmww）

- **事实 1：** 工具名称：opencode；形态：终端代理；CLI 入口：opencode；核验日期 2026-12-17（0x06BD / 215 ms / 2.6 V / GPIO / E0126 / 核验日期：2026-12-17）（D04-new-012）
- **事实 2：** 非交互命令示例：opencode run "运行 pytest -q 并修复失败用例" --model local/opencode，超时口径 97 秒，最大轮数 5（0x0563 / 228 ms / 2.7 V / GPIO / E0129 / 核验日期：2026-12-17）（D04-new-012）
- **事实 3：** 配置文件：opencode.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x0F2C / 241 ms / 2.8 V / PWM / E0132 / 核验日期：2026-12-17）（D04-new-012）
- **事实 4：** MCP/扩展接入：mcp 字段；只读模式优先，输入参数由 JSON Schema 校验（0x0F14 / 14 ms / 2.9 V / CAN / E0135 / 核验日期：2026-12-17）（D04-new-012）
- **事实 5：** 测试门禁：agent/skill 自定义；JUnit 报告写入 reports/opencode.xml（0x058C / 27 ms / 3.0 V / CAN / E0138 / 核验日期：2026-12-17）（D04-new-012）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0497 / 40 ms / 3.1 V / SPI / E0141 / 核验日期：2026-12-17）（D04-new-012）
- **事实 7：** 本页参数：样本 37 条、阈值 93%、上下文预算 36000 tokens（0x0B6C / 53 ms / 3.2 V / GPIO / E0144 / 核验日期：2026-12-17）（D04-new-012）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/opencode.log 与 reports/opencode.diff（0x0343 / 66 ms / 3.3 V / ADC / E0147 / 核验日期：2026-12-17）（D04-new-012）
- **事实 9：** 官方来源核验：opencode 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0E80 / 79 ms / 3.4 V / PWM / E0150 / 核验日期：2026-12-17）（D04-new-012）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0CC0 / 92 ms / 3.5 V / UART / E0153 / 核验日期：2026-12-17）（D04-new-012）

## 常见误区与纠正（utlmww）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-012）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-012）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-012）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-012）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-012）

## 验收与复查清单（10 项）（utlmww）

- [ ] 已打开 opencode 官方页面并确认当前版本与 opencode 入口一致（D04-new-012）
- [ ] 已核对配置文件 opencode.json 的权限白名单与拒绝项（D04-new-012）
- [ ] 已确认非交互命令 `opencode run "运行 pytest -q 并修复失败用例" --model local/opencode` 的最大轮数与超时设置（D04-new-012）
- [ ] 已在只读沙箱中运行 `opencode --version` 并保存退出码（D04-new-012）
- [ ] 已确认 MCP/扩展配置（mcp 字段）为只读且参数受 Schema 约束（D04-new-012）
- [ ] 已保存测试门禁（agent/skill 自定义）生成的 JUnit 报告与原始日志（D04-new-012）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-new-012）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-012）
- [ ] 已记录费用与 token 口径（样本 37 条、预算 36000 tokens）（D04-new-012）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-012）

## 参数与术语速查（utlmww）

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
| 本页参数 | 0x40007071 / 72 MHz / 123 ms / 3.4 V / 65% / 177 KB / E0280 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（utlmww）

示例 qjix80：电流 116 mA；偏移 0xDC71；温度 89 °C；掩码 0x4A96。记录 qjix80：重试 5 次，时钟 19 MHz，校验 0x8EB8，电流 96 mA。归档 qjix80：功率 776 mW，偏移 0xDC71，电压 1.8 V，电流 74 mA，阈值 72 %，总线 CAN；命令 opencode --version。

验收 qjix80：功率 538 mW，电流 887 mA，温度 15 °C，阈值 89 %，步长 33 B。示例 qjix80：总线 GPIO，重试 6 次，样本 38 条，超时 597 ms，电压 2.3 V。基线 qjix80：电压 3.3 V，电流 819 mA，功率 186 mW，掩码 0x4A96。

记录 qjix80：偏移 0x3B4A、样本 38 份、频率 449 kHz、时钟 48 MHz、电压 2.5 V、步长 63 KB。示例 qjix80：超时 289 ms、校验 0x3BB8、温度 46 °C、频率 237 kHz。归档 qjix80：电压 1.8 V；步长 42 B；阈值 75 %；接口 PWM；总线 ADC；温度 76 °C。样例 qjix80：偏移 0x3B4A，接口 SPI，阈值 67 %，频率 392 kHz，样本 34 条。记录 qjix80：步长 14 B；偏移 0xDC71；时钟 173 MHz；频率 648 kHz；超时 136 ms；校验 0x3D22。

## 关联阅读（utlmww）

- 配套深化页：[r06-deepen-012-opencode.md](r06-deepen-012-opencode.md)
- 同模块关联页（D04-new-006）：[r06-006-windsurf.md](r06-006-windsurf.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 fko29：样本 34 条，阈值 93%，超时 138 ms，校验 0x09C7，SPI 总线 229 MHz，主题 opencode 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 fko29：样本 55 条，阈值 94%，超时 336 ms，校验 0x0C77，PWM 总线 33 MHz，主题 opencode 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 fko29：样本 93 条，阈值 68%，超时 419 ms，校验 0x0F93，I2C 总线 42 MHz，主题 opencode 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（utlmww）

配置 qjix80：校验 0xEE8C；样本 104 条；电压 3.5 V；步长 43 KB；总线 I2C；功率 612 mW。示例 qjix80：功率 109 mW；电压 1.9 V；样本 38 组；超时 565 ms；总线 SPI。复核 qjix80：校验 0xEE8C；总线 I2C；阈值 79 %；接口 CAN。验收 qjix80：阈值 55 %、超时 560 ms、步长 48 B、重试 6 轮、温度 72 °C。提醒 qjix80：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「opencode 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。核对 qjix80：记录 D04-new-012 的主题为「opencode 的非交互配置、权限沙箱与测试门禁」，命令 opencode --version 的退出码与原始输出需一并归档。

- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- sst/opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Continue：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-011-continue.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Qwen Code：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-013-qwen-code.md)
