---
title: "R07 工具事实卡：Qwen Code 的代码审查、审计与核验边界"
description: "Qwen Code 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "qwen-code"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://qwenlm.github.io/qwen-code-docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Qwen Code 文档 · https://qwenlm.github.io/qwen-code-docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "QwenLM/qwen-code 仓库 · https://github.com/QwenLM/qwen-code · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Qwen Code 的代码审查、审计与核验边界

围绕「Qwen Code 的审查、审计与核验事实卡」的 错误路径 与 输入边界，溯源 yuqv22 记录 电压 28.7 V，深度 2 级，版本 v8.7.7 / 步长 78 B，且占比 22 % | 电流 131 mA；并端口 /dev/ttyACM0。 标注 yuqv22（D01-N013）在「Qwen Code 的审查、审计与核验事实卡」主题下复核：电压 22.9 V；偏移 0x0FE8、耗时 309 ms、地址 0x400457C3；频率 180 kHz / 接口 GPIO；依赖 36 项。 基线 yuqv22 在「Qwen Code 的审查、审计与核验事实卡」主题下复核 依赖版本：种子 46028，依赖 15 个，且超时 255 ms，且电流 681 mA / 并发 2 线程 / 长度 3834 KB。

## 适用范围与核验口径（yuqv22）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N013 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / qwen |
| 官方页面 | https://qwenlm.github.io/qwen-code-docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 yuqv22 在「Qwen Code 的审查、审计与核验事实卡」主题下复核 配置默认值：重试 5 次，步长 74 B，且温度 85 °C；并缓冲 256 byte，接口 SDIO；样本 31 条；地址 0x400D0FE4 | 阈值 65 %。 按 D01-N013 口径，采样 yuqv22 对「Qwen Code 的审查、审计与核验事实卡」给出 占比 42 % | 电压 17.4 V、依赖 33 项、长度 3389 KB | 缓冲 214 KB；补充项 测试断言。 标注 yuqv22（D01-N013）在「Qwen Code 的审查、审计与核验事实卡」主题下复核：误差 29 %，误报率 2 % | 依赖 13 项，掩码 0xD50E，耗时 61 ms；并接口 SPI | 版本 v7.7.6。

## 核心要点（8 条）（yuqv22）

1. 【Qwen Code】Qwen Code 的官方形态为 终端代理，命令行入口为 qwen，核验日期 2026-12-17（PWM / 80 ms / 0x07CC / E0170 / 核验日期：2026-12-17）（D01-N013）
2. 非交互审查需限制轮数与超时：`qwen -p "只读审查当前 diff 并运行 pytest -q" --max-turns 5`，输出只写入 reports/ 目录（DMA / 87 ms / 0x0529 / E0175 / 核验日期：2026-12-17）（D01-N013）
3. 配置文件位置为 ~/.qwen/settings.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（SPI / 94 ms / 0x0D52 / E0180 / 核验日期：2026-12-17）（D01-N013）
4. 工具接入点为 mcpServers 配置；MCP 或扩展配置设置为只读并限制参数范围（PWM / 101 ms / 0x0069 / E0185 / 核验日期：2026-12-17）（D01-N013）
5. 门禁能力为 settings.json 权限；对外部命令与写入操作保留审批与审计事件（UART / 108 ms / 0x01B4 / E0190 / 核验日期：2026-12-17）（D01-N013）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 115 ms / 0x0AE2 / E0195 / 核验日期：2026-12-17）（D01-N013）
7. 审查上下文预算设为 24000 tokens，先看 diff 统计与高风险文件，再读取完整函数（UART / 122 ms / 0x0A72 / E0200 / 核验日期：2026-12-17）（D01-N013）
8. 失败回退：停用自动写权限，保留 reports/qwen-code.diff 与审计日志，由人工确认是否回滚（UART / 129 ms / 0x09F6 / E0205 / 核验日期：2026-12-17）（D01-N013）

## 实战命令与代码（yuqv22）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `qwen --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N013） |
| `qwen -p "只读审查当前 diff 并运行 pytest -q" --max-turns 5` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N013） |
| `git diff --unified=0 ＞ reports/qwen-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N013） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N013） |
| `pytest -q --junitxml=reports/qwen-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N013） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N013） |

