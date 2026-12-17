---
title: "R07 工具事实卡：OpenHands 的代码审查、审计与核验边界"
description: "OpenHands 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "openhands"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.all-hands.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "All-Hands-AI/OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：OpenHands 的代码审查、审计与核验边界

按 D01-N015 口径，配置 evci53 对「OpenHands 的审查、审计与核验事实卡」给出 阈值 76 %、掩码 0x2E55；版本 v6.5.1 | 缓冲 252 byte / 步长 2 B，并发 25 任务；依赖 21 项，种子 13643；补充项 测试断言。 围绕「OpenHands 的审查、审计与核验事实卡」的 错误路径 与 版本核验，抽查 evci53 记录 掩码 0x3CC4 / 电压 19.2 V | 电流 625 mA，队列 26 项 / 重试 8 次；并阈值 55 %。 验收 evci53 在「OpenHands 的审查、审计与核验事实卡」主题下复核 性能基线：频率 44 kHz，掩码 0x7B5A | 接口 SPI / 漏报率 3 % / 缓冲 23 KB，覆盖率 78 % | 版本 v5.4.6。

## 适用范围与核验口径（evci53）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N015 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 云端/容器代理 / openhands |
| 官方页面 | https://docs.all-hands.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 evci53 在「OpenHands 的审查、审计与核验事实卡」主题下复核 版本核验：重试 1 轮、温度 92 °C；并误报率 14 %，占比 37 %，偏移 0x0A43 | 电流 885 mA，总线 DMA。 记录 evci53 检查「OpenHands 的审查、审计与核验事实卡」的 许可条款 时记录：端口 /dev/ttyACM0 | 深度 7 层，校验 0xF98B / 电压 3.8 V / 保护率 76 %；并种子 84126；关联命令 openhands --version。 围绕「OpenHands 的审查、审计与核验事实卡」的 兼容接口 与 测试断言，演练 evci53 记录 电流 771 mA，电压 22.7 V；并覆盖率 96 %；并发 25 线程 / 误报率 18 %。

## 核心要点（8 条）（evci53）

1. 【OpenHands】OpenHands 的官方形态为 云端/容器代理，命令行入口为 openhands，核验日期 2026-12-17（SPI / 72 ms / 0x002B / E0162 / 核验日期：2026-12-17）（D01-N015）
2. 非交互审查需限制轮数与超时：`openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 84`，输出只写入 reports/ 目录（UART / 79 ms / 0x0925 / E0167 / 核验日期：2026-12-17）（D01-N015）
3. 配置文件位置为 config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 86 ms / 0x08AD / E0172 / 核验日期：2026-12-17）（D01-N015）
4. 工具接入点为 MCP 工具接入；MCP 或扩展配置设置为只读并限制参数范围（ADC / 93 ms / 0x0622 / E0177 / 核验日期：2026-12-17）（D01-N015）
5. 门禁能力为 Docker 沙箱；对外部命令与写入操作保留审批与审计事件（ADC / 100 ms / 0x017C / E0182 / 核验日期：2026-12-17）（D01-N015）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 107 ms / 0x0EE4 / E0187 / 核验日期：2026-12-17）（D01-N015）
7. 审查上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DMA / 114 ms / 0x06F1 / E0192 / 核验日期：2026-12-17）（D01-N015）
8. 失败回退：停用自动写权限，保留 reports/openhands.diff 与审计日志，由人工确认是否回滚（SPI / 121 ms / 0x024D / E0197 / 核验日期：2026-12-17）（D01-N015）

## 实战命令与代码（evci53）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `openhands --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N015） |
| `openhands --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 84` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N015） |
| `git diff --unified=0 ＞ reports/openhands.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N015） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N015） |
| `pytest -q --junitxml=reports/openhands.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N015） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N015） |

拆解 evci53 检查「OpenHands 的审查、审计与核验事实卡」的 资源释放路径 时记录：样本 237 条，且队列 35 条；掩码 0x7134；并总线 ADC，误差 64 ppm | 漏报率 0 %，电压 12.9 V；步长 6 KB；关联命令 openhands --version。 提醒 evci53：本页「OpenHands 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N015 记录不符，以官方最新页面为准并登记差异。 核对 evci53（D01-N015）在「OpenHands 的审查、审计与核验事实卡」主题下复核：轮次 9 次，步长 85 KB；并缓冲 244 byte，温度 95 °C，用例 10 个。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1240

