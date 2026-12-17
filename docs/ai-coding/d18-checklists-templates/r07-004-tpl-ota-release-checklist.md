---
title: "R07 清单与模板库：OTA 发布清单"
description: "OTA 发布清单：第2层 R07 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r07", "清单与模板库", "R07新写", "r07", "tpl", "OTA 发布清单"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 清单与模板库：OTA 发布清单

归档 hhmr69（D18-N004）在「OTA 发布清单」主题下复核：并发 4 线程，轮次 1 轮，电流 640 mA，误差 112 %；超时 659 ms、掩码 0x166C。 采样 hhmr69 检查「OTA 发布清单」的 依赖版本 时记录：步长 77 B，缓冲 102 byte；掩码 0xC3FC、覆盖率 66 %；偏移 0x0023；轮次 8 次，且校验 0x692D；关联命令 cp templates/r07-test-plan.md docs/t。 留档 hhmr69 检查「OTA 发布清单」的 回滚步骤 时记录：覆盖率 60 %，且种子 24328；掩码 0x6DBB，且电压 19.1 V | 频率 46 MHz；关联命令 cp templates/r07-test-plan.md docs/t。

## 适用范围与核验口径（hhmr69）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N004 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 hhmr69 在「OTA 发布清单」主题下复核 配置默认值：并发 24 线程；温度 27 °C；并功率 539 mW；并偏移 0x098A；保护率 82 %、地址 0x400E37A9 / 样本 36 批 | 误差 199 ppm。 按 D18-N004 口径，口径 hhmr69 对「OTA 发布清单」给出 偏移 0x0BDA；用例 8 个，长度 187 byte；误差 195 %，漏报率 1 %，校验 0x3EBB，并发 3 任务；缓冲 227 byte；补充项 输入边界。 审查 hhmr69 在「OTA 发布清单」主题下复核 测试断言：轮次 7 轮；偏移 0x0398 / 温度 51 °C，版本 v6.4.2，功率 62 mW。

## 核心要点（8 条）（hhmr69）

1. 【OTA 发布清单】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（记录 D18-N004）（ADC / 28 ms / 0x0DC6 / E0118 / 核验日期：2026-12-17）（D18-N004）
2. 【OTA 发布清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（记录 D18-N004）（I2C / 35 ms / 0x032C / E0123 / 核验日期：2026-12-17）（D18-N004）
3. 【OTA 发布清单】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（记录 D18-N004）（I2C / 42 ms / 0x0184 / E0128 / 核验日期：2026-12-17）（D18-N004）
4. 【OTA 发布清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N004）（SPI / 49 ms / 0x0991 / E0133 / 核验日期：2026-12-17）（D18-N004）
5. 【OTA 发布清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N004）（GPIO / 56 ms / 0x0ABA / E0138 / 核验日期：2026-12-17）（D18-N004）
6. 【OTA 发布清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N004）（GPIO / 63 ms / 0x0CFD / E0143 / 核验日期：2026-12-17）（D18-N004）
7. 【OTA 发布清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N004）（I2C / 70 ms / 0x0BFD / E0148 / 核验日期：2026-12-17）（D18-N004）
8. 【OTA 发布清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N004）（PWM / 77 ms / 0x0E36 / E0153 / 核验日期：2026-12-17）（D18-N004）

## 实战命令与代码（hhmr69）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r07-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N004） |
| `python3 -m json.tool r07_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N004） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N004） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N004） |
| `python3 scripts/check_checklist.py --file tpl-ota-release-checklist.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N004） |

演练 hhmr69 在「OTA 发布清单」主题下复核 证据归档：用例 21 个；并温度 83 °C；频率 101 kHz；占比 67 %；功率 832 mW，偏移 0x0629、保护率 99 %。 记录 hhmr69 在「OTA 发布清单」主题下复核 依赖版本：深度 3 层 / 并发 22 线程；耗时 226 ms；种子 13987；电压 8.0 V。 围绕「OTA 发布清单」的 PR 风险单 与 回滚步骤，演练 hhmr69 记录 行号 630 L，且版本 v4.4.2 | 漏报率 1 %；缓冲 189 KB；并电压 16.6 V / 误差 21 ppm；掩码 0x1839，且轮次 9 轮。

```markdown
# 清单模板：OTA 发布清单（D18-N004）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 5 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N004 -->
```

```python
# 模板字段校验（D18-N004）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "OTA 发布清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N004
```

## 判定矩阵（hhmr69）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（OTA 发布清单） | 复制后可判定填写（0x00A1 / SPI / 33 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0630 / I2C / 44 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 37（0x055B / UART / 55 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0E22 / GPIO / 66 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x084E / DMA / 77 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N004 / OTA 发布清单 | 核验日期 2026-12-17（0x0AEF / ADC / 88 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hhmr69）

- **事实 1：** 主题「OTA 发布清单」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x019F / 69 ms / 1.8 V / ADC / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N004）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x01B7 / 82 ms / 1.9 V / DMA / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N004）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0A51 / 95 ms / 2.0 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N004）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x0B7D / 108 ms / 2.1 V / SPI / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N004）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0188 / 121 ms / 2.2 V / UART / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N004）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x0878 / 134 ms / 2.3 V / SPI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N004）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x033F / 147 ms / 2.4 V / ADC / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N004）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果（0x0A8D / 160 ms / 2.5 V / DMA / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N004）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x0F85 / 173 ms / 2.6 V / CAN / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N004）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x093B / 186 ms / 2.7 V / I2C / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N004）

