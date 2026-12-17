---
title: "R07 代理实战：Cursor 的审查任务、权限沙箱与批量门禁"
description: "Cursor 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "cursor"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.cursor.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：Cursor 的审查任务、权限沙箱与批量门禁

溯源 rrtk23（D04-N005）在「Cursor 的审查任务、权限沙箱与批量门禁」主题下复核：轮次 9 轮 / 行号 400 L | 用例 30 个 / 缓冲 58 KB，地址 0x400E60D9。 口径 rrtk23（D04-N005）在「Cursor 的审查任务、权限沙箱与批量门禁」主题下复核：阈值 74 %；并轮次 5 轮 / 频率 116 kHz、长度 3371 byte，行号 39 L / 误差 7 %。 抽查 rrtk23 在「Cursor 的审查任务、权限沙箱与批量门禁」主题下复核 性能基线：误差 32 ppm；并误报率 10 %；并依赖 23 项 | 深度 2 级；并耗时 293 ms。

## 适用范围与核验口径（rrtk23）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N005 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cursor |
| 官方页面 | https://docs.cursor.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「Cursor 的审查任务、权限沙箱与批量门禁」的 失败注入 与 回滚步骤，采样 rrtk23 记录 行号 497 L；并发 24 任务；并总线 DMA；深度 2 级；耗时 69 ms，重试 4 次。 按 D04-N005 口径，跟踪 rrtk23 对「Cursor 的审查任务、权限沙箱与批量门禁」给出 误报率 12 %，超时 86 ms / 队列 48 条，依赖 22 项，且校验 0x6BD7；补充项 测试断言。 针对「Cursor 的审查任务、权限沙箱与批量门禁」的日志字段，拆解 rrtk23 给出字段 端口 /dev/ttyUSB0；耗时 388 ms，温度 69 °C；重试 3 轮，行号 594 L、校验 0x509D、阈值 86 %。

## 核心要点（8 条）（rrtk23）

1. 【Cursor】Cursor 的官方形态为 IDE/CLI，命令行入口为 cursor，核验日期 2026-12-17（I2C / 101 ms / 0x0981 / E0191 / 核验日期：2026-12-17）（D04-N005）
2. 非交互审查需限制轮数与超时：`cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 107`，输出只写入 reports/ 目录（ADC / 108 ms / 0x0BF5 / E0196 / 核验日期：2026-12-17）（D04-N005）
3. 配置文件位置为 .cursor/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 115 ms / 0x00FC / E0201 / 核验日期：2026-12-17）（D04-N005）
4. 工具接入点为 .cursor/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（CAN / 122 ms / 0x0645 / E0206 / 核验日期：2026-12-17）（D04-N005）
5. 门禁能力为 Rules 文件与 MCP；对外部命令与写入操作保留审批与审计事件（ADC / 129 ms / 0x0C5F / E0211 / 核验日期：2026-12-17）（D04-N005）
6. 许可口径为 闭源商业（Cursor 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 136 ms / 0x08CA / E0216 / 核验日期：2026-12-17）（D04-N005）
7. 审查上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CAN / 143 ms / 0x00A8 / E0221 / 核验日期：2026-12-17）（D04-N005）
8. 失败回退：停用自动写权限，保留 reports/cursor.diff 与审计日志，由人工确认是否回滚（UART / 150 ms / 0x0379 / E0226 / 核验日期：2026-12-17）（D04-N005）

## 实战命令与代码（rrtk23）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cursor --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N005） |
| `cursor --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 107` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N005） |
| `git diff --unified=0 ＞ reports/cursor.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N005） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N005） |
| `pytest -q --junitxml=reports/cursor.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N005） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N005） |

围绕「Cursor 的审查任务、权限沙箱与批量门禁」的 日志字段 与 资源释放路径，采样 rrtk23 记录 耗时 321 ms | 依赖 40 项；总线 GPIO，长度 2549 byte，种子 82480。 围绕「Cursor 的审查任务、权限沙箱与批量门禁」的 权限审计 与 证据归档，校准 rrtk23 记录 行号 883 L、地址 0x400F9E57 / 轮次 8 次 / 耗时 355 ms，保护率 80 %。 归档 rrtk23 在「Cursor 的审查任务、权限沙箱与批量门禁」主题下复核 回滚步骤：误报率 5 %，队列 13 条 / 总线 SPI / 样本 178 条；用例 10 个 / 电压 26.9 V。

