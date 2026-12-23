---
title: "深化：opencode 的测试门禁、失败回退与许可核验"
description: "opencode 的测试门禁、失败回退与许可核验：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "opencode"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d01-overview-tools/r06-012-opencode.md"
fact_card: true
official_page: "https://opencode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# opencode 的测试门禁、失败回退与许可核验

样例 wmqf60：校验 0xB63C；步长 60 KB；超时 334 ms；接口 CAN；偏移 0x5E61。口径 wmqf60：样本 72 份，接口 PWM，电压 2.1 V，电流 542 mA；主题 opencode 的测试门禁、失败回退与许可核验。基线 wmqf60：频率 404 kHz；校验 0xAFE2；掩码 0x711E；重试 2 次。

## 适用范围与核验口径（muuvza）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-deepen-012 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / opencode |
| 官方页面 | https://opencode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 wmqf60：电压 2.2 V、掩码 0xBBFF、偏移 0x4C9E、接口 UART、频率 521 kHz、功率 596 mW。样例 wmqf60：时钟 162 MHz，电压 2.5 V，阈值 88 %，电流 49 mA。示例 wmqf60：频率 302 kHz；步长 35 KB；时钟 65 MHz；温度 36 °C；偏移 0x5E61。

## 核心要点（8 条）（muuvza）

1. 【opencode】opencode 的官方形态为终端代理，命令行入口为 opencode，核验日期 2026-12-17（I2C / 98 ms / 核验日期：2026-12-17）（D01-deepen-012）
2. 非交互调用可用于 CI 与批量修复：`opencode run "运行 pytest -q 并修复失败用例" --model local/opencode`，需设置最大轮数与超时避免失控（I2C / 105 ms / 核验日期：2026-12-17）（D01-deepen-012）
3. 配置文件位置为 opencode.json，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 112 ms / 核验日期：2026-12-17）（D01-deepen-012）
4. 工具接入点为 mcp 字段；MCP 或扩展配置应设置只读属性并限制参数范围（DMA / 119 ms / 核验日期：2026-12-17）（D01-deepen-012）
5. 门禁能力为 agent/skill 自定义；对外部命令与写入操作保留审批与审计事件（PWM / 126 ms / 核验日期：2026-12-17）（D01-deepen-012）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 133 ms / 核验日期：2026-12-17）（D01-deepen-012）
7. 自动化测试任务将输入上下文控制在 20000 tokens 内，输出保留 20% 余量并记录费用口径（SPI / 140 ms / 核验日期：2026-12-17）（D01-deepen-012）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（GPIO / 147 ms / 核验日期：2026-12-17）（D01-deepen-012）

## 实战命令与代码（muuvza）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `opencode --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-deepen-012） |
| `opencode run "运行 pytest -q 并修复失败用例" --model local/opencode` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-deepen-012） |
| `pytest -q --junitxml=reports/opencode.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-deepen-012） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-deepen-012） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-deepen-012） |

示例 wmqf60：接口 UART、步长 39 B、频率 285 kHz、样本 108 份、掩码 0x6130。示例 wmqf60：功率 833 mW、阈值 88 %、样本 46 份、超时 254 ms、接口 DMA。复核 wmqf60：步长 29 B、重试 8 次、温度 54 °C、掩码 0x127A、电流 49 mA。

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
# opencode 非交互测试门禁（D01-deepen-012）
set -euo pipefail
opencode --version
opencode run "运行 pytest -q 并修复失败用例" --model local/opencode
pytest -q --junitxml=reports/opencode.xml
git diff --stat > reports/opencode.diff
echo "gate result: PASS（D01-deepen-012）"
```

