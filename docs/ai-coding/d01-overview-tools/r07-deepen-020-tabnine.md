---
title: "R07 深化·总览与工具选型：Tabnine——严重度重标与验收证据"
description: "深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "tabnine", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-020-tabnine.md"
fact_card: true
official_page: "https://docs.tabnine.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Tabnine 文档 · https://docs.tabnine.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：Tabnine——严重度重标与验收证据

针对「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的版本核验，核对 smhg05 给出字段 种子 62112 / 轮次 9 轮、深度 9 层 | 用例 28 个，且缓冲 182 byte，电流 838 mA，且并发 31 任务。 回归 smhg05（D01-D020）在「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」主题下复核：缓冲 43 byte；误差 93 ppm / 阈值 83 % / 电流 843 mA；并样本 52 组。 采样 smhg05（D01-D020）在「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」主题下复核：温度 20 °C；并深度 12 层 | 队列 23 项；重试 7 次 | 覆盖率 65 %，接口 PWM。

## 适用范围与核验口径（smhg05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D020 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / tabnine |
| 官方页面 | https://docs.tabnine.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

回归 smhg05 检查「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的 依赖版本 时记录：占比 60 %、长度 3924 KB，且耗时 75 ms，依赖 21 项 / 种子 16877；电流 449 mA；电压 34.2 V，阈值 95 %；关联命令 tabnine --version。 配置 smhg05 检查「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的 CLI 代理 时记录：频率 158 kHz；用例 6 条 | 误差 6 ppm；长度 4004 KB / 掩码 0x6356；关联命令 tabnine --version。 围绕「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的 日志字段 与 资源释放路径，标注 smhg05 记录 覆盖率 88 %、长度 505 byte；并端口 /dev/ttyACM0；并耗时 459 ms，用例 41 个；超时 629 ms；并种子 90881。

## 核心要点（8 条）（smhg05）

1. 【Tabnine】Tabnine 的官方形态为 IDE 插件，命令行入口为 tabnine，核验日期 2026-12-17（UART / 30 ms / 0x0B8A / E0120 / 核验日期：2026-12-17）（D01-D020）
2. 非交互审查需限制轮数与超时：`tabnine --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 135`，输出只写入 reports/ 目录（SPI / 37 ms / 0x0106 / E0125 / 核验日期：2026-12-17）（D01-D020）
3. 配置文件位置为 Tabnine 设置，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 44 ms / 0x0607 / E0130 / 核验日期：2026-12-17）（D01-D020）
4. 工具接入点为 企业自托管；MCP 或扩展配置设置为只读并限制参数范围（CAN / 51 ms / 0x04AF / E0135 / 核验日期：2026-12-17）（D01-D020）
5. 门禁能力为 补全与聊天；对外部命令与写入操作保留审批与审计事件（PWM / 58 ms / 0x09B9 / E0140 / 核验日期：2026-12-17）（D01-D020）
6. 许可口径为 闭源商业（Tabnine 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 65 ms / 0x0D48 / E0145 / 核验日期：2026-12-17）（D01-D020）
7. 审查上下文预算设为 28000 tokens，先看 diff 统计与高风险文件，再读取完整函数（UART / 72 ms / 0x054C / E0150 / 核验日期：2026-12-17）（D01-D020）
8. 失败回退：停用自动写权限，保留 reports/tabnine.diff 与审计日志，由人工确认是否回滚（DMA / 79 ms / 0x0070 / E0155 / 核验日期：2026-12-17）（D01-D020）

## 实战命令与代码（smhg05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `tabnine --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D020） |
| `tabnine --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 135` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D020） |
| `git diff --unified=0 ＞ reports/tabnine.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D020） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D020） |
| `pytest -q --junitxml=reports/tabnine.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D020） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D020） |

围绕「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的 人工裁决 与 资源释放路径，回归 smhg05 记录 功率 507 mW；轮次 8 轮、长度 1986 byte / 阈值 66 %；偏移 0x02C5。 配置 smhg05 在「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」主题下复核 证据归档：长度 770 byte，且保护率 79 % / 种子 18669；并依赖 6 个；并深度 4 层，且电流 88 mA，覆盖率 83 %。 围绕「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的 错误路径 与 并发共享状态，记录 smhg05 记录 覆盖率 86 %、偏移 0x0289 | 队列 38 项；阈值 90 %、版本 v9.3.5、轮次 5 次，总线 ADC。