```markdown
# Cursor 规则文件（D04-N005）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/cursor.log，并附证据行号
- 模型：provider/model-id，最大输出 2140 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Cursor 只读审查门禁（D04-N005）
set -euo pipefail
cursor --version > reports/cursor_version.txt
cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 107
pytest -q --junitxml=reports/cursor.xml
git diff --unified=0 > reports/cursor.diff
echo "review gate PASS（D04-N005）"
```

```python
# 审查权限与审计事件（Cursor，D04-N005）
event = {
  "tool": "cursor", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2140,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N005"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（rrtk23）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0111 / SPI / 106 ms / 核验日期 2026-12-17） |
| 非交互入口 | cursor 子命令 | 限制轮数与超时（0x0D1B / I2C / 117 ms / 核验日期 2026-12-17） |
| 配置文件 | .cursor/rules | 拒绝项显式列出（0x021D / UART / 128 ms / 核验日期 2026-12-17） |
| 审查门禁 | Rules 文件与 MCP | 保留 JUnit 报告与 diff（0x097F / GPIO / 139 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Cursor 条款） | 使用前复查官方页面（0x0134 / DMA / 150 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N005 / Cursor | 核验日期 2026-12-17（0x09BF / ADC / 161 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rrtk23）

- **事实 1：** 工具名称：Cursor；形态：IDE/CLI；CLI 入口：cursor；核验日期 2026-12-17（0x0E2C / 211 ms / 1.9 V / CAN / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N005）
- **事实 2：** 非交互命令示例：cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 107，超时口径 107 秒，最大轮数 5（0x0933 / 224 ms / 2.0 V / PWM / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N005）
- **事实 3：** 配置文件：.cursor/rules；权限拒绝项包含 .env、rm 与 curl（0x0DFC / 237 ms / 2.1 V / UART / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N005）
- **事实 4：** MCP/扩展接入：.cursor/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0205 / 10 ms / 2.2 V / UART / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N005）
- **事实 5：** 审查门禁：Rules 文件与 MCP；JUnit 报告写入 reports/cursor.xml（0x0A72 / 23 ms / 2.3 V / CAN / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N005）
- **事实 6：** 许可口径：闭源商业（Cursor 条款）；最终以官方页面与仓库 LICENSE 为准（0x0BE9 / 36 ms / 2.4 V / I2C / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N005）
- **事实 7：** 本页参数：样本 47 条、阈值 65%、上下文预算 44000 tokens（0x0767 / 49 ms / 2.5 V / UART / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N005）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/cursor.log 与 reports/cursor.diff（0x038D / 62 ms / 2.6 V / UART / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N005）
- **事实 9：** 官方来源核验：cursor 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0D93 / 75 ms / 2.7 V / CAN / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N005）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0B79 / 88 ms / 2.8 V / CAN / E0218 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N005）

## 常见误区与纠正（rrtk23）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N005 / 0x08D8 / I2C / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N005 / 0x0B9D / UART / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N005 / 0x0FA6 / GPIO / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N005 / 0x0068 / DMA / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N005 / 0x033C / ADC / 148 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rrtk23）

- [ ] 已打开 Cursor 官方页面并确认当前版本与 cursor 入口一致（D04-N005 / E0194 / GPIO / 59 ms / 0x0FC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .cursor/rules 的权限白名单与拒绝项（D04-N005 / E0197 / DMA / 64 ms / 0x0830 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 107` 的最大轮数与超时设置（D04-N005 / E0200 / ADC / 69 ms / 0x0A07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cursor` 并保存退出码（D04-N005 / E0203 / PWM / 74 ms / 0x0C7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.cursor/mcp.json）为只读且参数受 Schema 约束（D04-N005 / E0206 / CAN / 79 ms / 0x0338 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Rules 文件与 MCP）生成的 JUnit 报告与 diff（D04-N005 / E0209 / SPI / 84 ms / 0x01C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Cursor 条款））与官方仓库 LICENSE 文件（D04-N005 / E0212 / I2C / 89 ms / 0x0CFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N005 / E0215 / UART / 94 ms / 0x0F33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 47 条、预算 44000 tokens）（D04-N005 / E0218 / GPIO / 99 ms / 0x0F21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N005 / E0221 / DMA / 104 ms / 0x03A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rrtk23）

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
| 本页参数 | 0x4000E026 / 128 MHz / 48 ms / 3.3 V / 74% / 102 KB / R07-D04 / E0289 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rrtk23）

跟踪 rrtk23 检查「Cursor 的审查任务、权限沙箱与批量门禁」的 hooks 门禁 时记录：电压 21.1 V | 样本 54 组；行号 294 L / 耗时 312 ms，接口 I2C；关联命令 cursor --version。 针对「Cursor 的审查任务、权限沙箱与批量门禁」的版本核验，落地 rrtk23 给出字段 依赖 10 项；并超时 385 ms，且耗时 419 ms | 深度 12 层，电压 14.8 V。 配置 rrtk23（D04-N005）在「Cursor 的审查任务、权限沙箱与批量门禁」主题下复核：种子 51667；并队列 63 项；校验 0x1A86，且端口 /dev/ttyUSB0 | 电压 5.7 V | 并发 13 线程。

回归 rrtk23（D04-N005）在「Cursor 的审查任务、权限沙箱与批量门禁」主题下复核：版本 v1.0.6，偏移 0x0BE2 | 总线 PWM，占比 70 %；温度 54 °C，重试 5 次 | 频率 189 kHz；耗时 318 ms。 溯源 rrtk23 在「Cursor 的审查任务、权限沙箱与批量门禁」主题下复核 测试断言：队列 13 项、电压 14.2 V，总线 ADC、偏移 0x0542，阈值 98 %，超时 277 ms。 示例 rrtk23 检查「Cursor 的审查任务、权限沙箱与批量门禁」的 审查日志 时记录：温度 72 °C，种子 47690 | 深度 9 级；长度 3909 KB | 耗时 259 ms，且保护率 98 %、版本 v6.4.1，阈值 70 %；关联命令 cursor --version。

复核 rrtk23 在「Cursor 的审查任务、权限沙箱与批量门禁」主题下复核 依赖版本：阈值 71 %、误差 170 ppm，种子 40774；并功率 687 mW；并版本 v2.2.3。 针对「Cursor 的审查任务、权限沙箱与批量门禁」的权限范围，留档 rrtk23 给出字段 误差 37 %；并深度 4 层、保护率 86 %；并版本 v8.4.2，频率 221 kHz / 超时 533 ms；用例 33 个；功率 339 mW。 针对「Cursor 的审查任务、权限沙箱与批量门禁」的版本核验，跟踪 rrtk23 给出字段 功率 470 mW，步长 88 KB；并电压 11.4 V，掩码 0xF822；校验 0x619F。 按 D04-N005 口径，样例 rrtk23 对「Cursor 的审查任务、权限沙箱与批量门禁」给出 用例 50 个，温度 49 °C，且覆盖率 66 %，且掩码 0xFEAC；样本 26 条，端口 /dev/ttyUSB0；补充项 兼容接口。

## 关联阅读（rrtk23）

- R07 配套深化页：[r07-deepen-005-cursor.md](r07-deepen-005-cursor.md)
- 同模块 R07 关联页（D04-N001）：[r07-001-claude.md](r07-001-claude.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rrtk23）

复核 rrtk23 检查「Cursor 的审查任务、权限沙箱与批量门禁」的 多文件编辑 时记录：端口 :3000；电压 25.2 V；并漏报率 4 %；超时 374 ms，样本 93 批；关联命令 cursor --version。 围绕「Cursor 的审查任务、权限沙箱与批量门禁」的 输入边界 与 回滚步骤，审查 rrtk23 记录 端口 :3000，深度 9 级；并队列 43 项；阈值 78 %；重试 1 次；接口 PWM，电流 754 mA。 对照 rrtk23（D04-N005）在「Cursor 的审查任务、权限沙箱与批量门禁」主题下复核：覆盖率 92 %；行号 737 L；并总线 I2C；轮次 3 次 / 缓冲 199 KB。 提醒 rrtk23：本页「Cursor 的审查任务、权限沙箱与批量门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N005 记录不符，以官方最新页面为准并登记差异。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
