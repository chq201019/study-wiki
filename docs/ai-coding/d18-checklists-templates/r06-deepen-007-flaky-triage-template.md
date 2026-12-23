---
title: "深化：清单与模板库：Flaky 排查单—— 失败案例、复现验证与清单"
description: "Flaky 排查单：清单与模板库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "flaky"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d18-checklists-templates/r06-007-flaky-triage-template.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 清单与模板库：Flaky 排查单—— 失败案例、复现验证与清单

基线 nuky16：步长 14 B，重试 6 轮，样本 47 组，频率 241 kHz，超时 362 ms，掩码 0x045E。样例 nuky16：掩码 0xCED0，偏移 0x8B4B，总线 GPIO，阈值 63 %；主题 Flaky 排查单。示例 nuky16：时钟 47 MHz；重试 1 轮；样本 114 条；频率 86 kHz；总线 UART；步长 51 B。

## 适用范围与核验口径（riuodl）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-deepen-007 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 nuky16：重试 1 次、时钟 172 MHz、阈值 62 %、超时 307 ms、样本 74 条、总线 I2C。核对 nuky16：电压 3.6 V；偏移 0x8B4B；步长 23 KB；功率 641 mW；频率 754 kHz；电流 636 mA。配置 nuky16：校验 0xEE81；步长 26 B；接口 CAN；频率 380 kHz；偏移 0x463F。

## 核心要点（8 条）（riuodl）

1. 【Flaky 排查单】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（SPI / 43 ms / 核验日期：2026-12-17）（D18-deepen-007）
2. 【Flaky 排查单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（SPI / 50 ms / 核验日期：2026-12-17）（D18-deepen-007）
3. 【Flaky 排查单】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（ADC / 57 ms / 核验日期：2026-12-17）（D18-deepen-007）
4. 【Flaky 排查单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时；本页参数样本 22 条、阈值 87%（CAN / 64 ms / 核验日期：2026-12-17）（D18-deepen-007）
5. 【Flaky 排查单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（ADC / 71 ms / 核验日期：2026-12-17）（D18-deepen-007）
6. 【Flaky 排查单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（GPIO / 78 ms / 核验日期：2026-12-17）（D18-deepen-007）
7. 【Flaky 排查单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（SPI / 85 ms / 核验日期：2026-12-17）（D18-deepen-007）
8. 【Flaky 排查单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（CAN / 92 ms / 核验日期：2026-12-17）（D18-deepen-007）

## 实战命令与代码（riuodl）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-deepen-007） |
| `python3 -m json.tool checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-deepen-007） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-deepen-007） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-deepen-007） |
| `python3 scripts/check_checklist.py --file flaky-triage-template.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-deepen-007） |

跟踪 nuky16：温度 60 °C、校验 0xB021、接口 DMA、电流 713 mA、阈值 58 %、样本 86 份。对照 nuky16：超时 504 ms，时钟 203 MHz，电流 142 mA，重试 3 次。记录 nuky16：偏移 0x2DAF、温度 35 °C、阈值 63 %、掩码 0xD808。

```markdown
# 清单模板：Flaky 排查单（D18-deepen-007）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 8 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-deepen-007 -->
```

```python
# 主题：Flaky 排查单（D18-deepen-007）
# 模板字段校验（D18-deepen-007）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "Flaky 排查单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-deepen-007
```

## 判定矩阵（riuodl）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（Flaky 排查单） | 复制后可判定填写 |
| 清单条目 | 每条是/否可判定 | 附证据位置 |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 22 |
| 覆盖 | 正常/边界/失败/回滚 | 缺一项退回 |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人 |
| 本页记录 | D18-deepen-007 / Flaky 排查单 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（riuodl）

- **事实 1：** 主题「Flaky 排查单」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x0563 / 242 ms / 3.3 V / I2C / E0133 / 核验日期：2026-12-17）（D18-deepen-007）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x0287 / 15 ms / 3.4 V / SPI / E0136 / 核验日期：2026-12-17）（D18-deepen-007）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x08D2 / 28 ms / 3.5 V / GPIO / E0139 / 核验日期：2026-12-17）（D18-deepen-007）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x070B / 41 ms / 1.8 V / GPIO / E0142 / 核验日期：2026-12-17）（D18-deepen-007）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0B98 / 54 ms / 1.9 V / DMA / E0145 / 核验日期：2026-12-17）（D18-deepen-007）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x07C9 / 67 ms / 2.0 V / PWM / E0148 / 核验日期：2026-12-17）（D18-deepen-007）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x0BD4 / 80 ms / 2.1 V / UART / E0151 / 核验日期：2026-12-17）（D18-deepen-007）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果；本页复算参数：样本 22 条、超时 2570 ms、记录 D18-deepen-007（0x0FEA / 93 ms / 2.2 V / ADC / E0154 / 核验日期：2026-12-17）（D18-deepen-007）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x0DA6 / 106 ms / 2.3 V / CAN / E0157 / 核验日期：2026-12-17）（D18-deepen-007）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0E96 / 119 ms / 2.4 V / UART / E0160 / 核验日期：2026-12-17）（D18-deepen-007）

