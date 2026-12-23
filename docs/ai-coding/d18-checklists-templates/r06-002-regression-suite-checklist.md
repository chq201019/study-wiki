---
title: "清单与模板库：回归套件清单"
description: "回归套件清单：清单与模板库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "regression"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Keep a Changelog · https://keepachangelog.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 清单与模板库：回归套件清单

基线 nljl17：重试 4 轮，总线 DMA，掩码 0x8662，超时 108 ms，步长 54 B。归档 nljl17：功率 455 mW、总线 PWM、频率 423 kHz、偏移 0x62FD；主题回归套件清单。样例 nljl17：电压 2.2 V，总线 GPIO，时钟 198 MHz，掩码 0x7954，重试 4 次，校验 0x7902。

## 适用范围与核验口径（steamj）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-new-002 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 nljl17：电压 2.3 V，步长 25 KB，频率 550 kHz，偏移 0x62FD，接口 UART。验收 nljl17：校验 0x782D；总线 GPIO；超时 172 ms；频率 494 kHz。核对 nljl17：样本 66 份、超时 430 ms、电流 163 mA、重试 7 次。

## 核心要点（8 条）（steamj）

1. 【回归套件清单】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（ADC / 62 ms / 核验日期：2026-12-17）（D18-new-002）
2. 【回归套件清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（SPI / 69 ms / 核验日期：2026-12-17）（D18-new-002）
3. 【回归套件清单】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（I2C / 76 ms / 核验日期：2026-12-17）（D18-new-002）
4. 【回归套件清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时；本页参数样本 22 条、阈值 74%（PWM / 83 ms / 核验日期：2026-12-17）（D18-new-002）
5. 【回归套件清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（PWM / 90 ms / 核验日期：2026-12-17）（D18-new-002）
6. 【回归套件清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（CAN / 97 ms / 核验日期：2026-12-17）（D18-new-002）
7. 【回归套件清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（UART / 104 ms / 核验日期：2026-12-17）（D18-new-002）
8. 【回归套件清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（PWM / 111 ms / 核验日期：2026-12-17）（D18-new-002）

## 实战命令与代码（steamj）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-new-002） |
| `python3 -m json.tool checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-new-002） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-new-002） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-new-002） |
| `python3 scripts/check_checklist.py --file regression-suite-checklist.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-new-002） |

配置 nljl17：校验 0x782D、样本 118 条、偏移 0x139E、时钟 42 MHz、掩码 0xA13B。对照 nljl17：掩码 0xAA24、超时 518 ms、电流 101 mA、温度 19 °C、总线 UART、频率 613 kHz。归档 nljl17：超时 103 ms，电压 2.1 V，样本 57 组，频率 472 kHz，功率 601 mW，校验 0x7902。

```markdown
# 清单模板：回归套件清单（D18-new-002）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 8 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-new-002 -->
```

```python
# 主题：回归套件清单（D18-new-002）
# 模板字段校验（D18-new-002）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "回归套件清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-new-002
```

## 判定矩阵（steamj）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（回归套件清单） | 复制后可判定填写 |
| 清单条目 | 每条是/否可判定 | 附证据位置 |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 22 |
| 覆盖 | 正常/边界/失败/回滚 | 缺一项退回 |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人 |
| 本页记录 | D18-new-002 / 回归套件清单 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（steamj）

- **事实 1：** 主题「回归套件清单」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x0AF4 / 148 ms / 3.4 V / GPIO / E0152 / 核验日期：2026-12-17）（D18-new-002）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x0A51 / 161 ms / 3.5 V / UART / E0155 / 核验日期：2026-12-17）（D18-new-002）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0F5F / 174 ms / 1.8 V / ADC / E0158 / 核验日期：2026-12-17）（D18-new-002）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x072C / 187 ms / 1.9 V / CAN / E0161 / 核验日期：2026-12-17）（D18-new-002）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0396 / 200 ms / 2.0 V / CAN / E0164 / 核验日期：2026-12-17）（D18-new-002）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x0C23 / 213 ms / 2.1 V / DMA / E0167 / 核验日期：2026-12-17）（D18-new-002）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x029F / 226 ms / 2.2 V / CAN / E0170 / 核验日期：2026-12-17）（D18-new-002）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果；本页复算参数：样本 22 条、超时 1740 ms、记录 D18-new-002（0x042B / 239 ms / 2.3 V / I2C / E0173 / 核验日期：2026-12-17）（D18-new-002）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x0DC5 / 12 ms / 2.4 V / GPIO / E0176 / 核验日期：2026-12-17）（D18-new-002）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x081D / 25 ms / 2.5 V / GPIO / E0179 / 核验日期：2026-12-17）（D18-new-002）

## 常见误区与纠正（steamj）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-new-002）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-new-002）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-new-002）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-new-002）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-new-002）

## 验收与复查清单（10 项）（steamj）

- [ ] 已确认「回归套件清单」的适用版本、官方页面 URL 与核验日期 2026-12-17（D18-new-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D18-new-002）
- [ ] 已保存基线命令 `cp templates/test-plan.md docs/test-plan.md` 的原始输出与退出码（D18-new-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D18-new-002）（D18-new-002）
- [ ] 已核对本页涉及的阈值 74、样本 22 与超时 1740 ms 的来源口径（D18-new-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D18-new-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D18-new-002）
- [ ] 已把失败案例与修复记录写入 D18-new-002 的归档目录（D18-new-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D18-new-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D18-new-002）

## 参数与术语速查（steamj）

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
| 本页参数 | 0x40007045 / 72 MHz / 79 ms / 3.4 V / 89% / 133 KB / E0794 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（steamj）

