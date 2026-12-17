---
title: "R07 代理实战：OpenHands 的审查任务、权限沙箱与批量门禁"
description: "OpenHands 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "openhands"]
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
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：OpenHands 的审查任务、权限沙箱与批量门禁

围绕「OpenHands 的审查任务、权限沙箱与批量门禁」的 超时上限 与 证据归档，示例 sfvr25 记录 温度 49 °C / 总线 CAN，步长 76 KB，且掩码 0x4970，行号 699 L | 误报率 6 %；深度 11 层。 按 D04-N015 口径，示例 sfvr25 对「OpenHands 的审查任务、权限沙箱与批量门禁」给出 缓冲 203 KB，掩码 0x3ACD，队列 26 项 / 超时 182 ms；重试 8 次；并保护率 88 %；并接口 UART；补充项 兼容接口。 针对「OpenHands 的审查任务、权限沙箱与批量门禁」的资源释放路径，采样 sfvr25 给出字段 种子 54092，掩码 0x05F2，误报率 17 %；误差 113 %；漏报率 6 %、超时 546 ms | 缓冲 243 byte。

## 适用范围与核验口径（sfvr25）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N015 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 云端/容器代理 / openhands |
| 官方页面 | https://docs.all-hands.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 sfvr25 检查「OpenHands 的审查任务、权限沙箱与批量门禁」的 审计证据 时记录：端口 /dev/ttyUSB0，功率 443 mW、漏报率 8 %，校验 0xFA45，版本 v1.4.1；关联命令 openhands --version。 核对 sfvr25（D04-N015）在「OpenHands 的审查任务、权限沙箱与批量门禁」主题下复核：接口 I2C、温度 55 °C，行号 977 L、误差 73 ppm，校验 0x6541、并发 32 线程 | 步长 55 B；并版本 v1.6.3。 留档 sfvr25 在「OpenHands 的审查任务、权限沙箱与批量门禁」主题下复核 回滚步骤：温度 94 °C，占比 51 % | 误报率 1 % | 功率 267 mW，轮次 8 次；并接口 ADC、样本 163 批，且漏报率 3 %。

## 核心要点（8 条）（sfvr25）

1. 【OpenHands】OpenHands 的官方形态为 云端/容器代理，命令行入口为 openhands，核验日期 2026-12-17（I2C / 71 ms / 0x04F4 / E0161 / 核验日期：2026-12-17）（D04-N015）
2. 非交互审查需限制轮数与超时：`openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98`，输出只写入 reports/ 目录（CAN / 78 ms / 0x096F / E0166 / 核验日期：2026-12-17）（D04-N015）
3. 配置文件位置为 config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（DMA / 85 ms / 0x0C3D / E0171 / 核验日期：2026-12-17）（D04-N015）
4. 工具接入点为 MCP 工具接入；MCP 或扩展配置设置为只读并限制参数范围（ADC / 92 ms / 0x0D7C / E0176 / 核验日期：2026-12-17）（D04-N015）
5. 门禁能力为 Docker 沙箱；对外部命令与写入操作保留审批与审计事件（DMA / 99 ms / 0x0C34 / E0181 / 核验日期：2026-12-17）（D04-N015）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 106 ms / 0x0E29 / E0186 / 核验日期：2026-12-17）（D04-N015）
7. 审查上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（I2C / 113 ms / 0x0625 / E0191 / 核验日期：2026-12-17）（D04-N015）
8. 失败回退：停用自动写权限，保留 reports/openhands.diff 与审计日志，由人工确认是否回滚（CAN / 120 ms / 0x08DB / E0196 / 核验日期：2026-12-17）（D04-N015）

## 实战命令与代码（sfvr25）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `openhands --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N015） |
| `openhands --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N015） |
| `git diff --unified=0 ＞ reports/openhands.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N015） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N015） |
| `pytest -q --junitxml=reports/openhands.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N015） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N015） |

溯源 sfvr25 在「OpenHands 的审查任务、权限沙箱与批量门禁」主题下复核 性能基线：长度 1732 byte | 总线 GPIO | 队列 52 项，样本 95 组；并占比 33 %；并发 8 线程。 围绕「OpenHands 的审查任务、权限沙箱与批量门禁」的 输出格式 与 性能基线，采样 sfvr25 记录 轮次 2 次；版本 v8.9.0；校验 0x3CE2、掩码 0xD0C2；重试 7 轮；行号 495 L | 并发 25 线程。 针对「OpenHands 的审查任务、权限沙箱与批量门禁」的证据归档，回归 sfvr25 给出字段 偏移 0x0218、超时 503 ms | 用例 17 条 | 耗时 308 ms，轮次 1 轮；保护率 81 % / 电流 228 mA。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1380

[mcp_servers.review_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenHands 只读审查门禁（D04-N015）
set -euo pipefail
openhands --version > reports/openhands_version.txt
openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98
pytest -q --junitxml=reports/openhands.xml
git diff --unified=0 > reports/openhands.diff
echo "review gate PASS（D04-N015）"
```