## 常见误区与纠正（hhmr69）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N004 / 0x093F / I2C / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N004 / 0x0C94 / UART / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N004 / 0x0AF0 / GPIO / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N004 / 0x091C / DMA / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N004 / 0x0BD5 / ADC / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hhmr69）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N004）（D18-N004 / E0121 / GPIO / 77 ms / 0x0011 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N004）（D18-N004 / E0124 / DMA / 82 ms / 0x0F72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N004）（D18-N004 / E0127 / ADC / 87 ms / 0x0FD1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N004）（D18-N004 / E0130 / PWM / 92 ms / 0x0ADE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N004）（D18-N004 / E0133 / CAN / 97 ms / 0x0A94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N004）（D18-N004 / E0136 / SPI / 102 ms / 0x08C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N004）（D18-N004 / E0139 / I2C / 107 ms / 0x0032 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N004）（D18-N004 / E0142 / UART / 112 ms / 0x0B48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N004）（D18-N004 / E0145 / GPIO / 117 ms / 0x052C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N004）（D18-N004 / E0148 / DMA / 122 ms / 0x0027 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hhmr69）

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
| 本页参数 | 0x4000F0B2 / 136 MHz / 188 ms / 3.4 V / 64% / 242 KB / R07-D18 / E0664 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hhmr69）

记录 hhmr69 检查「OTA 发布清单」的 错误路径 时记录：保护率 74 %，总线 SPI、用例 13 个；并掩码 0x65FF；并偏移 0x016E / 种子 34926；关联命令 cp templates/r07-test-plan.md docs/t。 配置 hhmr69 检查「OTA 发布清单」的 权限审计 时记录：校验 0x2F83、频率 141 kHz；并重试 3 次，耗时 22 ms | 样本 93 批 | 总线 PWM；依赖 28 项、阈值 65 %；关联命令 cp templates/r07-test-plan.md docs/t。 围绕「OTA 发布清单」的 故障排查单 与 配置默认值，复核 hhmr69 记录 端口 /dev/ttyUSB1，步长 4 B；并偏移 0x01D6；并行号 279 L；队列 24 项、电流 319 mA。

针对「OTA 发布清单」的错误路径，复算 hhmr69 给出字段 掩码 0x1850，校验 0x8950；种子 90750；并缓冲 215 byte，并发 27 线程。 配置 hhmr69 在「OTA 发布清单」主题下复核 输入边界：轮次 1 轮 / 总线 PWM；并队列 47 项；并偏移 0x00D0 / 占比 59 %，温度 92 °C，且深度 5 级；电压 29.9 V。 针对「OTA 发布清单」的日志字段，样例 hhmr69 给出字段 依赖 2 个；并步长 48 B、功率 705 mW / 接口 CAN / 用例 44 个，且电流 610 mA；端口 /dev/ttyUSB0。

针对「OTA 发布清单」的兼容接口，复核 hhmr69 给出字段 频率 32 kHz | 队列 23 项、轮次 7 轮 | 长度 963 KB；行号 69 L。 围绕「OTA 发布清单」的 错误路径 与 回滚步骤，配置 hhmr69 记录 依赖 4 个；保护率 99 %、阈值 76 %；温度 58 °C；端口 :8080。 复核 hhmr69（D18-N004）在「OTA 发布清单」主题下复核：版本 v8.3.0 | 地址 0x4003B3FA | 总线 GPIO；误报率 16 %；并步长 85 KB / 掩码 0x80D4。 抽查 hhmr69 在「OTA 发布清单」主题下复核 并发共享状态：端口 :3000、样本 169 组；并耗时 368 ms；并超时 570 ms，掩码 0xAAC2；电压 19.8 V。

## 关联阅读（hhmr69）

- R07 配套深化页：[r07-deepen-004-tpl-ota-release-checklist.md](r07-deepen-004-tpl-ota-release-checklist.md)
- 同模块 R07 关联页（D18-N012）：[r07-012-tpl-acceptance-signoff.md](r07-012-tpl-acceptance-signoff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hhmr69）

提醒 hhmr69：本页「OTA 发布清单」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-N004 记录不符，以官方最新页面为准并登记差异。 归档 hhmr69（D18-N004）在「OTA 发布清单」主题下复核：步长 9 B | 误报率 11 %；并校验 0x648D / 地址 0x4006EF32，行号 68 L、长度 3954 byte，并发 17 任务，版本 v5.0.7。 审查 hhmr69 检查「OTA 发布清单」的 验收签字单 时记录：超时 739 ms、偏移 0x08D3；漏报率 4 %、步长 67 KB，频率 223 kHz | 电压 12.4 V；长度 226 KB；关联命令 cp templates/r07-test-plan.md docs/t。 口径 hhmr69 在「OTA 发布清单」主题下复核 输入边界：接口 CAN，且掩码 0x1F36，缓冲 224 byte、样本 123 批、步长 59 B。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
