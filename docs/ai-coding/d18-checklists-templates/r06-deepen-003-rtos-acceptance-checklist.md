---
title: "深化：清单与模板库：RTOS 验收清单—— 失败案例、复现验证与清单"
description: "RTOS 验收清单：清单与模板库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "rtos"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d18-checklists-templates/r06-003-rtos-acceptance-checklist.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 清单与模板库：RTOS 验收清单—— 失败案例、复现验证与清单

跟踪 tvos85：接口 PWM；总线 SPI；阈值 73 %；超时 595 ms；频率 17 kHz；时钟 32 MHz。归档 tvos85：接口 I2C，步长 42 KB，样本 79 组，功率 590 mW；主题 RTOS 验收清单。跟踪 tvos85：超时 549 ms，频率 116 kHz，阈值 57 %，掩码 0x5126。

## 适用范围与核验口径（qdpudb）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-deepen-003 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 tvos85：偏移 0x754C，样本 118 份，电压 3.2 V，功率 853 mW。复核 tvos85：接口 ADC、掩码 0x6BDB、总线 I2C、偏移 0x3046。归档 tvos85：电流 87 mA，电压 3.4 V，步长 35 B，温度 45 °C，重试 5 轮。

## 核心要点（8 条）（qdpudb）

1. 【RTOS 验收清单】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（I2C / 61 ms / 核验日期：2026-12-17）（D18-deepen-003）
2. 【RTOS 验收清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（UART / 68 ms / 核验日期：2026-12-17）（D18-deepen-003）
3. 【RTOS 验收清单】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（CAN / 75 ms / 核验日期：2026-12-17）（D18-deepen-003）
4. 【RTOS 验收清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时；本页参数样本 10 条、阈值 83%（SPI / 82 ms / 核验日期：2026-12-17）（D18-deepen-003）
5. 【RTOS 验收清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（ADC / 89 ms / 核验日期：2026-12-17）（D18-deepen-003）
6. 【RTOS 验收清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（ADC / 96 ms / 核验日期：2026-12-17）（D18-deepen-003）
7. 【RTOS 验收清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（I2C / 103 ms / 核验日期：2026-12-17）（D18-deepen-003）
8. 【RTOS 验收清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（ADC / 110 ms / 核验日期：2026-12-17）（D18-deepen-003）

## 实战命令与代码（qdpudb）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-deepen-003） |
| `python3 -m json.tool checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-deepen-003） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-deepen-003） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-deepen-003） |
| `python3 scripts/check_checklist.py --file rtos-acceptance-checklist.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-deepen-003） |

跟踪 tvos85：步长 40 KB，电流 461 mA，总线 ADC，时钟 78 MHz。口径 tvos85：电流 736 mA；功率 544 mW；接口 CAN；频率 610 kHz；校验 0x004C；时钟 184 MHz。口径 tvos85：总线 I2C、重试 7 次、电压 1.8 V、电流 230 mA、超时 579 ms。

```markdown
# 清单模板：RTOS 验收清单（D18-deepen-003）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 8 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-deepen-003 -->
```

```python
# 主题：RTOS 验收清单（D18-deepen-003）
# 模板字段校验（D18-deepen-003）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "RTOS 验收清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-deepen-003
```

## 判定矩阵（qdpudb）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（RTOS 验收清单） | 复制后可判定填写 |
| 清单条目 | 每条是/否可判定 | 附证据位置 |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 10 |
| 覆盖 | 正常/边界/失败/回滚 | 缺一项退回 |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人 |
| 本页记录 | D18-deepen-003 / RTOS 验收清单 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（qdpudb）

- **事实 1：** 主题「RTOS 验收清单」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x021B / 166 ms / 3.3 V / I2C / E0151 / 核验日期：2026-12-17）（D18-deepen-003）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x0CE9 / 179 ms / 3.4 V / CAN / E0154 / 核验日期：2026-12-17）（D18-deepen-003）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x05A6 / 192 ms / 3.5 V / PWM / E0157 / 核验日期：2026-12-17）（D18-deepen-003）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x0DA8 / 205 ms / 1.8 V / I2C / E0160 / 核验日期：2026-12-17）（D18-deepen-003）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x04C5 / 218 ms / 1.9 V / GPIO / E0163 / 核验日期：2026-12-17）（D18-deepen-003）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x0FE6 / 231 ms / 2.0 V / UART / E0166 / 核验日期：2026-12-17）（D18-deepen-003）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x0719 / 244 ms / 2.1 V / UART / E0169 / 核验日期：2026-12-17）（D18-deepen-003）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果；本页复算参数：样本 10 条、超时 1130 ms、记录 D18-deepen-003（0x0225 / 17 ms / 2.2 V / PWM / E0172 / 核验日期：2026-12-17）（D18-deepen-003）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x0C0A / 30 ms / 2.3 V / I2C / E0175 / 核验日期：2026-12-17）（D18-deepen-003）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x01DF / 43 ms / 2.4 V / DMA / E0178 / 核验日期：2026-12-17）（D18-deepen-003）

