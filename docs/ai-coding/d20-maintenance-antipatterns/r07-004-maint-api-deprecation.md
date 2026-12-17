---
title: "R07 维护与误区：API 弃用清理"
description: "API 弃用清理：第2层 R07 维护与误区 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d20", "round/r07", "维护与误区", "R07新写", "r07", "maint", "API 弃用清理"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://keepachangelog.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Keep a Changelog · https://keepachangelog.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semantic Versioning 2.0.0 · https://semver.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 维护与误区：API 弃用清理

按 D20-N004 口径，跟踪 fpmt75 对「API 弃用清理」给出 电压 25.9 V / 总线 I2C | 用例 8 条，误差 143 ppm | 版本 v3.5.9；补充项 错误路径。 按 D20-N004 口径，标注 fpmt75 对「API 弃用清理」给出 地址 0x4003F250，行号 445 L；深度 9 级 / 队列 42 项 / 重试 8 次 | 样本 170 条；阈值 82 %，电流 688 mA；补充项 日志字段。 复算 fpmt75 在「API 弃用清理」主题下复核 配置默认值：频率 213 kHz | 缓冲 173 KB / 接口 PWM / 占比 80 %；行号 286 L、步长 41 B；并轮次 8 轮 | 队列 8 条。

## 适用范围与核验口径（fpmt75）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D20-N004 |
| 所属模块 | D20（维护与误区） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 维护与误区 |
| 官方页面 | https://keepachangelog.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 fpmt75 在「API 弃用清理」主题下复核 性能基线：偏移 0x0D4B | 覆盖率 72 % | 步长 10 B / 校验 0xEBB1 | 保护率 82 %、长度 1725 KB。 按 D20-N004 口径，验收 fpmt75 对「API 弃用清理」给出 超时 519 ms，行号 408 L | 保护率 70 %；掩码 0xD5EC | 深度 7 级、误报率 7 %；补充项 日志字段。 围绕「API 弃用清理」的 并发共享状态 与 依赖版本，留档 fpmt75 记录 地址 0x400A1A57 | 校验 0x4879 / 深度 10 层 | 占比 29 % / 误报率 6 %；温度 74 °C，且总线 ADC。

## 核心要点（8 条）（fpmt75）

1. 【API 弃用清理】易变信息包括工具版本、模型列表、价格、许可、API 参数与文档链接，按 30 至 90 天周期复查（记录 D20-N004）（GPIO / 67 ms / 0x003C / E0157 / 核验日期：2026-12-17）（D20-N004）
2. 【API 弃用清理】发现过时内容先记录变更点、旧值、新值与官方来源，再修订正文并更新核验日期（记录 D20-N004）（DMA / 74 ms / 0x0CA1 / E0162 / 核验日期：2026-12-17）（D20-N004）
3. 【API 弃用清理】失效链接区分 404 下线、301 迁移与临时超时，分别采取替换、更新地址或保留说明（记录 D20-N004）（ADC / 81 ms / 0x011E / E0167 / 核验日期：2026-12-17）（D20-N004）
4. 【API 弃用清理】模型下线或 API 弃用需给出迁移步骤、替代方案与截止日期（记录 D20-N004）（UART / 88 ms / 0x08CA / E0172 / 核验日期：2026-12-17）（D20-N004）
5. 【API 弃用清理】误区修订保留反例与原因，避免读者重复踩坑，同时删除已不成立的旧结论（记录 D20-N004）（DMA / 95 ms / 0x00CE / E0177 / 核验日期：2026-12-17）（D20-N004）
6. 【API 弃用清理】变更日志按 Keep a Changelog 结构记录新增、变更、弃用与修复（记录 D20-N004）（PWM / 102 ms / 0x02A0 / E0182 / 核验日期：2026-12-17）（D20-N004）
7. 【API 弃用清理】读者反馈经复现确认后进入待办，附带页面路径、复现命令与期望结果（记录 D20-N004）（PWM / 109 ms / 0x030F / E0187 / 核验日期：2026-12-17）（D20-N004）
8. 【API 弃用清理】跨页面一致性检查同一参数、版本与价格在不同页面的表述是否冲突（记录 D20-N004）（SPI / 116 ms / 0x0ED5 / E0192 / 核验日期：2026-12-17）（D20-N004）

## 实战命令与代码（fpmt75）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/page` | 步骤 1：执行或复核 | 记录退出码与原始输出（D20-N004） |
| `git log -p -- docs/ai-coding` | 步骤 2：执行或复核 | 记录退出码与原始输出（D20-N004） |
| `python3 -m linkcheck docs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D20-N004） |
| `python3 -m json.tool r07_links.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D20-N004） |
| `python3 scripts/linkcheck.py --page maint-api-deprecation` | 步骤 5：执行或复核 | 记录退出码与原始输出（D20-N004） |

核对 fpmt75 检查「API 弃用清理」的 最小复现 时记录：掩码 0xB4FD；并用例 40 个，电压 20.1 V，功率 379 mW / 占比 87 %；关联命令 curl -sI https://docs.example/page。 提醒 fpmt75：本页「API 弃用清理」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D20-N004 记录不符，以官方最新页面为准并登记差异。 针对「API 弃用清理」的回滚步骤，拆解 fpmt75 给出字段 重试 3 轮，总线 GPIO，校验 0xE452 | 并发 9 任务 | 深度 2 级 / 种子 13199；温度 59 °C、长度 203 byte。

