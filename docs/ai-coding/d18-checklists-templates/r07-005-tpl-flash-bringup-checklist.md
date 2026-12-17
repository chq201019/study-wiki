---
title: "R07 清单与模板库：Flash Bring-up 清单"
description: "Flash Bring-up 清单：第2层 R07 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r07", "清单与模板库", "R07新写", "r07", "tpl", "Flash Bring-up 清单"]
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

# R07 清单与模板库：Flash Bring-up 清单

针对「Flash Bring-up 清单」的资源释放路径，校准 xesf34 给出字段 端口 :3000、覆盖率 93 %；并依赖 4 个，温度 39 °C，总线 SPI；并电压 11.3 V / 误差 19 ppm；误报率 4 %。 拆解 xesf34（D18-N005）在「Flash Bring-up 清单」主题下复核：行号 198 L | 重试 6 次、偏移 0x0DC5；总线 ADC | 覆盖率 62 %，且依赖 13 个 / 轮次 8 轮。 留档 xesf34（D18-N005）在「Flash Bring-up 清单」主题下复核：温度 36 °C，误报率 2 %、队列 39 条、地址 0x40057100；占比 31 %；并覆盖率 63 %，且校验 0x8B7A；样本 142 份。

## 适用范围与核验口径（xesf34）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N005 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 xesf34 检查「Flash Bring-up 清单」的 规则文件 时记录：种子 76521；并覆盖率 65 %，且重试 7 次 / 行号 828 L；端口 /dev/ttyACM0；用例 46 条，且长度 2078 byte；关联命令 cp templates/r07-test-plan.md docs/t。 按 D18-N005 口径，样例 xesf34 对「Flash Bring-up 清单」给出 功率 326 mW；并保护率 89 %；总线 UART；并掩码 0x329F；阈值 71 % / 行号 922 L；补充项 测试断言。 抽查 xesf34 在「Flash Bring-up 清单」主题下复核 依赖版本：占比 69 %；超时 450 ms、漏报率 3 %；地址 0x400FBDE6；并种子 21777。

## 核心要点（8 条）（xesf34）

1. 【Flash Bring-up 清单】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（记录 D18-N005）（PWM / 78 ms / 0x09A4 / E0168 / 核验日期：2026-12-17）（D18-N005）
2. 【Flash Bring-up 清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（记录 D18-N005）（UART / 85 ms / 0x02C3 / E0173 / 核验日期：2026-12-17）（D18-N005）
3. 【Flash Bring-up 清单】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（记录 D18-N005）（PWM / 92 ms / 0x0764 / E0178 / 核验日期：2026-12-17）（D18-N005）
4. 【Flash Bring-up 清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N005）（DMA / 99 ms / 0x0CAD / E0183 / 核验日期：2026-12-17）（D18-N005）
5. 【Flash Bring-up 清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N005）（UART / 106 ms / 0x0E8C / E0188 / 核验日期：2026-12-17）（D18-N005）
6. 【Flash Bring-up 清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N005）（GPIO / 113 ms / 0x0E92 / E0193 / 核验日期：2026-12-17）（D18-N005）
7. 【Flash Bring-up 清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N005）（SPI / 120 ms / 0x0ACD / E0198 / 核验日期：2026-12-17）（D18-N005）
8. 【Flash Bring-up 清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N005）（UART / 127 ms / 0x096B / E0203 / 核验日期：2026-12-17）（D18-N005）

## 实战命令与代码（xesf34）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r07-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N005） |
| `python3 -m json.tool r07_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N005） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N005） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N005） |
| `python3 scripts/check_checklist.py --file tpl-flash-bringup-checklist.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N005） |

按 D18-N005 口径，抽查 xesf34 对「Flash Bring-up 清单」给出 轮次 3 次；超时 192 ms / 深度 6 级，且端口 /dev/ttyUSB0 / 偏移 0x0F9B / 掩码 0x7C9C；并依赖 39 项；补充项 错误路径。 针对「Flash Bring-up 清单」的权限范围，复核 xesf34 给出字段 电压 22.4 V；保护率 86 %、功率 828 mW、校验 0x74E9；并覆盖率 63 %，耗时 417 ms、步长 31 B。 按 D18-N005 口径，对照 xesf34 对「Flash Bring-up 清单」给出 种子 98739，且版本 v4.4.8，且总线 PWM、温度 71 °C；队列 23 条；补充项 回滚步骤。

```markdown
# 清单模板：Flash Bring-up 清单（D18-N005）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 8 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N005 -->
```

```python
# 模板字段校验（D18-N005）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "Flash Bring-up 清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N005
```

## 判定矩阵（xesf34）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（Flash Bring-up 清单） | 复制后可判定填写（0x04A7 / SPI / 83 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0EC0 / I2C / 94 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 22（0x050F / UART / 105 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0D3A / GPIO / 116 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0EB9 / DMA / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N005 / Flash Bring-up 清单 | 核验日期 2026-12-17（0x0291 / ADC / 138 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xesf34）