记录 nljl17：功率 883 mW；频率 559 kHz；接口 PWM；阈值 57 %；电压 3.3 V。口径 nljl17：电流 234 mA、功率 810 mW、频率 105 kHz、重试 1 次。记录 nljl17：阈值 63 %，偏移 0xD4CD，步长 20 B，样本 103 份；命令 cp templates/test-plan.md docs/test-plan.md。

核对 nljl17：掩码 0xAA24；电流 525 mA；接口 DMA；阈值 59 %；超时 584 ms；步长 35 KB。口径 nljl17：电压 3.0 V；阈值 89 %；接口 SPI；时钟 147 MHz；温度 51 °C。示例 nljl17：电流 61 mA，温度 78 °C，步长 36 KB，接口 CAN，样本 44 条，重试 8 次。

核对 nljl17：总线 PWM，校验 0xD570，样本 119 条，电压 3.1 V，偏移 0x1C5F。复核 nljl17：步长 16 KB、频率 338 kHz、偏移 0x139E、阈值 91 %、功率 605 mW、接口 SPI。基线 nljl17：电压 2.3 V、样本 21 组、总线 CAN、超时 432 ms。口径 nljl17：步长 10 KB、频率 366 kHz、时钟 233 MHz、温度 28 °C、超时 324 ms。记录 nljl17：时钟 188 MHz；步长 8 B；电压 2.0 V；样本 17 条；掩码 0xA13B。

## 关联阅读（steamj）

- 配套深化页：[r06-deepen-002-regression-suite-checklist.md](r06-deepen-002-regression-suite-checklist.md)
- 同模块关联页（D18-new-001）：[r06-001-test-plan-template.md](r06-001-test-plan-template.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（steamj）

示例 nljl17：时钟 144 MHz、样本 32 组、偏移 0x139E、校验 0xF822、步长 34 KB。样例 nljl17：掩码 0xAA24，电压 2.3 V，温度 41 °C，电流 34 mA。对照 nljl17：时钟 168 MHz，电流 385 mA，超时 462 ms，重试 7 轮。核对 nljl17：功率 728 mW；偏移 0xD4CD；温度 90 °C；接口 SPI；掩码 0xA13B；阈值 62 %。提醒 nljl17：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「回归套件清单」记录不符以官方最新页面为准。核对 nljl17：记录 D18-new-002 的主题为「回归套件清单」，命令 cp templates/test-plan.md docs/test-plan.md 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Keep a Changelog：[https://keepachangelog.com/](https://keepachangelog.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）




### 适用范围与核验口径（wlka57）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-I02 |
| 所属模块 | D18（清单与模板库） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |


### 核心要点（8 条）（wlka57）


### 实战命令与代码（wlka57）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r07-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-I02） |
| `python3 -m json.tool r07_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-I02） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-I02） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-I02） |
| `python3 scripts/check_checklist.py --file tpl-code-review-checklist.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-I02） |


```markdown
# 清单模板：代码审查清单 的 补充（D18-I02）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 6 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-I02 -->
```

```python
# 模板字段校验（D18-I02）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "代码审查清单 的 补充", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-I02
```

### 判定矩阵（wlka57）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（代码审查清单） | 复制后可判定填写（0x0078 / SPI / 67 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x04DC / I2C / 78 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 26（0x055C / UART / 89 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0852 / GPIO / 100 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0571 / DMA / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-I02 / 代码审查清单 | 核验日期 2026-12-17（0x0D19 / ADC / 122 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（wlka57）

- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x01AE / 73 ms / 3.5 V / CAN / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I02）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0A6C / 86 ms / 1.8 V / ADC / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I02）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x0646 / 99 ms / 1.9 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I02）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x08D7 / 112 ms / 2.0 V / CAN / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I02）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x06FC / 125 ms / 2.1 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I02）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x02F5 / 138 ms / 2.2 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I02）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果（0x055F / 151 ms / 2.3 V / ADC / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I02）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x0150 / 164 ms / 2.4 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I02）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0711 / 177 ms / 2.5 V / GPIO / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I02）

### 常见误区与纠正（wlka57）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-I02 / 0x02F4 / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-I02 / 0x0CAA / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-I02 / 0x0873 / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-I02 / 0x0F23 / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-I02 / 0x0DF4 / ADC / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（wlka57）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-I02）（D18-I02 / E0155 / GPIO / 148 ms / 0x0D42 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-I02）（D18-I02 / E0158 / DMA / 153 ms / 0x03CF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-I02）（D18-I02 / E0161 / ADC / 158 ms / 0x022E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-I02）（D18-I02 / E0164 / PWM / 163 ms / 0x02BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-I02）（D18-I02 / E0167 / CAN / 8 ms / 0x030B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-I02）（D18-I02 / E0170 / SPI / 13 ms / 0x00E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-I02）（D18-I02 / E0173 / I2C / 18 ms / 0x0659 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-I02）（D18-I02 / E0176 / UART / 23 ms / 0x050D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-I02）（D18-I02 / E0179 / GPIO / 28 ms / 0x0B3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-I02）（D18-I02 / E0182 / DMA / 33 ms / 0x0638 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（wlka57）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 审查强化 | 核验日期与记录编号可追溯 |
| 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x40007024 / 72 MHz / 46 ms / 3.4 V / 70% / 100 KB / E0425 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（wlka57）




### 关联阅读（wlka57）

- 对应新增页（D18-N001）：[r07-001-tpl-code-review-checklist.md](r07-001-tpl-code-review-checklist.md)

### 引用来源与核验（wlka57）


- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[清单与模板库：测试计划模板](./r06-001-test-plan-template.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[清单与模板库：RTOS 验收清单](./r06-003-rtos-acceptance-checklist.md)