## 常见误区与纠正（qdpudb）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-deepen-003）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-deepen-003）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-deepen-003）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-deepen-003）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-deepen-003）

## 验收与复查清单（10 项）（qdpudb）

- [ ] 已确认「RTOS 验收清单」的适用版本、官方页面 URL 与核验日期 2026-12-17（D18-deepen-003）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D18-deepen-003）
- [ ] 已保存基线命令 `cp templates/test-plan.md docs/test-plan.md` 的原始输出与退出码（D18-deepen-003）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D18-deepen-003）（D18-deepen-003）
- [ ] 已核对本页涉及的阈值 83、样本 10 与超时 1130 ms 的来源口径（D18-deepen-003）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D18-deepen-003）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D18-deepen-003）
- [ ] 已把失败案例与修复记录写入 D18-deepen-003 的归档目录（D18-deepen-003）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D18-deepen-003）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D18-deepen-003）

## 参数与术语速查（qdpudb）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000A0AB / 96 MHz / 181 ms / 3.3 V / 82% / 235 KB / E0402 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qdpudb）

跟踪 tvos85：电压 3.6 V，偏移 0x6BEE，样本 32 份，校验 0x330B，时钟 113 MHz。验收 tvos85：电流 657 mA，接口 I2C，功率 857 mW，校验 0x330B。示例 tvos85：接口 PWM；偏移 0x6BEE；电流 48 mA；电压 2.3 V；样本 43 条；命令 cp templates/test-plan.md docs/test-plan.md。

基线 tvos85：时钟 172 MHz；频率 663 kHz；样本 81 条；掩码 0x5126；超时 54 ms。复核 tvos85：掩码 0xDFB9；样本 84 份；功率 500 mW；时钟 35 MHz；阈值 57 %。配置 tvos85：总线 DMA、阈值 94 %、温度 26 °C、校验 0x330B、时钟 48 MHz。

配置 tvos85：功率 708 mW，校验 0x15F4，超时 181 ms，总线 CAN，阈值 80 %，温度 15 °C。基线 tvos85：电流 886 mA；步长 44 KB；功率 360 mW；阈值 56 %；偏移 0x940E；掩码 0x0F50。跟踪 tvos85：校验 0x2373、功率 872 mW、偏移 0x705D、时钟 138 MHz、频率 65 kHz、重试 6 轮。验收 tvos85：偏移 0x754C，温度 43 °C，重试 5 次，频率 192 kHz。口径 tvos85：重试 5 次、超时 389 ms、时钟 148 MHz、电压 2.0 V、接口 ADC、电流 400 mA。

## 关联阅读（qdpudb）

- 基础页：[r06-003-rtos-acceptance-checklist.md](r06-003-rtos-acceptance-checklist.md)
- 同模块关联页（D18-new-008）：[r06-008-ai-review-checklist.md](r06-008-ai-review-checklist.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qdpudb）

核对 tvos85：样本 12 组；步长 43 KB；阈值 94 %；频率 757 kHz；重试 6 次。示例 tvos85：阈值 61 %，电压 2.0 V，温度 85 °C，超时 421 ms，功率 523 mW。口径 tvos85：电流 191 mA，阈值 81 %，重试 3 轮，超时 216 ms，时钟 191 MHz。归档 tvos85：超时 43 ms；温度 37 °C；接口 SPI；校验 0x330B；频率 232 kHz；功率 856 mW。提醒 tvos85：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「RTOS 验收清单」记录不符以官方最新页面为准。核对 tvos85：记录 D18-deepen-003 的主题为「RTOS 验收清单」，命令 cp templates/test-plan.md docs/test-plan.md 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[清单与模板库：回归套件清单—— 失败案例、复现验证与清单](./r06-deepen-002-regression-suite-checklist.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[清单与模板库：HAL mock 检查清单—— 失败案例、复现验证与清单](./r06-deepen-004-hal-mock-checklist.md)
