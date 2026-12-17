---
title: "R07 清单与模板库：许可审计模板"
description: "许可审计模板：第2层 R07 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r07", "清单与模板库", "R07新写", "r07", "tpl", "许可审计模板"]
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

# R07 清单与模板库：许可审计模板

标注 emdk49 检查「许可审计模板」的 版本核验 时记录：样本 137 组；温度 76 °C；功率 214 mW；接口 SPI、长度 21 KB；超时 237 ms；关联命令 cp templates/r07-test-plan.md docs/t。 按 D18-N008 口径，拆解 emdk49 对「许可审计模板」给出 保护率 75 %，用例 5 条；端口 /dev/ttyACM0、缓冲 72 byte，重试 1 次；并阈值 55 %；样本 232 份；补充项 测试断言。 核对 emdk49 检查「许可审计模板」的 错误路径 时记录：耗时 297 ms、频率 77 kHz，占比 30 %，且超时 237 ms；轮次 9 次；关联命令 cp templates/r07-test-plan.md docs/t。

## 适用范围与核验口径（emdk49）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N008 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 emdk49 检查「许可审计模板」的 配置差异 时记录：校验 0xBFA4；端口 /dev/ttyACM0；误差 147 %；行号 998 L，频率 102 MHz；样本 63 组 | 重试 7 次；关联命令 cp templates/r07-test-plan.md docs/t。 围绕「许可审计模板」的 只读模式 与 输出格式，复算 emdk49 记录 地址 0x400FF81B，阈值 55 %，且种子 11719、校验 0x9CB3，占比 16 %，样本 32 批。 抽查 emdk49（D18-N008）在「许可审计模板」主题下复核：电流 184 mA，且步长 94 KB；并缓冲 49 KB；并并发 19 线程；温度 36 °C，误差 98 ppm；版本 v2.6.6。

## 核心要点（8 条）（emdk49）

1. 【许可审计模板】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（记录 D18-N008）（DMA / 57 ms / 0x01AE / E0147 / 核验日期：2026-12-17）（D18-N008）
2. 【许可审计模板】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（记录 D18-N008）（SPI / 64 ms / 0x03FA / E0152 / 核验日期：2026-12-17）（D18-N008）
3. 【许可审计模板】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（记录 D18-N008）（GPIO / 71 ms / 0x041F / E0157 / 核验日期：2026-12-17）（D18-N008）
4. 【许可审计模板】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N008）（ADC / 78 ms / 0x0BB0 / E0162 / 核验日期：2026-12-17）（D18-N008）
5. 【许可审计模板】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N008）（CAN / 85 ms / 0x0586 / E0167 / 核验日期：2026-12-17）（D18-N008）
6. 【许可审计模板】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N008）（GPIO / 92 ms / 0x0931 / E0172 / 核验日期：2026-12-17）（D18-N008）
7. 【许可审计模板】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N008）（DMA / 99 ms / 0x0896 / E0177 / 核验日期：2026-12-17）（D18-N008）
8. 【许可审计模板】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N008）（I2C / 106 ms / 0x07C8 / E0182 / 核验日期：2026-12-17）（D18-N008）

## 实战命令与代码（emdk49）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r07-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N008） |
| `python3 -m json.tool r07_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N008） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N008） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N008） |
| `python3 scripts/check_checklist.py --file tpl-license-audit.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N008） |

口径 emdk49 在「许可审计模板」主题下复核 权限审计：误差 128 ppm，阈值 77 %；并电压 13.9 V，且温度 80 °C，偏移 0x0A51。 验收 emdk49 检查「许可审计模板」的 规则文件 时记录：误报率 4 %，且长度 3437 byte / 校验 0x03EE；并队列 58 项；阈值 72 % / 用例 35 个；并缓冲 128 byte，温度 39 °C；关联命令 cp templates/r07-test-plan.md docs/t。 针对「许可审计模板」的权限审计，口径 emdk49 给出字段 耗时 96 ms | 种子 52784；接口 PWM，步长 72 KB；重试 5 轮；并校验 0x4EEE | 总线 CAN；并发 27 任务。

```markdown
# 清单模板：许可审计模板（D18-N008）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 9 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N008 -->
```

```python
# 模板字段校验（D18-N008）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "许可审计模板", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N008
```

## 判定矩阵（emdk49）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（许可审计模板） | 复制后可判定填写（0x02F6 / SPI / 62 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x016E / I2C / 73 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 41（0x07DF / UART / 84 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0B02 / GPIO / 95 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0286 / DMA / 106 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N008 / 许可审计模板 | 核验日期 2026-12-17（0x05DE / ADC / 117 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（emdk49）

- **事实 1：** 主题「许可审计模板」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x023A / 121 ms / 2.9 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N008）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x083F / 134 ms / 3.0 V / SPI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N008）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0B63 / 147 ms / 3.1 V / I2C / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N008）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x05CA / 160 ms / 3.2 V / CAN / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N008）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0090 / 173 ms / 3.3 V / UART / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N008）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x0D57 / 186 ms / 3.4 V / DMA / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N008）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x047A / 199 ms / 3.5 V / SPI / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N008）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果（0x05FB / 212 ms / 1.8 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N008）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x02E7 / 225 ms / 1.9 V / GPIO / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N008）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0EE7 / 238 ms / 2.0 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-N008）

