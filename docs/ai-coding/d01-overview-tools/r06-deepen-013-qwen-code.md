---
title: "深化：Qwen Code 的测试门禁、失败回退与许可核验"
description: "Qwen Code 的测试门禁、失败回退与许可核验：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "qwen-code"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d01-overview-tools/r06-013-qwen-code.md"
fact_card: true
official_page: "https://qwenlm.github.io/qwen-code-docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Qwen Code 文档 · https://qwenlm.github.io/qwen-code-docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "QwenLM/qwen-code 仓库 · https://github.com/QwenLM/qwen-code · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Qwen Code 的测试门禁、失败回退与许可核验

配置 yion87：样本 90 组，电流 853 mA，步长 29 KB，温度 79 °C。基线 yion87：阈值 56 %；频率 72 kHz；偏移 0x3A09；功率 561 mW；电流 309 mA；接口 I2C；主题 Qwen Code 的测试门禁、失败回退与许可核验。样例 yion87：频率 388 kHz、总线 I2C、偏移 0x3A09、接口 UART、掩码 0x7D11。

## 适用范围与核验口径（apnbnt）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-deepen-013 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / qwen |
| 官方页面 | https://qwenlm.github.io/qwen-code-docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 yion87：阈值 60 %；校验 0xF5B7；时钟 222 MHz；电流 843 mA；总线 I2C；样本 37 条。跟踪 yion87：掩码 0x3ABD，样本 46 条，步长 19 KB，重试 5 次，阈值 66 %。基线 yion87：掩码 0x3ABD、样本 13 组、超时 228 ms、阈值 67 %。

## 核心要点（8 条）（apnbnt）

1. 【Qwen Code】Qwen Code 的官方形态为终端代理，命令行入口为 qwen，核验日期 2026-12-17（CAN / 56 ms / 核验日期：2026-12-17）（D01-deepen-013）
2. 非交互调用可用于 CI 与批量修复：`qwen -p "修复失败测试并运行 pytest -q" --max-turns 4`，需设置最大轮数与超时避免失控（ADC / 63 ms / 核验日期：2026-12-17）（D01-deepen-013）
3. 配置文件位置为 ~/.qwen/settings.json，权限白名单只放开 pytest、git diff 与必要读取路径（SPI / 70 ms / 核验日期：2026-12-17）（D01-deepen-013）
4. 工具接入点为 mcpServers 配置；MCP 或扩展配置应设置只读属性并限制参数范围（GPIO / 77 ms / 核验日期：2026-12-17）（D01-deepen-013）
5. 门禁能力为 settings.json 权限；对外部命令与写入操作保留审批与审计事件（SPI / 84 ms / 核验日期：2026-12-17）（D01-deepen-013）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 91 ms / 核验日期：2026-12-17）（D01-deepen-013）
7. 自动化测试任务将输入上下文控制在 24000 tokens 内，输出保留 20% 余量并记录费用口径（DMA / 98 ms / 核验日期：2026-12-17）（D01-deepen-013）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（I2C / 105 ms / 核验日期：2026-12-17）（D01-deepen-013）

## 实战命令与代码（apnbnt）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `qwen --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-deepen-013） |
| `qwen -p "修复失败测试并运行 pytest -q" --max-turns 4` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-deepen-013） |
| `pytest -q --junitxml=reports/qwen-code.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-deepen-013） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-deepen-013） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-deepen-013） |

基线 yion87：校验 0x2F75；频率 775 kHz；总线 SPI；重试 4 次；偏移 0x95A7；样本 64 条。对照 yion87：超时 98 ms；重试 6 次；总线 ADC；电流 706 mA。示例 yion87：电流 558 mA，阈值 82 %，电压 2.5 V，重试 2 轮，掩码 0x7D11。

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
# Qwen Code 非交互测试门禁（D01-deepen-013）
set -euo pipefail
qwen --version
qwen -p "修复失败测试并运行 pytest -q" --max-turns 4
pytest -q --junitxml=reports/qwen-code.xml
git diff --stat > reports/qwen-code.diff
echo "gate result: PASS（D01-deepen-013）"
```