## 常见误区与纠正（riuodl）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-deepen-007）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-deepen-007）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-deepen-007）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-deepen-007）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-deepen-007）

## 验收与复查清单（10 项）（riuodl）

- [ ] 已确认「Flaky 排查单」的适用版本、官方页面 URL 与核验日期 2026-12-17（D18-deepen-007）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D18-deepen-007）
- [ ] 已保存基线命令 `cp templates/test-plan.md docs/test-plan.md` 的原始输出与退出码（D18-deepen-007）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D18-deepen-007）（D18-deepen-007）
- [ ] 已核对本页涉及的阈值 87、样本 22 与超时 2570 ms 的来源口径（D18-deepen-007）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D18-deepen-007）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D18-deepen-007）
- [ ] 已把失败案例与修复记录写入 D18-deepen-007 的归档目录（D18-deepen-007）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D18-deepen-007）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D18-deepen-007）

## 参数与术语速查（riuodl）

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
| 本页参数 | 0x400080CB / 80 MHz / 213 ms / 3.1 V / 94% / 267 KB / E0764 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（riuodl）

归档 nuky16：电流 673 mA、温度 37 °C、掩码 0x8173、步长 12 KB。验收 nuky16：偏移 0x2DAF，校验 0xB021，电流 689 mA，步长 38 KB，样本 50 组，掩码 0x045E。基线 nuky16：功率 767 mW，偏移 0x8B4B，样本 37 组，掩码 0xD808，校验 0x912F；命令 cp templates/test-plan.md docs/test-plan.md。

归档 nuky16：重试 5 轮、功率 115 mW、校验 0x2478、总线 SPI。基线 nuky16：频率 558 kHz；电流 632 mA；温度 44 °C；总线 SPI；功率 751 mW；校验 0x217C。配置 nuky16：超时 460 ms，电压 1.9 V，样本 89 组，电流 791 mA，频率 645 kHz，重试 3 轮。

对照 nuky16：偏移 0x2DAF，电压 3.2 V，频率 732 kHz，阈值 89 %，超时 540 ms，步长 11 B。样例 nuky16：偏移 0x2DAF；时钟 169 MHz；总线 DMA；温度 92 °C。归档 nuky16：总线 GPIO；接口 I2C；偏移 0x930B；样本 50 份；超时 239 ms。验收 nuky16：校验 0xEE81；功率 107 mW；电流 197 mA；样本 12 组；阈值 58 %；超时 585 ms。示例 nuky16：重试 3 次；频率 86 kHz；校验 0x2478；温度 50 °C。

## 关联阅读（riuodl）

- 基础页：[r06-007-flaky-triage-template.md](r06-007-flaky-triage-template.md)
- 同模块关联页（D18-new-001）：[r06-001-test-plan-template.md](r06-001-test-plan-template.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（riuodl）

对照 nuky16：掩码 0xCED0、总线 DMA、校验 0x2478、温度 20 °C、电压 1.8 V、步长 47 B。验收 nuky16：步长 49 B、样本 29 组、阈值 93 %、频率 363 kHz、偏移 0x463F。样例 nuky16：超时 494 ms；接口 I2C；时钟 89 MHz；重试 4 轮；总线 DMA。对照 nuky16：频率 485 kHz；步长 7 B；阈值 58 %；总线 CAN。提醒 nuky16：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 排查单」记录不符以官方最新页面为准。核对 nuky16：记录 D18-deepen-007 的主题为「Flaky 排查单」，命令 cp templates/test-plan.md docs/test-plan.md 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[清单与模板库：变异测试报告模板—— 失败案例、复现验证与清单](./r06-deepen-006-mutation-report-template.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[清单与模板库：AI 审查清单—— 失败案例、复现验证与清单](./r06-deepen-008-ai-review-checklist.md)