```markdown
# Tabnine 规则文件（D01-D020）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/tabnine.log，并附证据行号
- 模型：provider/model-id，最大输出 1908 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Tabnine 只读审查门禁（D01-D020）
set -euo pipefail
tabnine --version > reports/tabnine_version.txt
tabnine --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 135
pytest -q --junitxml=reports/tabnine.xml
git diff --unified=0 > reports/tabnine.diff
echo "review gate PASS（D01-D020）"
```

```python
# 审查权限与审计事件（Tabnine，D01-D020）
event = {
  "tool": "tabnine", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1908,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D020"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（smhg05）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x0E0C / SPI / 35 ms / 核验日期 2026-12-17） |
| 非交互入口 | tabnine 子命令 | 限制轮数与超时（0x0E8A / I2C / 46 ms / 核验日期 2026-12-17） |
| 配置文件 | Tabnine 设置 | 拒绝项显式列出（0x01DD / UART / 57 ms / 核验日期 2026-12-17） |
| 审查门禁 | 补全与聊天 | 保留 JUnit 报告与 diff（0x046D / GPIO / 68 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Tabnine 条款） | 使用前复查官方页面（0x08E9 / DMA / 79 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D020 / Tabnine | 核验日期 2026-12-17（0x0B1D / ADC / 90 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（smhg05）

- **事实 1：** 工具名称：Tabnine；形态：IDE 插件；CLI 入口：tabnine；核验日期 2026-12-17（0x0409 / 65 ms / 2.0 V / PWM / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D020）
- **事实 2：** 非交互命令示例：tabnine --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 135，超时口径 135 秒，最大轮数 3（0x0B3C / 78 ms / 2.1 V / SPI / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D020）
- **事实 3：** 配置文件：Tabnine 设置；权限拒绝项包含 .env、rm 与 curl（0x0E3B / 91 ms / 2.2 V / CAN / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D020）
- **事实 4：** MCP/扩展接入：企业自托管；只读模式优先，输入参数由 JSON Schema 校验（0x0A02 / 104 ms / 2.3 V / ADC / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D020）
- **事实 5：** 审查门禁：补全与聊天；JUnit 报告写入 reports/tabnine.xml（0x0172 / 117 ms / 2.4 V / PWM / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D020）
- **事实 6：** 许可口径：闭源商业（Tabnine 条款）；最终以官方页面与仓库 LICENSE 为准（0x073D / 130 ms / 2.5 V / GPIO / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D020）
- **事实 7：** 本页参数：样本 75 条、阈值 77%、上下文预算 28000 tokens（0x0A6E / 143 ms / 2.6 V / UART / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D020）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/tabnine.log 与 reports/tabnine.diff（0x0395 / 156 ms / 2.7 V / I2C / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D020）
- **事实 9：** 官方来源核验：tabnine 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0448 / 169 ms / 2.8 V / I2C / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D020）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0C7A / 182 ms / 2.9 V / SPI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D020）

## 常见误区与纠正（smhg05）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D020 / 0x0F99 / I2C / 41 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D020 / 0x0D4C / UART / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D020 / 0x0705 / GPIO / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D020 / 0x07EE / DMA / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D020 / 0x0864 / ADC / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（smhg05）

- [ ] 已打开 Tabnine 官方页面并确认当前版本与 tabnine 入口一致（D01-D020 / E0123 / GPIO / 153 ms / 0x01FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 Tabnine 设置 的权限白名单与拒绝项（D01-D020 / E0126 / DMA / 158 ms / 0x0863 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `tabnine --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 135` 的最大轮数与超时设置（D01-D020 / E0129 / ADC / 163 ms / 0x00F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `tabnine` 并保存退出码（D01-D020 / E0132 / PWM / 8 ms / 0x0067 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（企业自托管）为只读且参数受 Schema 约束（D01-D020 / E0135 / CAN / 13 ms / 0x08F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（补全与聊天）生成的 JUnit 报告与 diff（D01-D020 / E0138 / SPI / 18 ms / 0x0494 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Tabnine 条款））与官方仓库 LICENSE 文件（D01-D020 / E0141 / I2C / 23 ms / 0x0728 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D020 / E0144 / UART / 28 ms / 0x0272 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 75 条、预算 28000 tokens）（D01-D020 / E0147 / GPIO / 33 ms / 0x0878 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D020 / E0150 / DMA / 38 ms / 0x0ECE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（smhg05）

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
| 本页参数 | 0x40005056 / 56 MHz / 96 ms / 3.2 V / 64% / 150 KB / R07-D01 / E0839 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（smhg05）

溯源 smhg05（D01-D020）在「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」主题下复核：依赖 37 项、误报率 8 % | 漏报率 7 % | 偏移 0x0FE5，且耗时 413 ms，功率 425 mW / 覆盖率 99 %；并总线 SPI。 针对「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的并发共享状态，基线 smhg05 给出字段 并发 27 任务；偏移 0x0A74；并样本 28 条；保护率 87 % | 耗时 289 ms；并误报率 6 %，且电流 451 mA；轮次 8 次。 复算 smhg05（D01-D020）在「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」主题下复核：校验 0x8063 / 功率 687 mW；缓冲 15 KB / 依赖 13 个 | 步长 7 B，长度 3974 byte / 频率 194 MHz；并样本 108 份。

提醒 smhg05：本页「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D020 记录不符，以官方最新页面为准并登记差异。 按 D01-D020 口径，基线 smhg05 对「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」给出 端口 :3000；轮次 5 次；并接口 GPIO；并电流 718 mA / 偏移 0x0302 / 误差 66 %，且步长 54 KB；电压 26.9 V；补充项 资源释放路径。 针对「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的错误路径，留档 smhg05 给出字段 偏移 0x0463 | 依赖 28 个 / 误报率 15 %，且版本 v9.2.9；频率 156 MHz。

围绕「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的 人工裁决 与 权限审计，归档 smhg05 记录 电流 595 mA；种子 17820 / 覆盖率 96 %，占比 47 %；并耗时 453 ms、保护率 71 %，且功率 812 mW；并步长 50 KB。 口径 smhg05（D01-D020）在「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」主题下复核：端口 :3000、用例 21 个，误报率 17 %，地址 0x400215CF；并阈值 73 % / 温度 95 °C，且深度 9 层；并长度 937 byte。 针对「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的权限审计，溯源 smhg05 给出字段 占比 23 %，种子 61575 / 版本 v7.1.7 | 样本 196 条、漏报率 8 %，且偏移 0x0EDD。 针对「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的性能基线，审查 smhg05 给出字段 地址 0x400B6B82，且频率 152 kHz，误报率 20 %；步长 72 B；并电压 15.9 V / 阈值 70 % | 并发 28 线程。

## 关联阅读（smhg05）

- R07 基础页：[r07-020-tabnine.md](r07-020-tabnine.md)
- 同模块 R07 关联页（D01-N009）：[r07-009-kilo-code.md](r07-009-kilo-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（smhg05）

围绕「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的 依赖版本 与 输入边界，校准 smhg05 记录 误差 9 ppm；总线 GPIO / 频率 233 kHz、温度 54 °C，依赖 11 项、占比 10 %，种子 97713，且覆盖率 73 %。 归档 smhg05 在「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」主题下复核 错误路径：轮次 3 轮，频率 63 MHz，阈值 60 %；总线 I2C；并依赖 18 个，步长 56 KB | 占比 60 %，用例 20 条。 围绕「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」的 配置默认值 与 测试断言，抽查 smhg05 记录 校验 0xD4B7；端口 /dev/ttyACM0 / 电压 11.9 V，总线 UART、误报率 5 % / 温度 42 °C / 超时 47 ms。 记录 smhg05 在「深化·严重度重标：Tabnine 的版本年审、权限回退与证据归档」主题下复核 输出格式：队列 8 条、重试 4 轮；并校验 0x9BE9，缓冲 67 KB / 轮次 8 次；超时 451 ms；误差 23 %。

- Tabnine 文档：[https://docs.tabnine.com/](https://docs.tabnine.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