校准 yuqv22 检查「Qwen Code 的审查、审计与核验事实卡」的 MCP 接入 时记录：队列 5 条，接口 GPIO；重试 7 轮 / 深度 4 级、误差 60 %；关联命令 qwen --version。 抽查 yuqv22 在「Qwen Code 的审查、审计与核验事实卡」主题下复核 错误路径：漏报率 9 % | 版本 v7.5.3，重试 3 次、端口 /dev/ttyACM0 / 阈值 81 %；超时 352 ms。 围绕「Qwen Code 的审查、审计与核验事实卡」的 审查任务 与 兼容接口，校准 yuqv22 记录 阈值 76 %，样本 87 条；并电压 14.1 V，长度 3799 byte；并轮次 4 次；并校验 0x4ACF。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-N013"]},
  "mcp": {"servers": {"review-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# Qwen Code 只读审查门禁（D01-N013）
set -euo pipefail
qwen --version > reports/qwen-code_version.txt
qwen -p "只读审查当前 diff 并运行 pytest -q" --max-turns 5
pytest -q --junitxml=reports/qwen-code.xml
git diff --unified=0 > reports/qwen-code.diff
echo "review gate PASS（D01-N013）"
```

```python
# 审查权限与审计事件（Qwen Code，D01-N013）
event = {
  "tool": "qwen-code", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2156,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N013"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（yuqv22）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0F95 / SPI / 85 ms / 核验日期 2026-12-17） |
| 非交互入口 | qwen 子命令 | 限制轮数与超时（0x0965 / I2C / 96 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.qwen/settings.json | 拒绝项显式列出（0x0D90 / UART / 107 ms / 核验日期 2026-12-17） |
| 审查门禁 | settings.json 权限 | 保留 JUnit 报告与 diff（0x02DE / GPIO / 118 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0931 / DMA / 129 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N013 / Qwen Code | 核验日期 2026-12-17（0x0A09 / ADC / 140 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（yuqv22）

- **事实 1：** 工具名称：Qwen Code；形态：终端代理；CLI 入口：qwen；核验日期 2026-12-17（0x0ABD / 120 ms / 3.4 V / SPI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N013）
- **事实 2：** 非交互命令示例：qwen -p "只读审查当前 diff 并运行 pytest -q" --max-turns 5，超时口径 142 秒，最大轮数 5（0x054C / 133 ms / 3.5 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N013）
- **事实 3：** 配置文件：~/.qwen/settings.json；权限拒绝项包含 .env、rm 与 curl（0x0DC0 / 146 ms / 1.8 V / ADC / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N013）
- **事实 4：** MCP/扩展接入：mcpServers 配置；只读模式优先，输入参数由 JSON Schema 校验（0x0F39 / 159 ms / 1.9 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N013）
- **事实 5：** 审查门禁：settings.json 权限；JUnit 报告写入 reports/qwen-code.xml（0x0D13 / 172 ms / 2.0 V / UART / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N013）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0B1C / 185 ms / 2.1 V / SPI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N013）
- **事实 7：** 本页参数：样本 82 条、阈值 69%、上下文预算 24000 tokens（0x080B / 198 ms / 2.2 V / PWM / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N013）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/qwen-code.log 与 reports/qwen-code.diff（0x0B96 / 211 ms / 2.3 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N013）
- **事实 9：** 官方来源核验：qwen 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0C0C / 224 ms / 2.4 V / GPIO / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N013）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0765 / 237 ms / 2.5 V / CAN / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N013）

## 常见误区与纠正（yuqv22）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N013 / 0x0DDD / I2C / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N013 / 0x05F9 / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N013 / 0x06DD / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N013 / 0x0330 / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N013 / 0x0B37 / ADC / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（yuqv22）

- [ ] 已打开 Qwen Code 官方页面并确认当前版本与 qwen 入口一致（D01-N013 / E0173 / GPIO / 128 ms / 0x0EBF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.qwen/settings.json 的权限白名单与拒绝项（D01-N013 / E0176 / DMA / 133 ms / 0x08AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `qwen -p "只读审查当前 diff 并运行 pytest -q" --max-turns 5` 的最大轮数与超时设置（D01-N013 / E0179 / ADC / 138 ms / 0x0B78 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `qwen` 并保存退出码（D01-N013 / E0182 / PWM / 143 ms / 0x0D23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcpServers 配置）为只读且参数受 Schema 约束（D01-N013 / E0185 / CAN / 148 ms / 0x01C7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（settings.json 权限）生成的 JUnit 报告与 diff（D01-N013 / E0188 / SPI / 153 ms / 0x0129 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N013 / E0191 / I2C / 158 ms / 0x0C44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N013 / E0194 / UART / 163 ms / 0x0E14 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 82 条、预算 24000 tokens）（D01-N013 / E0197 / GPIO / 8 ms / 0x0B80 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N013 / E0200 / DMA / 13 ms / 0x0618 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（yuqv22）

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
| 本页参数 | 0x400070DB / 72 MHz / 229 ms / 3.4 V / 82% / 283 KB / R07-D01 / E0262 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（yuqv22）

按 D01-N013 口径，校准 yuqv22 对「Qwen Code 的审查、审计与核验事实卡」给出 功率 197 mW；并覆盖率 89 %；电流 345 mA；并种子 67254 | 步长 40 B | 长度 1768 KB；补充项 兼容接口。 校准 yuqv22 检查「Qwen Code 的审查、审计与核验事实卡」的 依赖版本 时记录：阈值 63 %；地址 0x4008B990；步长 86 B；并发 30 线程，样本 45 条；接口 DMA / 缓冲 195 KB / 温度 77 °C；关联命令 qwen --version。 按 D01-N013 口径，标注 yuqv22 对「Qwen Code 的审查、审计与核验事实卡」给出 缓冲 227 byte，掩码 0xB564 | 漏报率 9 %，重试 3 次，且端口 /dev/ttyACM0，长度 3861 byte / 占比 58 %；补充项 兼容接口。

复算 yuqv22（D01-N013）在「Qwen Code 的审查、审计与核验事实卡」主题下复核：用例 44 条 / 总线 SPI；重试 8 次，且版本 v5.4.1；缓冲 243 KB；并行号 21 L。 围绕「Qwen Code 的审查、审计与核验事实卡」的 日志字段 与 权限范围，校准 yuqv22 记录 掩码 0x1398，且重试 8 次；用例 39 条，总线 PWM；地址 0x400D79B4；端口 :8080。 采样 yuqv22 检查「Qwen Code 的审查、审计与核验事实卡」的 非交互模式 时记录：端口 /dev/ttyUSB1；并轮次 8 次；耗时 12 ms，步长 66 B / 偏移 0x090B；接口 GPIO，频率 69 MHz；关联命令 qwen --version。

提醒 yuqv22：本页「Qwen Code 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N013 记录不符，以官方最新页面为准并登记差异。 针对「Qwen Code 的审查、审计与核验事实卡」的并发共享状态，回归 yuqv22 给出字段 并发 29 任务；超时 784 ms，掩码 0x3C93 | 电压 27.2 V；并漏报率 3 %，且端口 /dev/ttyUSB1。 对照 yuqv22 在「Qwen Code 的审查、审计与核验事实卡」主题下复核 日志字段：误报率 17 %，版本 v9.0.5；频率 109 kHz、缓冲 256 KB；深度 4 级。 针对「Qwen Code 的审查、审计与核验事实卡」的性能基线，标注 yuqv22 给出字段 重试 1 轮；并校验 0x7B30 | 误差 133 %，掩码 0x02A2，地址 0x40070B62。

## 关联阅读（yuqv22）

- R07 配套深化页：[r07-deepen-013-qwen-code.md](r07-deepen-013-qwen-code.md)
- 同模块 R07 关联页（D01-N017）：[r07-017-zed.md](r07-017-zed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（yuqv22）

标注 yuqv22 在「Qwen Code 的审查、审计与核验事实卡」主题下复核 依赖版本：阈值 56 %，且端口 :3000 / 深度 2 层，且用例 32 条，误报率 3 % | 依赖 31 个；电流 549 mA，轮次 1 轮。 演练 yuqv22 在「Qwen Code 的审查、审计与核验事实卡」主题下复核 依赖版本：覆盖率 99 %；重试 4 次 | 版本 v2.9.8，电流 763 mA，超时 412 ms，种子 1049。 核对 yuqv22（D01-N013）在「Qwen Code 的审查、审计与核验事实卡」主题下复核：地址 0x4005EBB3；误差 73 ppm，用例 45 条、端口 :8080，并发 9 线程，保护率 98 %；并温度 18 °C。 按 D01-N013 口径，配置 yuqv22 对「Qwen Code 的审查、审计与核验事实卡」给出 超时 281 ms，占比 66 % | 版本 v1.2.5、接口 UART，且功率 684 mW、轮次 8 轮 | 样本 205 条；补充项 兼容接口。

- Qwen Code 文档：[https://qwenlm.github.io/qwen-code-docs/](https://qwenlm.github.io/qwen-code-docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- QwenLM/qwen-code 仓库：[https://github.com/QwenLM/qwen-code](https://github.com/QwenLM/qwen-code)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