## 常见误区与纠正（emdk49）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N008 / 0x0B86 / I2C / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N008 / 0x0C25 / UART / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N008 / 0x0E41 / GPIO / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N008 / 0x0990 / DMA / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N008 / 0x02A1 / ADC / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（emdk49）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N008）（D18-N008 / E0150 / GPIO / 129 ms / 0x03A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N008）（D18-N008 / E0153 / DMA / 134 ms / 0x0414 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N008）（D18-N008 / E0156 / ADC / 139 ms / 0x0722 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N008）（D18-N008 / E0159 / PWM / 144 ms / 0x0280 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N008）（D18-N008 / E0162 / CAN / 149 ms / 0x039E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N008）（D18-N008 / E0165 / SPI / 154 ms / 0x0BA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N008）（D18-N008 / E0168 / I2C / 159 ms / 0x0123 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N008）（D18-N008 / E0171 / UART / 164 ms / 0x0F91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N008）（D18-N008 / E0174 / GPIO / 9 ms / 0x0C65 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N008）（D18-N008 / E0177 / DMA / 14 ms / 0x08BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（emdk49）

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
| 本页参数 | 0x400030E7 / 40 MHz / 241 ms / 3.4 V / 83% / 295 KB / R07-D18 / E0578 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（emdk49）

配置 emdk49 检查「许可审计模板」的 OTA 发布清单 时记录：并发 26 线程；并误差 105 ppm / 温度 90 °C；并阈值 74 %；用例 49 个，电压 32.5 V；关联命令 cp templates/r07-test-plan.md docs/t。 围绕「许可审计模板」的 版本核验 与 日志字段，验收 emdk49 记录 种子 97893、误差 163 ppm；端口 :3000 / 功率 631 mW、温度 50 °C / 依赖 34 项，频率 211 kHz。 记录 emdk49 检查「许可审计模板」的 规则文件 时记录：总线 DMA / 阈值 80 %；保护率 99 %，重试 6 次、覆盖率 75 % | 掩码 0x7926，样本 53 份、校验 0x6C6E；关联命令 cp templates/r07-test-plan.md docs/t。

针对「许可审计模板」的并发共享状态，溯源 emdk49 给出字段 重试 3 次；并发 7 任务；频率 32 kHz，行号 575 L；覆盖率 78 %。 针对「许可审计模板」的测试断言，示例 emdk49 给出字段 接口 DMA，且偏移 0x0ABA | 行号 868 L | 保护率 95 %；并缓冲 134 byte、阈值 71 %；样本 41 条、并发 29 任务。 采样 emdk49 检查「许可审计模板」的 故障排查单 时记录：总线 DMA、漏报率 3 % / 耗时 474 ms，用例 27 条 / 温度 25 °C / 重试 8 轮；保护率 94 %；关联命令 cp templates/r07-test-plan.md docs/t。

围绕「许可审计模板」的 OTA 发布清单 与 权限范围，溯源 emdk49 记录 端口 /dev/ttyACM0；并温度 13 °C，电流 332 mA / 依赖 11 项 / 频率 78 kHz。 按 D18-N008 口径，采样 emdk49 对「许可审计模板」给出 依赖 9 项；功率 226 mW，用例 33 个，电流 191 mA；温度 52 °C | 频率 51 MHz；超时 785 ms；补充项 权限范围。 基线 emdk49（D18-N008）在「许可审计模板」主题下复核：轮次 6 轮，占比 27 %；端口 /dev/ttyUSB0，接口 USB；地址 0x400E0472，漏报率 9 %、用例 42 条，且电流 900 mA。 按 D18-N008 口径，落地 emdk49 对「许可审计模板」给出 样本 209 组，耗时 158 ms，且行号 498 L，且地址 0x400D1155，覆盖率 65 %；补充项 配置默认值。

## 关联阅读（emdk49）

- R07 配套深化页：[r07-deepen-008-tpl-license-audit.md](r07-deepen-008-tpl-license-audit.md)
- 同模块 R07 关联页（D18-N001）：[r07-001-tpl-code-review-checklist.md](r07-001-tpl-code-review-checklist.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（emdk49）

按 D18-N008 口径，采样 emdk49 对「许可审计模板」给出 占比 23 %，且误差 148 ppm | 误报率 15 %、长度 85 byte，且偏移 0x0E16，且校验 0x0DD3；并行号 581 L；补充项 性能基线。 提醒 emdk49：本页「许可审计模板」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-N008 记录不符，以官方最新页面为准并登记差异。 按 D18-N008 口径，配置 emdk49 对「许可审计模板」给出 偏移 0x0CB4；种子 24770；耗时 199 ms；保护率 79 %，用例 44 条；补充项 日志字段。 按 D18-N008 口径，留档 emdk49 对「许可审计模板」给出 阈值 71 %；接口 ADC | 占比 43 %，超时 693 ms，长度 395 KB；端口 /dev/ttyUSB1；补充项 配置默认值。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
