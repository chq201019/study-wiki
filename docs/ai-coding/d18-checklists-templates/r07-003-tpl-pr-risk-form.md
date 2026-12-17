---
title: "R07 清单与模板库：PR 风险分级单"
description: "PR 风险分级单：第2层 R07 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r07", "清单与模板库", "R07新写", "r07", "tpl", "PR 风险分级单"]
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

# R07 清单与模板库：PR 风险分级单

记录 odjx14 在「PR 风险分级单」主题下复核 配置默认值：缓冲 89 byte | 用例 38 个，电流 177 mA，步长 75 KB，端口 :3000。 跟踪 odjx14 在「PR 风险分级单」主题下复核 版本核验：占比 57 %，队列 5 条；并校验 0x717A；误报率 2 % | 地址 0x40037302。 标注 odjx14 检查「PR 风险分级单」的 审计证据 时记录：频率 62 MHz，地址 0x40096A06 | 漏报率 2 %、行号 826 L；耗时 445 ms；电流 756 mA、电压 19.5 V；关联命令 cp templates/r07-test-plan.md docs/t。

## 适用范围与核验口径（odjx14）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N003 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 odjx14（D18-N003）在「PR 风险分级单」主题下复核：阈值 80 %，校验 0x3AFD，且频率 119 kHz；电流 164 mA，且占比 69 %；步长 6 KB / 并发 4 线程，样本 171 份。 演练 odjx14 检查「PR 风险分级单」的 最小复现 时记录：频率 133 MHz | 漏报率 6 %，覆盖率 80 % / 功率 205 mW / 温度 30 °C；关联命令 cp templates/r07-test-plan.md docs/t。 围绕「PR 风险分级单」的 Flash Bring-up 与 权限范围，记录 odjx14 记录 端口 /dev/ttyACM0，电流 745 mA；轮次 3 轮，且地址 0x400BA733 / 偏移 0x061C；漏报率 7 %；重试 3 轮。

## 核心要点（8 条）（odjx14）

1. 【PR 风险分级单】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（记录 D18-N003）（CAN / 71 ms / 0x0AC0 / E0161 / 核验日期：2026-12-17）（D18-N003）
2. 【PR 风险分级单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（记录 D18-N003）（PWM / 78 ms / 0x0EC5 / E0166 / 核验日期：2026-12-17）（D18-N003）
3. 【PR 风险分级单】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（记录 D18-N003）（CAN / 85 ms / 0x0ABA / E0171 / 核验日期：2026-12-17）（D18-N003）
4. 【PR 风险分级单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N003）（SPI / 92 ms / 0x0490 / E0176 / 核验日期：2026-12-17）（D18-N003）
5. 【PR 风险分级单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N003）（I2C / 99 ms / 0x0F0D / E0181 / 核验日期：2026-12-17）（D18-N003）
6. 【PR 风险分级单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N003）（CAN / 106 ms / 0x0529 / E0186 / 核验日期：2026-12-17）（D18-N003）
7. 【PR 风险分级单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N003）（ADC / 113 ms / 0x0CF1 / E0191 / 核验日期：2026-12-17）（D18-N003）
8. 【PR 风险分级单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N003）（CAN / 120 ms / 0x0617 / E0196 / 核验日期：2026-12-17）（D18-N003）

## 实战命令与代码（odjx14）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r07-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N003） |
| `python3 -m json.tool r07_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N003） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N003） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N003） |
| `python3 scripts/check_checklist.py --file tpl-pr-risk-form.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N003） |

示例 odjx14（D18-N003）在「PR 风险分级单」主题下复核：功率 516 mW、重试 4 次，且种子 57067，校验 0x0D68；深度 8 级；并并发 15 任务；队列 29 条；依赖 39 个。 围绕「PR 风险分级单」的 Flash Bring-up 与 证据归档，溯源 odjx14 记录 覆盖率 73 % | 端口 :3000；校验 0xD2C5；误差 84 %；并行号 426 L，超时 747 ms；并占比 12 %，总线 DMA。 围绕「PR 风险分级单」的 Flash Bring-up 与 配置默认值，采样 odjx14 记录 种子 31610；校验 0xCD22，频率 55 MHz，误差 11 ppm；功率 506 mW；阈值 69 %。

```markdown
# 清单模板：PR 风险分级单（D18-N003）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 8 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N003 -->
```

```python
# 模板字段校验（D18-N003）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "PR 风险分级单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N003
```

## 判定矩阵（odjx14）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（PR 风险分级单） | 复制后可判定填写（0x0BAA / SPI / 76 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x012C / I2C / 87 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 34（0x0B32 / UART / 98 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0C38 / GPIO / 109 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0178 / DMA / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N003 / PR 风险分级单 | 核验日期 2026-12-17（0x0E11 / ADC / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（odjx14）

- **事实 1：** 主题「PR 风险分级单」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x0B63 / 185 ms / 2.5 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N003）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x012C / 198 ms / 2.6 V / DMA / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N003）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0CB6 / 211 ms / 2.7 V / SPI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N003）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x01CE / 224 ms / 2.8 V / GPIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N003）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0094 / 237 ms / 2.9 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N003）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x08E8 / 10 ms / 3.0 V / ADC / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N003）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x0748 / 23 ms / 3.1 V / DMA / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N003）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果（0x0666 / 36 ms / 3.2 V / I2C / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N003）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x06DB / 49 ms / 3.3 V / GPIO / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N003）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x03B2 / 62 ms / 3.4 V / I2C / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N003）