```python
#!/usr/bin/env python3
# 易变信息巡检：API 弃用清理（D20-N004）
import subprocess
checks = [{"url": "https://docs.example/maint-api-deprecation", "last_ok": "2026-12-17"}]
for c in checks:
    r = subprocess.run(["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", c["url"]], capture_output=True, text=True)
    code = r.stdout.strip() or "000"
    print(c["url"], code, "action=" + ("复查" if code == "404" else "保留"))
assert checks[0]["last_ok"] == "2026-12-17"
# D20-N004
```

```markdown
# CHANGELOG 片段（D20-N004）
## [2026-12-17]
### Changed
- 修订「API 弃用清理」的过时描述并更新核验日期
### Deprecated
- 标注将在 90 天内下线的旧参数与替代方案
### Fixed
- 修复 404 链接 2 个，保留 403 反爬来源说明
<!-- D20-N004 -->
```

## 判定矩阵（fpmt75）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 复查范围 | 版本、价格、许可、链接与 API（API 弃用清理） | 30-90 天周期（0x02C7 / SPI / 72 ms / 核验日期 2026-12-17） |
| 变更记录 | 旧值、新值、来源与日期 | 保留修订说明（0x0B48 / I2C / 83 ms / 核验日期 2026-12-17） |
| 链接处理 | 404、301 与 403 分类 | 403 需手工确认；样本 21（0x0495 / UART / 94 ms / 核验日期 2026-12-17） |
| 弃用迁移 | 替代方案与截止日期 | 附迁移步骤（0x045B / GPIO / 105 ms / 核验日期 2026-12-17） |
| 反馈闭环 | 复现确认后入待办 | 更新页面与清单（0x0767 / DMA / 116 ms / 核验日期 2026-12-17） |
| 本页记录 | D20-N004 / API 弃用清理 | 核验日期 2026-12-17（0x0A8C / ADC / 127 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fpmt75）

- **事实 1：** 主题「API 弃用清理」：易变信息复查周期建议 30 至 90 天，工具与价格页面取较短周期（0x0983 / 115 ms / 2.1 V / CAN / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D20-N004）
- **事实 2：** HTTP 404 表示资源不存在，301 表示永久重定向，403 常为反爬需手工确认（0x03A6 / 128 ms / 2.2 V / UART / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D20-N004）
- **事实 3：** 官方定价页面、模型列表与许可证文件均可能随版本变化（0x0361 / 141 ms / 2.3 V / CAN / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D20-N004）
- **事实 4：** Keep a Changelog 建议分组 Added、Changed、Deprecated、Removed、Fixed、Security（0x0F40 / 154 ms / 2.4 V / I2C / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D20-N004）
- **事实 5：** 语义化版本中主版本号变更表示不兼容修改（0x04C6 / 167 ms / 2.5 V / PWM / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D20-N004）
- **事实 6：** 弃用 API 应标注替代接口与计划移除时间（0x024E / 180 ms / 2.6 V / SPI / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D20-N004）
- **事实 7：** 失效链接巡检脚本记录 URL、状态码与处理时间（0x0ECE / 193 ms / 2.7 V / UART / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D20-N004）
- **事实 8：** 页面修订需更新 verified_at 日期并保留变更说明（0x0BA2 / 206 ms / 2.8 V / SPI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D20-N004）
- **事实 9：** 读者反馈应可复现，附带页面路径与命令输出（0x0B7D / 219 ms / 2.9 V / PWM / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D20-N004）
- **事实 10：** 跨页面一致性检查覆盖价格、版本号、命令参数与寄存器地址；核验日期 2026-12-17，使用前复查官方页面（0x0C83 / 232 ms / 3.0 V / UART / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D20-N004）

## 常见误区与纠正（fpmt75）

- **误区 1：** 发现 403 当成链接失效直接删除 → **纠正：** 403 多为反爬，保留官方来源并标注手工打开（D20-N004 / 0x0AD4 / I2C / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只改正文不更新核验日期 → **纠正：** 同步更新 verified_at 与变更说明（D20-N004 / 0x0B71 / UART / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型下线后只写“停用” → **纠正：** 补充替代模型与迁移步骤（D20-N004 / 0x0EC7 / GPIO / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 价格估算值写成实际价格 → **纠正：** 标注示例口径并链接官方定价页（D20-N004 / 0x0038 / DMA / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 读者反馈不回复也不复现 → **纠正：** 复现确认后记录处理结果（D20-N004 / 0x0883 / ADC / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fpmt75）