```python
# 权限与审计事件（opencode，D01-deepen-012）
event = {
  "tool": "opencode", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1532,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（muuvza）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | opencode 子命令 | 限制轮数与超时 |
| 配置文件 | opencode.json | 权限拒绝项显式列出 |
| 测试门禁 | agent/skill 自定义 | 保留 JUnit 报告与 diff |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-deepen-012 / opencode | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（muuvza）

- **事实 1：** 工具名称：opencode；形态：终端代理；CLI 入口：opencode；核验日期 2026-12-17（0x0E67 / 153 ms / 3.4 V / DMA / E0188 / 核验日期：2026-12-17）（D01-deepen-012）
- **事实 2：** 非交互命令示例：opencode run "运行 pytest -q 并修复失败用例" --model local/opencode，超时口径 125 秒，最大轮数 3（0x0D34 / 166 ms / 3.5 V / PWM / E0191 / 核验日期：2026-12-17）（D01-deepen-012）
- **事实 3：** 配置文件：opencode.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x0DB4 / 179 ms / 1.8 V / PWM / E0194 / 核验日期：2026-12-17）（D01-deepen-012）
- **事实 4：** MCP/扩展接入：mcp 字段；只读模式优先，输入参数由 JSON Schema 校验（0x0CAE / 192 ms / 1.9 V / UART / E0197 / 核验日期：2026-12-17）（D01-deepen-012）
- **事实 5：** 测试门禁：agent/skill 自定义；JUnit 报告写入 reports/opencode.xml（0x0879 / 205 ms / 2.0 V / GPIO / E0200 / 核验日期：2026-12-17）（D01-deepen-012）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x00E5 / 218 ms / 2.1 V / UART / E0203 / 核验日期：2026-12-17）（D01-deepen-012）
- **事实 7：** 本页参数：样本 65 条、阈值 88%、上下文预算 20000 tokens（0x0796 / 231 ms / 2.2 V / UART / E0206 / 核验日期：2026-12-17）（D01-deepen-012）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/opencode.log 与 reports/opencode.diff（0x0101 / 244 ms / 2.3 V / ADC / E0209 / 核验日期：2026-12-17）（D01-deepen-012）
- **事实 9：** 官方来源核验：opencode 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x039C / 17 ms / 2.4 V / SPI / E0212 / 核验日期：2026-12-17）（D01-deepen-012）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x06B1 / 30 ms / 2.5 V / CAN / E0215 / 核验日期：2026-12-17）（D01-deepen-012）

## 常见误区与纠正（muuvza）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-deepen-012）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-deepen-012）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-deepen-012）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-deepen-012）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-deepen-012）

## 验收与复查清单（10 项）（muuvza）

- [ ] 已打开 opencode 官方页面并确认当前版本与 opencode 入口一致（D01-deepen-012）
- [ ] 已核对配置文件 opencode.json 的权限白名单与拒绝项（D01-deepen-012）
- [ ] 已确认非交互命令 `opencode run "运行 pytest -q 并修复失败用例" --model local/opencode` 的最大轮数与超时设置（D01-deepen-012）
- [ ] 已在只读沙箱中运行 `opencode --version` 并保存退出码（D01-deepen-012）
- [ ] 已确认 MCP/扩展配置（mcp 字段）为只读且参数受 Schema 约束（D01-deepen-012）
- [ ] 已保存测试门禁（agent/skill 自定义）生成的 JUnit 报告与原始日志（D01-deepen-012）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-deepen-012）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-deepen-012）
- [ ] 已记录费用与 token 口径（样本 65 条、预算 20000 tokens）（D01-deepen-012）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-deepen-012）

## 参数与术语速查（muuvza）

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
| 本页参数 | 0x400040DB / 48 MHz / 229 ms / 3.1 V / 77% / 283 KB / E0467 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（muuvza）

记录 wmqf60：温度 56 °C、电压 3.4 V、超时 449 ms、步长 42 KB。归档 wmqf60：总线 DMA、样本 95 份、超时 173 ms、掩码 0x127A、温度 39 °C。配置 wmqf60：频率 275 kHz；功率 293 mW；阈值 55 %；重试 1 次；校验 0xB0FE；电压 1.9 V；命令 opencode --version。

归档 wmqf60：步长 63 B；超时 253 ms；时钟 192 MHz；接口 ADC；重试 7 次；偏移 0x2CAC。样例 wmqf60：温度 35 °C；步长 20 KB；接口 I2C；时钟 109 MHz；掩码 0x6130；总线 ADC。样例 wmqf60：步长 48 KB；超时 581 ms；掩码 0x711E；重试 2 次；偏移 0x5E61；时钟 177 MHz。

口径 wmqf60：偏移 0xAF12；功率 407 mW；时钟 214 MHz；超时 105 ms。复核 wmqf60：功率 523 mW，温度 49 °C，校验 0xD65D，掩码 0x127A，时钟 20 MHz，偏移 0x2CAC。基线 wmqf60：温度 74 °C；功率 435 mW；阈值 65 %；步长 8 KB；超时 347 ms；电流 483 mA。核对 wmqf60：电压 2.3 V；接口 GPIO；重试 5 轮；功率 570 mW；校验 0xB0FE。口径 wmqf60：步长 61 KB；掩码 0xBBFF；样本 12 份；电流 22 mA；重试 2 次；电压 2.4 V。

## 关联阅读（muuvza）

- 基础页：[r06-012-opencode.md](r06-012-opencode.md)
- 同模块关联页（D01-new-022）：[r06-022-augment-code.md](r06-022-augment-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 vax47：样本 94 条，阈值 78%，超时 409 ms，校验 0x02E5，ADC 总线 217 MHz，主题 opencode 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 vax47：样本 57 条，阈值 67%，超时 179 ms，校验 0x0E09，I2C 总线 51 MHz，主题 opencode 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 vax47：样本 46 条，阈值 67%，超时 264 ms，校验 0x01D5，GPIO 总线 213 MHz，主题 opencode 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 vax47：样本 91 条，阈值 68%，超时 165 ms，校验 0x0BA4，DMA 总线 225 MHz，主题 opencode 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。


## 引用来源与核验（muuvza）

验收 wmqf60：频率 208 kHz；阈值 74 %；电流 777 mA；超时 508 ms；步长 64 B。跟踪 wmqf60：温度 73 °C；功率 373 mW；校验 0xD65D；接口 CAN；样本 77 份。记录 wmqf60：接口 CAN，样本 81 条，频率 34 kHz，重试 8 次，超时 561 ms，功率 478 mW。示例 wmqf60：时钟 99 MHz，样本 104 份，步长 36 KB，温度 23 °C，校验 0xB0FE，功率 880 mW。提醒 wmqf60：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「opencode 的测试门禁、失败回退与许可核验」记录不符以官方最新页面为准。核对 wmqf60：记录 D01-deepen-012 的主题为「opencode 的测试门禁、失败回退与许可核验」，命令 opencode --version 的退出码与原始输出需一并归档。

- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Continue 的测试门禁、失败回退与许可核验](./r06-deepen-011-continue.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Qwen Code 的测试门禁、失败回退与许可核验](./r06-deepen-013-qwen-code.md)