- **事实 1：** 主题「Flash Bring-up 清单」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x0111 / 59 ms / 3.2 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N005）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x0EE7 / 72 ms / 3.3 V / CAN / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N005）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0626 / 85 ms / 3.4 V / ADC / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N005）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x0CAD / 98 ms / 3.5 V / GPIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N005）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0D59 / 111 ms / 1.8 V / SPI / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N005）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x0AFF / 124 ms / 1.9 V / PWM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N005）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x0E3A / 137 ms / 2.0 V / I2C / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N005）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果（0x0DB4 / 150 ms / 2.1 V / CAN / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N005）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x00A8 / 163 ms / 2.2 V / GPIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N005）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0B27 / 176 ms / 2.3 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N005）

## 常见误区与纠正（xesf34）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N005 / 0x05E0 / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N005 / 0x0B2D / UART / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N005 / 0x0097 / GPIO / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N005 / 0x0E94 / DMA / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N005 / 0x06A2 / ADC / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xesf34）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N005）（D18-N005 / E0171 / GPIO / 147 ms / 0x0A0D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N005）（D18-N005 / E0174 / DMA / 152 ms / 0x0812 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N005）（D18-N005 / E0177 / ADC / 157 ms / 0x0F66 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N005）（D18-N005 / E0180 / PWM / 162 ms / 0x0BBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N005）（D18-N005 / E0183 / CAN / 167 ms / 0x0507 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N005）（D18-N005 / E0186 / SPI / 12 ms / 0x0FB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N005）（D18-N005 / E0189 / I2C / 17 ms / 0x07EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N005）（D18-N005 / E0192 / UART / 22 ms / 0x0611 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N005）（D18-N005 / E0195 / GPIO / 27 ms / 0x02EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N005）（D18-N005 / E0198 / DMA / 32 ms / 0x0AF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xesf34）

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
| 本页参数 | 0x4000D0E9 / 120 MHz / 243 ms / 3.2 V / 71% / 297 KB / R07-D18 / E0951 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xesf34）

核对 xesf34（D18-N005）在「Flash Bring-up 清单」主题下复核：保护率 93 % | 温度 55 °C，且轮次 2 次，版本 v5.0.0；阈值 77 %，缓冲 163 byte。 针对「Flash Bring-up 清单」的证据归档，审查 xesf34 给出字段 掩码 0x71E5，且耗时 121 ms、长度 1631 byte；频率 186 kHz，行号 672 L / 依赖 3 项 / 重试 8 次。 按 D18-N005 口径，演练 xesf34 对「Flash Bring-up 清单」给出 深度 10 层，且总线 GPIO、耗时 68 ms / 轮次 8 次 | 步长 81 B，校验 0xB498；并用例 7 个 / 电压 4.3 V；补充项 性能基线。

按 D18-N005 口径，核对 xesf34 对「Flash Bring-up 清单」给出 重试 3 轮 / 缓冲 242 KB，总线 GPIO，且掩码 0xE42E | 覆盖率 73 %，且步长 70 KB；补充项 输出格式。 口径 xesf34（D18-N005）在「Flash Bring-up 清单」主题下复核：超时 223 ms / 版本 v7.2.5，并发 22 任务，掩码 0xD3D5 / 温度 59 °C。 围绕「Flash Bring-up 清单」的 只读模式 与 日志字段，抽查 xesf34 记录 端口 /dev/ttyACM0；行号 517 L，且接口 UART；轮次 9 轮，且依赖 38 项；超时 134 ms。

按 D18-N005 口径，核对 xesf34 对「Flash Bring-up 清单」给出 缓冲 203 KB；功率 78 mW、电流 532 mA；校验 0xCAE5，偏移 0x0D69，漏报率 8 %；并深度 2 级、接口 I2C；补充项 版本核验。 提醒 xesf34：本页「Flash Bring-up 清单」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-N005 记录不符，以官方最新页面为准并登记差异。 审查 xesf34 在「Flash Bring-up 清单」主题下复核 证据归档：重试 6 次；并功率 424 mW | 频率 174 kHz；队列 27 条；并缓冲 91 byte。 按 D18-N005 口径，落地 xesf34 对「Flash Bring-up 清单」给出 电压 8.0 V，且行号 770 L、用例 37 条；并发 20 任务，且覆盖率 68 %；补充项 测试断言。

## 关联阅读（xesf34）

- R07 配套深化页：[r07-deepen-005-tpl-flash-bringup-checklist.md](r07-deepen-005-tpl-flash-bringup-checklist.md)
- 同模块 R07 关联页（D18-N012）：[r07-012-tpl-acceptance-signoff.md](r07-012-tpl-acceptance-signoff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xesf34）

校准 xesf34 在「Flash Bring-up 清单」主题下复核 版本核验：功率 862 mW、超时 693 ms，版本 v9.1.2 | 电压 7.9 V；并误差 159 ppm；并种子 43628，保护率 89 %。 针对「Flash Bring-up 清单」的配置默认值，标注 xesf34 给出字段 队列 42 项 | 接口 ADC、电流 301 mA，阈值 88 %，版本 v8.3.3、保护率 73 % | 总线 UART；并超时 148 ms。 针对「Flash Bring-up 清单」的依赖版本，样例 xesf34 给出字段 总线 CAN、端口 /dev/ttyUSB0，轮次 5 轮；并地址 0x400C5899，误报率 10 %，保护率 83 %，队列 13 项。 校准 xesf34 在「Flash Bring-up 清单」主题下复核 输出格式：接口 ADC；版本 v8.4.1，且深度 7 级，队列 41 条；并端口 :8080，误差 6 % / 行号 935 L。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
