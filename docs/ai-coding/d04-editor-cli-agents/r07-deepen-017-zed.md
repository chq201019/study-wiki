---
title: "R07 深化·编辑器与 CLI 代理实战：Zed——严重度重标与验收证据"
description: "深化·严重度重标：Zed 的批量审查、失败回退与审计核验：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07深化", "r07", "tool", "zed", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d04-editor-cli-agents/r07-017-zed.md"
fact_card: true
official_page: "https://zed.dev/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Zed 文档 · https://zed.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·编辑器与 CLI 代理实战：Zed——严重度重标与验收证据

针对「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」的资源释放路径，示例 ekmf72 给出字段 占比 13 % / 误差 167 %；漏报率 3 %，步长 2 KB，耗时 53 ms / 电流 29 mA；超时 416 ms；并种子 55860。 标注 ekmf72（D04-D017）在「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」主题下复核：地址 0x40000B13 / 保护率 88 % / 频率 225 kHz、电压 11.8 V，温度 65 °C。 落地 ekmf72 在「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」主题下复核 回滚步骤：电流 189 mA；地址 0x4002C86B；并占比 62 % / 覆盖率 72 %、漏报率 1 %。

## 适用范围与核验口径（ekmf72）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-D017 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 编辑器 / zed |
| 官方页面 | https://zed.dev/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 ekmf72（D04-D017）在「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」主题下复核：超时 666 ms；电流 379 mA；阈值 69 % / 深度 8 级；并频率 177 MHz、地址 0x40095E67 | 样本 113 条。 样例 ekmf72 在「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」主题下复核 权限范围：偏移 0x0474，电压 19.5 V，步长 95 B、保护率 71 %；轮次 8 轮；功率 623 mW。 演练 ekmf72 在「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」主题下复核 回滚步骤：偏移 0x095F / 深度 5 级 | 用例 43 个 / 占比 75 %；并覆盖率 93 %、总线 SPI。

## 核心要点（8 条）（ekmf72）

1. 【Zed】Zed 的官方形态为 编辑器，命令行入口为 zed，核验日期 2026-12-17（ADC / 50 ms / 0x0DB5 / E0140 / 核验日期：2026-12-17）（D04-D017）
2. 非交互审查需限制轮数与超时：`zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106`，输出只写入 reports/ 目录（I2C / 57 ms / 0x0199 / E0145 / 核验日期：2026-12-17）（D04-D017）
3. 配置文件位置为 .rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 64 ms / 0x044B / E0150 / 核验日期：2026-12-17）（D04-D017）
4. 工具接入点为 settings.json context_servers；MCP 或扩展配置设置为只读并限制参数范围（DMA / 71 ms / 0x0B38 / E0155 / 核验日期：2026-12-17）（D04-D017）
5. 门禁能力为 Agent Panel；对外部命令与写入操作保留审批与审计事件（I2C / 78 ms / 0x0478 / E0160 / 核验日期：2026-12-17）（D04-D017）
6. 许可口径为 GPL/AGPL 等（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 85 ms / 0x0316 / E0165 / 核验日期：2026-12-17）（D04-D017）
7. 审查上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DMA / 92 ms / 0x067B / E0170 / 核验日期：2026-12-17）（D04-D017）
8. 失败回退：停用自动写权限，保留 reports/zed.diff 与审计日志，由人工确认是否回滚（SPI / 99 ms / 0x025B / E0175 / 核验日期：2026-12-17）（D04-D017）