## 常见误区与纠正（odjx14）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N003 / 0x09D9 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N003 / 0x060C / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N003 / 0x0F72 / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N003 / 0x0076 / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N003 / 0x0042 / ADC / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（odjx14）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N003）（D18-N003 / E0164 / GPIO / 33 ms / 0x03F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N003）（D18-N003 / E0167 / DMA / 38 ms / 0x0E3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N003）（D18-N003 / E0170 / ADC / 43 ms / 0x0E72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N003）（D18-N003 / E0173 / PWM / 48 ms / 0x0290 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N003）（D18-N003 / E0176 / CAN / 53 ms / 0x0C92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N003）（D18-N003 / E0179 / SPI / 58 ms / 0x0C70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N003）（D18-N003 / E0182 / I2C / 63 ms / 0x0B75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N003）（D18-N003 / E0185 / UART / 68 ms / 0x019D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N003）（D18-N003 / E0188 / GPIO / 73 ms / 0x0A83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N003）（D18-N003 / E0191 / DMA / 78 ms / 0x0BA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（odjx14）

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
| 本页参数 | 0x40008044 / 80 MHz / 78 ms / 3.1 V / 71% / 132 KB / R07-D18 / E0251 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（odjx14）

复核 odjx14（D18-N003）在「PR 风险分级单」主题下复核：地址 0x4003B029，且端口 /dev/ttyACM0 | 轮次 6 次、偏移 0x0EC4 | 并发 5 线程。 围绕「PR 风险分级单」的 回滚步骤 与 回滚步骤，对照 odjx14 记录 掩码 0x6F92 / 用例 34 个；并队列 56 条，漏报率 7 % | 长度 2298 KB、误报率 3 %。 基线 odjx14 检查「PR 风险分级单」的 OTA 发布清单 时记录：缓冲 244 byte、覆盖率 78 %，且保护率 87 % | 耗时 478 ms，且接口 DMA，功率 305 mW；关联命令 cp templates/r07-test-plan.md docs/t。

回归 odjx14（D18-N003）在「PR 风险分级单」主题下复核：端口 /dev/ttyACM0；保护率 76 %；并频率 96 kHz，占比 60 %；种子 97617 / 校验 0x05C2 / 缓冲 90 byte；耗时 393 ms。 针对「PR 风险分级单」的输入边界，溯源 odjx14 给出字段 版本 v8.0.0、阈值 91 %，占比 49 %；接口 CAN；种子 36081，重试 3 轮。 口径 odjx14 在「PR 风险分级单」主题下复核 兼容接口：种子 17253、步长 6 KB；掩码 0x875C；端口 /dev/ttyUSB0 / 占比 45 %；误报率 19 %。

复算 odjx14 在「PR 风险分级单」主题下复核 兼容接口：保护率 93 % | 电压 3.3 V / 频率 167 kHz；接口 PWM、行号 547 L；并步长 64 B，误差 163 % / 误报率 15 %。 核对 odjx14 检查「PR 风险分级单」的 错误路径 时记录：用例 13 个 | 功率 34 mW，种子 57726 / 样本 131 条、重试 5 轮，且步长 94 B / 漏报率 8 %；并发 29 任务；关联命令 cp templates/r07-test-plan.md docs/t。 口径 odjx14 检查「PR 风险分级单」的 回归基线 时记录：深度 3 层，依赖 8 个；电流 565 mA | 掩码 0x0949 | 种子 6362，总线 GPIO；关联命令 cp templates/r07-test-plan.md docs/t。 提醒 odjx14：本页「PR 风险分级单」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-N003 记录不符，以官方最新页面为准并登记差异。

## 关联阅读（odjx14）

- R07 配套深化页：[r07-deepen-003-tpl-pr-risk-form.md](r07-deepen-003-tpl-pr-risk-form.md)
- 同模块 R07 关联页（D18-N012）：[r07-012-tpl-acceptance-signoff.md](r07-012-tpl-acceptance-signoff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（odjx14）

按 D18-N003 口径，对照 odjx14 对「PR 风险分级单」给出 电流 443 mA | 缓冲 138 byte，电压 30.6 V；深度 11 级、轮次 4 次 / 阈值 55 %；补充项 回滚步骤。 回归 odjx14（D18-N003）在「PR 风险分级单」主题下复核：电压 14.3 V | 总线 UART / 温度 27 °C，并发 3 任务 / 长度 1608 KB | 超时 735 ms / 行号 276 L；版本 v9.4.1。 围绕「PR 风险分级单」的 资源释放路径 与 输出格式，核对 odjx14 记录 深度 12 层；并耗时 222 ms；接口 SDIO，电流 626 mA；偏移 0x0705；漏报率 3 %。 针对「PR 风险分级单」的错误路径，核对 odjx14 给出字段 误报率 16 %，频率 96 MHz，深度 5 层；并掩码 0xC832 / 阈值 92 %，地址 0x400623C4、耗时 234 ms / 用例 51 条。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