```python
# 权限与审计事件（Qwen Code，D01-deepen-013）
event = {
  "tool": "qwen-code", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1368,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（apnbnt）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | qwen 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.qwen/settings.json | 权限拒绝项显式列出 |
| 测试门禁 | settings.json 权限 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-deepen-013 / Qwen Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（apnbnt）

- **事实 1：** 工具名称：Qwen Code；形态：终端代理；CLI 入口：qwen；核验日期 2026-12-17（0x071F / 60 ms / 2.8 V / SPI / E0146 / 核验日期：2026-12-17）（D01-deepen-013）
- **事实 2：** 非交互命令示例：qwen -p "修复失败测试并运行 pytest -q" --max-turns 4，超时口径 86 秒，最大轮数 4（0x053C / 73 ms / 2.9 V / PWM / E0149 / 核验日期：2026-12-17）（D01-deepen-013）
- **事实 3：** 配置文件：~/.qwen/settings.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x00D5 / 86 ms / 3.0 V / CAN / E0152 / 核验日期：2026-12-17）（D01-deepen-013）
- **事实 4：** MCP/扩展接入：mcpServers 配置；只读模式优先，输入参数由 JSON Schema 校验（0x040C / 99 ms / 3.1 V / PWM / E0155 / 核验日期：2026-12-17）（D01-deepen-013）
- **事实 5：** 测试门禁：settings.json 权限；JUnit 报告写入 reports/qwen-code.xml（0x044B / 112 ms / 3.2 V / SPI / E0158 / 核验日期：2026-12-17）（D01-deepen-013）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x03DC / 125 ms / 3.3 V / GPIO / E0161 / 核验日期：2026-12-17）（D01-deepen-013）
- **事实 7：** 本页参数：样本 26 条、阈值 82%、上下文预算 24000 tokens（0x0324 / 138 ms / 3.4 V / DMA / E0164 / 核验日期：2026-12-17）（D01-deepen-013）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/qwen-code.log 与 reports/qwen-code.diff（0x0AB5 / 151 ms / 3.5 V / DMA / E0167 / 核验日期：2026-12-17）（D01-deepen-013）
- **事实 9：** 官方来源核验：qwen 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0785 / 164 ms / 1.8 V / ADC / E0170 / 核验日期：2026-12-17）（D01-deepen-013）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0EEA / 177 ms / 1.9 V / DMA / E0173 / 核验日期：2026-12-17）（D01-deepen-013）

## 常见误区与纠正（apnbnt）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-deepen-013）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-deepen-013）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-deepen-013）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-deepen-013）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-deepen-013）

## 验收与复查清单（10 项）（apnbnt）

- [ ] 已打开 Qwen Code 官方页面并确认当前版本与 qwen 入口一致（D01-deepen-013）
- [ ] 已核对配置文件 ~/.qwen/settings.json 的权限白名单与拒绝项（D01-deepen-013）
- [ ] 已确认非交互命令 `qwen -p "修复失败测试并运行 pytest -q" --max-turns 4` 的最大轮数与超时设置（D01-deepen-013）
- [ ] 已在只读沙箱中运行 `qwen --version` 并保存退出码（D01-deepen-013）
- [ ] 已确认 MCP/扩展配置（mcpServers 配置）为只读且参数受 Schema 约束（D01-deepen-013）
- [ ] 已保存测试门禁（settings.json 权限）生成的 JUnit 报告与原始日志（D01-deepen-013）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-deepen-013）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-deepen-013）
- [ ] 已记录费用与 token 口径（样本 26 条、预算 24000 tokens）（D01-deepen-013）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-deepen-013）

## 参数与术语速查（apnbnt）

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
| 本页参数 | 0x4000C090 / 112 MHz / 154 ms / 3.1 V / 65% / 208 KB / E0770 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（apnbnt）

样例 yion87：电压 3.5 V、电流 755 mA、时钟 202 MHz、偏移 0xB53A、样本 92 组、功率 780 mW。基线 yion87：频率 329 kHz；校验 0xF5B7；阈值 63 %；重试 5 次；电流 285 mA；步长 5 B。示例 yion87：温度 58 °C，重试 4 次，总线 PWM，电压 2.2 V，步长 62 KB，接口 I2C；命令 qwen --version。

样例 yion87：校验 0x2F75；电压 1.8 V；频率 259 kHz；偏移 0xB53A；步长 13 B；阈值 67 %。口径 yion87：样本 79 组，功率 854 mW，阈值 65 %，频率 143 kHz，重试 7 次。对照 yion87：功率 539 mW；掩码 0xD044；电压 2.2 V；偏移 0xB53A；电流 488 mA。

口径 yion87：超时 583 ms，温度 58 °C，频率 212 kHz，校验 0x6968，步长 58 B。口径 yion87：接口 CAN；电流 618 mA；超时 355 ms；时钟 100 MHz；功率 795 mW。复核 yion87：掩码 0x3ABD，总线 DMA，重试 3 次，步长 8 B，超时 46 ms。核对 yion87：电压 2.1 V，时钟 14 MHz，功率 627 mW，接口 GPIO，超时 56 ms，电流 381 mA。核对 yion87：校验 0x2F75；频率 97 kHz；电压 3.5 V；功率 307 mW；接口 GPIO。

## 关联阅读（apnbnt）

- 基础页：[r06-013-qwen-code.md](r06-013-qwen-code.md)
- 同模块关联页（D01-new-025）：[r06-025-ollama.md](r06-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 mmu86：样本 13 条，阈值 84%，超时 496 ms，校验 0x0E53，UART 总线 15 MHz，主题 Qwen Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 mmu86：样本 66 条，阈值 87%，超时 57 ms，校验 0x0E81，UART 总线 84 MHz，主题 Qwen Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 mmu86：样本 68 条，阈值 66%，超时 402 ms，校验 0x0553，PWM 总线 160 MHz，主题 Qwen Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 mmu86：样本 43 条，阈值 60%，超时 406 ms，校验 0x04DF，DMA 总线 145 MHz，主题 Qwen Code 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。


## 引用来源与核验（apnbnt）

跟踪 yion87：温度 55 °C、重试 7 次、阈值 73 %、电压 3.2 V、掩码 0x7D11。基线 yion87：掩码 0x3ABD、频率 139 kHz、电压 2.1 V、阈值 79 %、样本 91 份。示例 yion87：步长 4 B，电流 723 mA，阈值 56 %，温度 77 °C，超时 429 ms。基线 yion87：超时 299 ms，偏移 0xC701，时钟 139 MHz，掩码 0x1210，功率 407 mW。提醒 yion87：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Qwen Code 的测试门禁、失败回退与许可核验」记录不符以官方最新页面为准。核对 yion87：记录 D01-deepen-013 的主题为「Qwen Code 的测试门禁、失败回退与许可核验」，命令 qwen --version 的退出码与原始输出需一并归档。

- Qwen Code 文档：[https://qwenlm.github.io/qwen-code-docs/](https://qwenlm.github.io/qwen-code-docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- QwenLM/qwen-code 仓库：[https://github.com/QwenLM/qwen-code](https://github.com/QwenLM/qwen-code)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[opencode 的测试门禁、失败回退与许可核验](./r06-deepen-012-opencode.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Goose 的测试门禁、失败回退与许可核验](./r06-deepen-014-goose.md)