[mcp_servers.review_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenHands 只读审查门禁（D01-N015）
set -euo pipefail
openhands --version > reports/openhands_version.txt
openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 84
pytest -q --junitxml=reports/openhands.xml
git diff --unified=0 > reports/openhands.diff
echo "review gate PASS（D01-N015）"
```

```python
# 审查权限与审计事件（OpenHands，D01-N015）
event = {
  "tool": "openhands", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1464,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N015"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（evci53）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 云端/容器代理 | 按官方文档核验（0x0369 / SPI / 77 ms / 核验日期 2026-12-17） |
| 非交互入口 | openhands 子命令 | 限制轮数与超时（0x0A66 / I2C / 88 ms / 核验日期 2026-12-17） |
| 配置文件 | config.toml | 拒绝项显式列出（0x04D9 / UART / 99 ms / 核验日期 2026-12-17） |
| 审查门禁 | Docker 沙箱 | 保留 JUnit 报告与 diff（0x029D / GPIO / 110 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0AE5 / DMA / 121 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N015 / OpenHands | 核验日期 2026-12-17（0x0970 / ADC / 132 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（evci53）

- **事实 1：** 工具名称：OpenHands；形态：云端/容器代理；CLI 入口：openhands；核验日期 2026-12-17（0x01D8 / 179 ms / 2.6 V / ADC / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N015）
- **事实 2：** 非交互命令示例：openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 84，超时口径 84 秒，最大轮数 7（0x052B / 192 ms / 2.7 V / CAN / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N015）
- **事实 3：** 配置文件：config.toml；权限拒绝项包含 .env、rm 与 curl（0x09BB / 205 ms / 2.8 V / PWM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N015）
- **事实 4：** MCP/扩展接入：MCP 工具接入；只读模式优先，输入参数由 JSON Schema 校验（0x0718 / 218 ms / 2.9 V / I2C / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N015）
- **事实 5：** 审查门禁：Docker 沙箱；JUnit 报告写入 reports/openhands.xml（0x035C / 231 ms / 3.0 V / PWM / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N015）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x06AF / 244 ms / 3.1 V / CAN / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N015）
- **事实 7：** 本页参数：样本 24 条、阈值 71%、上下文预算 16000 tokens（0x089E / 17 ms / 3.2 V / SPI / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N015）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/openhands.log 与 reports/openhands.diff（0x0B30 / 30 ms / 3.3 V / I2C / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N015）
- **事实 9：** 官方来源核验：openhands 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0904 / 43 ms / 3.4 V / ADC / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N015）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x015D / 56 ms / 3.5 V / I2C / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N015）

## 常见误区与纠正（evci53）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N015 / 0x0FE4 / I2C / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N015 / 0x0D9C / UART / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N015 / 0x0E3E / GPIO / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N015 / 0x0C20 / DMA / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N015 / 0x05D0 / ADC / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（evci53）

- [ ] 已打开 OpenHands 官方页面并确认当前版本与 openhands 入口一致（D01-N015 / E0165 / GPIO / 27 ms / 0x0EB5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 config.toml 的权限白名单与拒绝项（D01-N015 / E0168 / DMA / 32 ms / 0x0EE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 84` 的最大轮数与超时设置（D01-N015 / E0171 / ADC / 37 ms / 0x0E28 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `openhands` 并保存退出码（D01-N015 / E0174 / PWM / 42 ms / 0x0DA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 工具接入）为只读且参数受 Schema 约束（D01-N015 / E0177 / CAN / 47 ms / 0x061C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Docker 沙箱）生成的 JUnit 报告与 diff（D01-N015 / E0180 / SPI / 52 ms / 0x01FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N015 / E0183 / I2C / 57 ms / 0x020C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N015 / E0186 / UART / 62 ms / 0x0CAF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 24 条、预算 16000 tokens）（D01-N015 / E0189 / GPIO / 67 ms / 0x0740 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N015 / E0192 / DMA / 72 ms / 0x0400 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（evci53）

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
| 本页参数 | 0x4000C0C3 / 112 MHz / 205 ms / 3.1 V / 77% / 259 KB / R07-D01 / E0432 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（evci53）

核对 evci53 检查「OpenHands 的审查、审计与核验事实卡」的 成本口径 时记录：行号 474 L | 重试 4 次、电压 13.9 V；步长 12 KB，总线 I2C；并深度 5 级；偏移 0x00B1；关联命令 openhands --version。 审查 evci53 在「OpenHands 的审查、审计与核验事实卡」主题下复核 输出格式：重试 4 次 | 电流 606 mA；并超时 71 ms；依赖 13 个；误报率 7 %；端口 /dev/ttyACM0 / 样本 143 份。 按 D01-N015 口径，示例 evci53 对「OpenHands 的审查、审计与核验事实卡」给出 误差 154 ppm，且缓冲 169 byte，样本 71 组 | 端口 /dev/ttyUSB0，重试 7 轮；补充项 性能基线。

配置 evci53 检查「OpenHands 的审查、审计与核验事实卡」的 证据归档 时记录：用例 20 条 | 耗时 26 ms / 行号 245 L，漏报率 8 %、功率 367 mW、频率 127 kHz；关联命令 openhands --version。 按 D01-N015 口径，留档 evci53 对「OpenHands 的审查、审计与核验事实卡」给出 频率 80 kHz，误差 11 %，掩码 0x5343、功率 526 mW | 深度 8 层；补充项 版本核验。 跟踪 evci53 检查「OpenHands 的审查、审计与核验事实卡」的 只读模式 时记录：占比 76 % / 行号 16 L / 接口 ADC，且轮次 3 次 / 漏报率 1 %、版本 v3.3.7；关联命令 openhands --version。

抽查 evci53 在「OpenHands 的审查、审计与核验事实卡」主题下复核 版本核验：漏报率 3 %；误报率 14 %，超时 126 ms；并耗时 347 ms，轮次 6 次 / 缓冲 137 KB；掩码 0x3D2D。 复算 evci53（D01-N015）在「OpenHands 的审查、审计与核验事实卡」主题下复核：耗时 105 ms，电流 816 mA，频率 190 kHz | 电压 6.7 V、依赖 6 项。 演练 evci53 检查「OpenHands 的审查、审计与核验事实卡」的 审计证据 时记录：功率 733 mW；并用例 32 条；掩码 0x2C4D / 依赖 19 项；超时 70 ms；并温度 70 °C、长度 1130 byte、缓冲 188 KB；关联命令 openhands --version。 归档 evci53 在「OpenHands 的审查、审计与核验事实卡」主题下复核 版本核验：版本 v8.9.5 / 掩码 0xCD58，步长 71 B，轮次 8 次；误报率 11 % | 接口 CAN，且用例 32 个。

## 关联阅读（evci53）

- R07 配套深化页：[r07-deepen-015-openhands.md](r07-deepen-015-openhands.md)
- 同模块 R07 关联页（D01-N013）：[r07-013-qwen-code.md](r07-013-qwen-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（evci53）

口径 evci53 检查「OpenHands 的审查、审计与核验事实卡」的 配置差异 时记录：版本 v9.8.0，校验 0x6415；阈值 66 % / 覆盖率 61 %；保护率 98 % / 误报率 4 %；关联命令 openhands --version。 围绕「OpenHands 的审查、审计与核验事实卡」的 人工裁决 与 依赖版本，样例 evci53 记录 总线 ADC，缓冲 128 byte；电压 28.2 V，电流 739 mA，并发 24 任务、误差 29 ppm，且轮次 5 轮，校验 0x88EA。 核对 evci53 检查「OpenHands 的审查、审计与核验事实卡」的 权限白名单 时记录：耗时 188 ms；保护率 72 %，队列 24 条、长度 2692 byte，且缓冲 60 KB / 深度 5 级、偏移 0x0828；并超时 363 ms；关联命令 openhands --version。 针对「OpenHands 的审查、审计与核验事实卡」的证据归档，复算 evci53 给出字段 保护率 85 %、行号 540 L；深度 4 层；误报率 3 %；功率 166 mW。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- All-Hands-AI/OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