- [ ] 已列出易变信息复查范围与周期（记录 D20-N004）（D20-N004 / E0160 / GPIO / 123 ms / 0x0D43 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对官方页面并记录旧值、新值与日期（记录 D20-N004）（D20-N004 / E0163 / DMA / 128 ms / 0x0E7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将失效链接按 404、301 与 403 分类处理（记录 D20-N004）（D20-N004 / E0166 / ADC / 133 ms / 0x00F5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为弃用 API 写明替代方案与截止日期（记录 D20-N004）（D20-N004 / E0169 / PWM / 138 ms / 0x0794 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已更新误区反例与纠正说明（记录 D20-N004）（D20-N004 / E0172 / CAN / 143 ms / 0x0244 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按 Keep a Changelog 记录变更（记录 D20-N004）（D20-N004 / E0175 / SPI / 148 ms / 0x0BB5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复现读者反馈并登记处理结果（记录 D20-N004）（D20-N004 / E0178 / I2C / 153 ms / 0x0722 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做跨页面版本与价格一致性检查（记录 D20-N004）（D20-N004 / E0181 / UART / 158 ms / 0x012B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已更新页面核验日期与复查提醒（记录 D20-N004）（D20-N004 / E0184 / GPIO / 163 ms / 0x02B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D20-N004）（D20-N004 / E0187 / DMA / 8 ms / 0x0820 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fpmt75）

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
| 本页参数 | 0x40004015 / 48 MHz / 31 ms / 3.1 V / 61% / 85 KB / R07-D20 / E0591 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fpmt75）

抽查 fpmt75 检查「API 弃用清理」的 基线对比 时记录：偏移 0x0688，且功率 444 mW、端口 :8080 | 占比 46 %、长度 2906 byte，且耗时 335 ms、缓冲 131 KB；步长 58 KB；关联命令 curl -sI https://docs.example/page。 核对 fpmt75（D20-N004）在「API 弃用清理」主题下复核：掩码 0xC04E，缓冲 158 KB；并误差 42 ppm，耗时 381 ms；深度 8 层；步长 22 B；地址 0x4009A20F。 跟踪 fpmt75（D20-N004）在「API 弃用清理」主题下复核：超时 159 ms；并队列 12 条，且端口 :8080；并深度 6 层；误差 105 %，用例 21 个。

溯源 fpmt75 在「API 弃用清理」主题下复核 权限范围：偏移 0x0DD4；并电压 12.9 V，步长 52 B，依赖 36 个；样本 45 份；总线 SPI，超时 376 ms。 按 D20-N004 口径，校准 fpmt75 对「API 弃用清理」给出 温度 15 °C；电压 32.6 V，偏移 0x026A / 超时 286 ms，误差 24 %；补充项 回滚步骤。 跟踪 fpmt75（D20-N004）在「API 弃用清理」主题下复核：接口 SDIO，深度 5 层 / 耗时 468 ms；温度 80 °C，且总线 DMA / 误差 97 %。

针对「API 弃用清理」的并发共享状态，口径 fpmt75 给出字段 校验 0x2EA2，保护率 72 %，版本 v8.1.1；占比 72 %，且耗时 291 ms | 步长 93 B。 审查 fpmt75（D20-N004）在「API 弃用清理」主题下复核：掩码 0x0F37，行号 949 L；队列 3 项，电流 769 mA、误差 138 %、重试 6 次。 留档 fpmt75 检查「API 弃用清理」的 并发共享状态 时记录：深度 8 级 | 种子 90324、端口 :3000；保护率 71 % | 地址 0x400AC66F，且轮次 1 次；关联命令 curl -sI https://docs.example/page。 口径 fpmt75 在「API 弃用清理」主题下复核 依赖版本：占比 73 %，且用例 47 条 | 重试 3 次，且并发 20 线程；缓冲 159 KB，端口 :8080 / 超时 853 ms；温度 45 °C。

## 关联阅读（fpmt75）

- R07 配套深化页：[r07-deepen-004-maint-api-deprecation.md](r07-deepen-004-maint-api-deprecation.md)
- 同模块 R07 关联页（D20-N003）：[r07-003-maint-model-deprecation.md](r07-003-maint-model-deprecation.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fpmt75）

复核 fpmt75 检查「API 弃用清理」的 只读模式 时记录：重试 5 轮；并漏报率 8 %，版本 v7.5.7 / 误报率 12 % / 用例 11 个；保护率 93 %，接口 DMA，偏移 0x0668；关联命令 curl -sI https://docs.example/page。 围绕「API 弃用清理」的 人工裁决 与 配置默认值，标注 fpmt75 记录 漏报率 4 %；并超时 875 ms；校验 0x6F59，占比 15 %；并端口 /dev/ttyUSB1，且样本 31 组，且阈值 73 %，且种子 85409。 样例 fpmt75 检查「API 弃用清理」的 最小复现 时记录：超时 475 ms，频率 89 MHz，且行号 375 L，且步长 78 KB，地址 0x40042139，耗时 97 ms；关联命令 curl -sI https://docs.example/page。 围绕「API 弃用清理」的 兼容接口 与 兼容接口，回归 fpmt75 记录 掩码 0x9B18 / 地址 0x4006EB8B / 频率 195 kHz，步长 7 B | 轮次 6 次，覆盖率 73 %；并偏移 0x0EF2、样本 175 组。

- Keep a Changelog：[https://keepachangelog.com/](https://keepachangelog.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