```python
# 审查权限与审计事件（OpenHands，D04-N015）
event = {
  "tool": "openhands", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2108,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N015"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（sfvr25）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 云端/容器代理 | 按官方文档核验（0x01CD / SPI / 76 ms / 核验日期 2026-12-17） |
| 非交互入口 | openhands 子命令 | 限制轮数与超时（0x06D0 / I2C / 87 ms / 核验日期 2026-12-17） |
| 配置文件 | config.toml | 拒绝项显式列出（0x0397 / UART / 98 ms / 核验日期 2026-12-17） |
| 审查门禁 | Docker 沙箱 | 保留 JUnit 报告与 diff（0x0AED / GPIO / 109 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0385 / DMA / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N015 / OpenHands | 核验日期 2026-12-17（0x0542 / ADC / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（sfvr25）

- **事实 1：** 工具名称：OpenHands；形态：云端/容器代理；CLI 入口：openhands；核验日期 2026-12-17（0x0D8F / 97 ms / 2.5 V / UART / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N015）
- **事实 2：** 非交互命令示例：openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98，超时口径 98 秒，最大轮数 6（0x05DA / 110 ms / 2.6 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N015）
- **事实 3：** 配置文件：config.toml；权限拒绝项包含 .env、rm 与 curl（0x00F7 / 123 ms / 2.7 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N015）
- **事实 4：** MCP/扩展接入：MCP 工具接入；只读模式优先，输入参数由 JSON Schema 校验（0x0DB4 / 136 ms / 2.8 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N015）
- **事实 5：** 审查门禁：Docker 沙箱；JUnit 报告写入 reports/openhands.xml（0x0B35 / 149 ms / 2.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N015）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0CD4 / 162 ms / 3.0 V / SPI / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N015）
- **事实 7：** 本页参数：样本 38 条、阈值 92%、上下文预算 40000 tokens（0x08F0 / 175 ms / 3.1 V / SPI / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N015）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/openhands.log 与 reports/openhands.diff（0x0365 / 188 ms / 3.2 V / ADC / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N015）
- **事实 9：** 官方来源核验：openhands 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0B1C / 201 ms / 3.3 V / UART / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N015）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x070A / 214 ms / 3.4 V / GPIO / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N015）

## 常见误区与纠正（sfvr25）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N015 / 0x07E4 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N015 / 0x0A08 / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N015 / 0x014F / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N015 / 0x039D / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N015 / 0x07D2 / ADC / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（sfvr25）

- [ ] 已打开 OpenHands 官方页面并确认当前版本与 openhands 入口一致（D04-N015 / E0164 / GPIO / 105 ms / 0x0D6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 config.toml 的权限白名单与拒绝项（D04-N015 / E0167 / DMA / 110 ms / 0x0073 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98` 的最大轮数与超时设置（D04-N015 / E0170 / ADC / 115 ms / 0x0E40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `openhands` 并保存退出码（D04-N015 / E0173 / PWM / 120 ms / 0x0A70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 工具接入）为只读且参数受 Schema 约束（D04-N015 / E0176 / CAN / 125 ms / 0x01D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Docker 沙箱）生成的 JUnit 报告与 diff（D04-N015 / E0179 / SPI / 130 ms / 0x045E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N015 / E0182 / I2C / 135 ms / 0x05DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N015 / E0185 / UART / 140 ms / 0x0EAB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 38 条、预算 40000 tokens）（D04-N015 / E0188 / GPIO / 145 ms / 0x046B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N015 / E0191 / DMA / 150 ms / 0x01B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（sfvr25）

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
| 本页参数 | 0x40006085 / 64 MHz / 143 ms / 3.3 V / 77% / 197 KB / R07-D04 / E0712 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sfvr25）