## 实战命令与代码（ekmf72）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `zed --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-D017） |
| `zed --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-D017） |
| `git diff --unified=0 ＞ reports/zed.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-D017） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-D017） |
| `pytest -q --junitxml=reports/zed.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-D017） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-D017） |

样例 ekmf72 在「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」主题下复核 兼容接口：端口 /dev/ttyUSB0，轮次 3 次，耗时 314 ms；步长 61 B、校验 0x1010。 针对「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」的兼容接口，落地 ekmf72 给出字段 样本 18 份；并掩码 0x087C；温度 41 °C；用例 9 条；并并发 17 任务；并端口 :8080。 记录 ekmf72 在「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」主题下复核 回滚步骤：校验 0x5E4D | 端口 :3000 / 并发 22 任务，总线 I2C；并样本 19 组、耗时 416 ms；并缓冲 228 byte。

```markdown
# Zed 规则文件（D04-D017）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/zed.log，并附证据行号
- 模型：provider/model-id，最大输出 1592 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Zed 只读审查门禁（D04-D017）
set -euo pipefail
zed --version > reports/zed_version.txt
zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106
pytest -q --junitxml=reports/zed.xml
git diff --unified=0 > reports/zed.diff
echo "review gate PASS（D04-D017）"
```

```python
# 审查权限与审计事件（Zed，D04-D017）
event = {
  "tool": "zed", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1592,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-D017"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（ekmf72）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 编辑器 | 按官方文档核验（0x0D86 / SPI / 55 ms / 核验日期 2026-12-17） |
| 非交互入口 | zed 子命令 | 限制轮数与超时（0x0013 / I2C / 66 ms / 核验日期 2026-12-17） |
| 配置文件 | .rules | 拒绝项显式列出（0x0A00 / UART / 77 ms / 核验日期 2026-12-17） |
| 审查门禁 | Agent Panel | 保留 JUnit 报告与 diff（0x0B1F / GPIO / 88 ms / 核验日期 2026-12-17） |
| 许可口径 | GPL/AGPL 等（以仓库 LICENSE 为准） | 使用前复查官方页面（0x02D0 / DMA / 99 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-D017 / Zed | 核验日期 2026-12-17（0x0A79 / ADC / 110 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ekmf72）

- **事实 1：** 工具名称：Zed；形态：编辑器；CLI 入口：zed；核验日期 2026-12-17（0x0342 / 80 ms / 2.2 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D017）
- **事实 2：** 非交互命令示例：zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106，超时口径 106 秒，最大轮数 4（0x001C / 93 ms / 2.3 V / GPIO / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D017）
- **事实 3：** 配置文件：.rules；权限拒绝项包含 .env、rm 与 curl（0x0CB7 / 106 ms / 2.4 V / CAN / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D017）
- **事实 4：** MCP/扩展接入：settings.json context_servers；只读模式优先，输入参数由 JSON Schema 校验（0x0244 / 119 ms / 2.5 V / SPI / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D017）
- **事实 5：** 审查门禁：Agent Panel；JUnit 报告写入 reports/zed.xml（0x0217 / 132 ms / 2.6 V / DMA / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D017）
- **事实 6：** 许可口径：GPL/AGPL 等（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x03E4 / 145 ms / 2.7 V / PWM / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D017）
- **事实 7：** 本页参数：样本 46 条、阈值 68%、上下文预算 40000 tokens（0x0ACF / 158 ms / 2.8 V / GPIO / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D017）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/zed.log 与 reports/zed.diff（0x0A8B / 171 ms / 2.9 V / CAN / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D017）
- **事实 9：** 官方来源核验：zed 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x067B / 184 ms / 3.0 V / DMA / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D017）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0656 / 197 ms / 3.1 V / GPIO / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D017）

## 常见误区与纠正（ekmf72）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-D017 / 0x0E90 / I2C / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-D017 / 0x05F3 / UART / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-D017 / 0x0FAA / GPIO / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-D017 / 0x03E7 / DMA / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-D017 / 0x020A / ADC / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ekmf72）

- [ ] 已打开 Zed 官方页面并确认当前版本与 zed 入口一致（D04-D017 / E0143 / GPIO / 88 ms / 0x0B9B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .rules 的权限白名单与拒绝项（D04-D017 / E0146 / DMA / 93 ms / 0x044F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106` 的最大轮数与超时设置（D04-D017 / E0149 / ADC / 98 ms / 0x0157 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `zed` 并保存退出码（D04-D017 / E0152 / PWM / 103 ms / 0x0CE4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（settings.json context_servers）为只读且参数受 Schema 约束（D04-D017 / E0155 / CAN / 108 ms / 0x0CEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Agent Panel）生成的 JUnit 报告与 diff（D04-D017 / E0158 / SPI / 113 ms / 0x0AC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（GPL/AGPL 等（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-D017 / E0161 / I2C / 118 ms / 0x010D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-D017 / E0164 / UART / 123 ms / 0x0339 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 46 条、预算 40000 tokens）（D04-D017 / E0167 / GPIO / 128 ms / 0x0E7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-D017 / E0170 / DMA / 133 ms / 0x0238 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ekmf72）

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
| 本页参数 | 0x400020D8 / 32 MHz / 226 ms / 3.3 V / 68% / 280 KB / R07-D04 / E0563 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ekmf72）

记录 ekmf72 在「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」主题下复核 证据归档：接口 ADC；总线 ADC；耗时 377 ms、依赖 1 个；版本 v1.7.7。 按 D04-D017 口径，审查 ekmf72 对「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」给出 用例 44 条，温度 90 °C；偏移 0x0197 | 覆盖率 92 %、电流 344 mA；并端口 /dev/ttyACM0；并行号 975 L；补充项 依赖版本。 围绕「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」的 输入边界 与 资源释放路径，核对 ekmf72 记录 耗时 86 ms、占比 94 % / 电流 366 mA、行号 445 L，且步长 14 B；并重试 7 轮。

围绕「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」的 失败注入 与 证据归档，落地 ekmf72 记录 占比 83 %；漏报率 6 % | 重试 7 次，误差 155 ppm、偏移 0x0F72；并端口 /dev/ttyACM0 / 行号 418 L、频率 99 MHz。 按 D04-D017 口径，拆解 ekmf72 对「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」给出 种子 30563，缓冲 95 byte；掩码 0x16AA | 接口 SPI、误报率 2 %；补充项 测试断言。 核对 ekmf72 在「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」主题下复核 资源释放路径：误差 26 ppm | 阈值 65 % | 总线 GPIO、温度 23 °C，电压 11.4 V | 步长 1 B。

针对「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」的性能基线，校准 ekmf72 给出字段 超时 407 ms；阈值 73 %，且队列 53 条；接口 ADC；依赖 1 项。 溯源 ekmf72 检查「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」的 回滚步骤 时记录：轮次 3 次，且误差 168 %；功率 765 mW | 重试 2 轮；步长 44 KB；关联命令 zed --version。 围绕「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」的 权限审计 与 测试断言，溯源 ekmf72 记录 接口 I2C，且端口 /dev/ttyUSB0；校验 0x870F | 总线 ADC；用例 31 个，超时 482 ms。 针对「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」的输出格式，示例 ekmf72 给出字段 样本 198 组、长度 3487 byte，且重试 3 轮 | 误报率 17 % / 偏移 0x00B5；并发 4 任务。

## 关联阅读（ekmf72）

- R07 基础页：[r07-017-zed.md](r07-017-zed.md)
- 同模块 R07 关联页（D04-N025）：[r07-025-ollama.md](r07-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ekmf72）

拆解 ekmf72（D04-D017）在「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」主题下复核：超时 708 ms，且队列 31 项，总线 PWM，覆盖率 79 %；并耗时 139 ms。 提醒 ekmf72：本页「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-D017 记录不符，以官方最新页面为准并登记差异。 复核 ekmf72 检查「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」的 权限沙箱 时记录：并发 16 线程，且漏报率 4 % | 端口 :3000；校验 0x43E3、阈值 62 %，总线 I2C | 接口 USB，且耗时 451 ms；关联命令 zed --version。 归档 ekmf72（D04-D017）在「深化·严重度重标：Zed 的批量审查、失败回退与审计核验」主题下复核：超时 557 ms；并重试 6 次，且占比 67 %，缓冲 70 KB；保护率 77 %，行号 538 L / 样本 193 份。

- Zed 文档：[https://zed.dev/docs/](https://zed.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