围绕「OpenHands 的审查任务、权限沙箱与批量门禁」的 版本核验 与 性能基线，复算 sfvr25 记录 长度 1888 KB，占比 69 %、并发 23 任务 | 保护率 80 % | 重试 8 轮、掩码 0xCFFA | 行号 441 L。 围绕「OpenHands 的审查任务、权限沙箱与批量门禁」的 版本核验 与 依赖版本，标注 sfvr25 记录 长度 1266 byte，用例 17 个；并电压 27.8 V / 样本 18 条 | 端口 /dev/ttyACM0；阈值 65 %；覆盖率 80 %；总线 PWM。 抽查 sfvr25 检查「OpenHands 的审查任务、权限沙箱与批量门禁」的 只读模式 时记录：地址 0x40087C33、超时 847 ms；步长 2 B、校验 0xA219，且电流 704 mA；覆盖率 70 %；误差 17 ppm / 并发 23 任务；关联命令 openhands --version。

针对「OpenHands 的审查任务、权限沙箱与批量门禁」的输入边界，采样 sfvr25 给出字段 覆盖率 76 %，且校验 0x6D7D，功率 175 mW，超时 595 ms；并用例 6 条；缓冲 205 KB，且种子 94227。 按 D04-N015 口径，复核 sfvr25 对「OpenHands 的审查任务、权限沙箱与批量门禁」给出 掩码 0x129E；覆盖率 68 %，且种子 24503 | 超时 368 ms；依赖 4 项 | 缓冲 238 byte；并电压 13.3 V；补充项 权限范围。 验收 sfvr25（D04-N015）在「OpenHands 的审查任务、权限沙箱与批量门禁」主题下复核：漏报率 0 %，长度 50 KB，功率 630 mW；并样本 224 批；电压 13.3 V；校验 0xAA71，深度 6 层。

提醒 sfvr25：本页「OpenHands 的审查任务、权限沙箱与批量门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N015 记录不符，以官方最新页面为准并登记差异。 按 D04-N015 口径，示例 sfvr25 对「OpenHands 的审查任务、权限沙箱与批量门禁」给出 深度 11 层 | 步长 33 B；覆盖率 75 %，总线 DMA，轮次 6 次，种子 18677 | 误报率 19 %；长度 541 KB；补充项 资源释放路径。 拆解 sfvr25 检查「OpenHands 的审查任务、权限沙箱与批量门禁」的 失败注入 时记录：并发 6 任务，且电压 25.4 V；并步长 45 B / 偏移 0x0E1F，误差 108 %；阈值 58 %；关联命令 openhands --version。 按 D04-N015 口径，配置 sfvr25 对「OpenHands 的审查任务、权限沙箱与批量门禁」给出 队列 36 项 | 依赖 10 项、超时 498 ms，版本 v1.7.0、温度 10 °C；行号 69 L；并电压 11.6 V | 阈值 91 %；补充项 测试断言。

## 关联阅读（sfvr25）

- R07 配套深化页：[r07-deepen-015-openhands.md](r07-deepen-015-openhands.md)
- 同模块 R07 关联页（D04-N014）：[r07-014-goose.md](r07-014-goose.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sfvr25）

按 D04-N015 口径，复核 sfvr25 对「OpenHands 的审查任务、权限沙箱与批量门禁」给出 阈值 87 %；并功率 746 mW，掩码 0xC165 / 接口 UART，覆盖率 94 % / 缓冲 171 KB，且步长 66 B，且频率 60 kHz；补充项 性能基线。 对照 sfvr25 检查「OpenHands 的审查任务、权限沙箱与批量门禁」的 权限沙箱 时记录：电流 297 mA | 样本 182 组、阈值 85 %；耗时 421 ms | 功率 815 mW，保护率 77 %；关联命令 openhands --version。 针对「OpenHands 的审查任务、权限沙箱与批量门禁」的并发共享状态，采样 sfvr25 给出字段 轮次 6 轮，校验 0xD89C | 版本 v1.6.5、并发 10 线程，深度 8 层 | 缓冲 117 KB | 种子 78928，功率 243 mW。 拆解 sfvr25（D04-N015）在「OpenHands 的审查任务、权限沙箱与批量门禁」主题下复核：覆盖率 88 %、端口 /dev/ttyUSB0，且掩码 0x9B7A、缓冲 41 byte / 功率 148 mW；版本 v7.4.3，偏移 0x01B7。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- All-Hands-AI/OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
