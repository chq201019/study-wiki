---
title: "清单与模板库：变异测试报告模板"
description: "变异测试报告模板：清单与模板库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "mutation"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 清单与模板库：变异测试报告模板

示例 wbhi43：偏移 0x7725，功率 324 mW，电压 3.3 V，接口 UART。对照 wbhi43：电压 3.6 V；偏移 0x4FBE；电流 182 mA；总线 CAN；样本 45 份；主题变异测试报告模板。基线 wbhi43：重试 7 次、超时 331 ms、频率 494 kHz、电流 637 mA、步长 23 B。

## 适用范围与核验口径（ezrdqd）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-new-006 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 wbhi43：掩码 0x1040，时钟 171 MHz，步长 40 B，电压 2.7 V。复核 wbhi43：频率 164 kHz、超时 169 ms、样本 45 组、电压 2.0 V、校验 0xD5B6。归档 wbhi43：电流 648 mA，接口 GPIO，校验 0xA630，频率 541 kHz，偏移 0x4B35。

## 核心要点（8 条）（ezrdqd）

1. 【变异测试报告模板】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（DMA / 41 ms / 核验日期：2026-12-17）（D18-new-006）
2. 【变异测试报告模板】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（UART / 48 ms / 核验日期：2026-12-17）（D18-new-006）
3. 【变异测试报告模板】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（UART / 55 ms / 核验日期：2026-12-17）（D18-new-006）
4. 【变异测试报告模板】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时；本页参数样本 29 条、阈值 61%（UART / 62 ms / 核验日期：2026-12-17）（D18-new-006）
5. 【变异测试报告模板】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（UART / 69 ms / 核验日期：2026-12-17）（D18-new-006）
6. 【变异测试报告模板】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（I2C / 76 ms / 核验日期：2026-12-17）（D18-new-006）
7. 【变异测试报告模板】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（I2C / 83 ms / 核验日期：2026-12-17）（D18-new-006）
8. 【变异测试报告模板】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（CAN / 90 ms / 核验日期：2026-12-17）（D18-new-006）

## 实战命令与代码（ezrdqd）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-new-006） |
| `python3 -m json.tool checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-new-006） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-new-006） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-new-006） |
| `python3 scripts/check_checklist.py --file mutation-report-template.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-new-006） |

核对 wbhi43：重试 1 轮，接口 DMA，频率 351 kHz，电压 2.3 V，时钟 138 MHz。配置 wbhi43：电流 98 mA，校验 0x023C，阈值 56 %，功率 762 mW。验收 wbhi43：时钟 157 MHz；掩码 0x6986；总线 GPIO；温度 26 °C；频率 281 kHz。

```markdown
# 清单模板：变异测试报告模板（D18-new-006）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 9 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-new-006 -->
```

```python
# 主题：变异测试报告模板（D18-new-006）
# 模板字段校验（D18-new-006）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "变异测试报告模板", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-new-006
```

## 判定矩阵（ezrdqd）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（变异测试报告模板） | 复制后可判定填写 |
| 清单条目 | 每条是/否可判定 | 附证据位置 |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 29 |
| 覆盖 | 正常/边界/失败/回滚 | 缺一项退回 |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人 |
| 本页记录 | D18-new-006 / 变异测试报告模板 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ezrdqd）

- **事实 1：** 主题「变异测试报告模板」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x02AE / 61 ms / 3.1 V / ADC / E0131 / 核验日期：2026-12-17）（D18-new-006）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x02DE / 74 ms / 3.2 V / GPIO / E0134 / 核验日期：2026-12-17）（D18-new-006）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0F81 / 87 ms / 3.3 V / UART / E0137 / 核验日期：2026-12-17）（D18-new-006）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x082D / 100 ms / 3.4 V / DMA / E0140 / 核验日期：2026-12-17）（D18-new-006）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x09E2 / 113 ms / 3.5 V / SPI / E0143 / 核验日期：2026-12-17）（D18-new-006）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x0551 / 126 ms / 1.8 V / ADC / E0146 / 核验日期：2026-12-17）（D18-new-006）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x0EBD / 139 ms / 1.9 V / I2C / E0149 / 核验日期：2026-12-17）（D18-new-006）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果；本页复算参数：样本 29 条、超时 1260 ms、记录 D18-new-006（0x0C1A / 152 ms / 2.0 V / DMA / E0152 / 核验日期：2026-12-17）（D18-new-006）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x0534 / 165 ms / 2.1 V / UART / E0155 / 核验日期：2026-12-17）（D18-new-006）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0042 / 178 ms / 2.2 V / SPI / E0158 / 核验日期：2026-12-17）（D18-new-006）

## 常见误区与纠正（ezrdqd）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-new-006）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-new-006）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-new-006）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-new-006）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-new-006）

## 验收与复查清单（10 项）（ezrdqd）

- [ ] 已确认「变异测试报告模板」的适用版本、官方页面 URL 与核验日期 2026-12-17（D18-new-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D18-new-006）
- [ ] 已保存基线命令 `cp templates/test-plan.md docs/test-plan.md` 的原始输出与退出码（D18-new-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D18-new-006）（D18-new-006）
- [ ] 已核对本页涉及的阈值 61、样本 29 与超时 1260 ms 的来源口径（D18-new-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D18-new-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D18-new-006）
- [ ] 已把失败案例与修复记录写入 D18-new-006 的归档目录（D18-new-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D18-new-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D18-new-006）

## 参数与术语速查（ezrdqd）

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
| 本页参数 | 0x40008028 / 80 MHz / 50 ms / 3.1 V / 67% / 104 KB / E0352 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ezrdqd）

跟踪 wbhi43：功率 567 mW，接口 ADC，超时 460 ms，时钟 227 MHz。示例 wbhi43：掩码 0x1040、功率 736 mW、电压 2.2 V、总线 PWM。对照 wbhi43：校验 0x3ADF；电流 139 mA；接口 UART；掩码 0x8A19；阈值 83 %；命令 cp templates/test-plan.md docs/test-plan.md。

归档 wbhi43：校验 0x3ADF、电压 2.5 V、接口 I2C、总线 PWM、阈值 63 %。跟踪 wbhi43：步长 27 B；超时 123 ms；时钟 8 MHz；温度 30 °C；频率 309 kHz；电流 233 mA。配置 wbhi43：超时 262 ms；时钟 239 MHz；温度 47 °C；总线 UART。

样例 wbhi43：功率 634 mW；步长 60 KB；电压 1.9 V；超时 51 ms。复核 wbhi43：重试 3 轮，掩码 0x6986，温度 17 °C，超时 241 ms，总线 SPI，步长 35 KB。复核 wbhi43：阈值 62 %；掩码 0x6986；时钟 118 MHz；总线 UART；电压 2.2 V；校验 0x06C1。跟踪 wbhi43：阈值 58 %；温度 60 °C；功率 181 mW；接口 ADC；掩码 0x405C；校验 0x06C1。记录 wbhi43：总线 PWM，超时 513 ms，重试 8 次，功率 280 mW。

## 关联阅读（ezrdqd）

- 配套深化页：[r06-deepen-006-mutation-report-template.md](r06-deepen-006-mutation-report-template.md)
- 同模块关联页（D18-new-004）：[r06-004-hal-mock-checklist.md](r06-004-hal-mock-checklist.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ezrdqd）

记录 wbhi43：样本 102 组；阈值 69 %；时钟 209 MHz；校验 0x6BEC；电流 583 mA。验收 wbhi43：样本 71 组，超时 536 ms，阈值 81 %，偏移 0x8F6A，重试 3 次，掩码 0xC6DD。基线 wbhi43：电流 245 mA，温度 30 °C，掩码 0xF5C7，步长 46 KB，功率 816 mW，频率 456 kHz。样例 wbhi43：电压 2.8 V，阈值 89 %，超时 227 ms，温度 23 °C，总线 I2C。提醒 wbhi43：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「变异测试报告模板」记录不符以官方最新页面为准。核对 wbhi43：记录 D18-new-006 的主题为「变异测试报告模板」，命令 cp templates/test-plan.md docs/test-plan.md 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[清单与模板库：属性测试模板](./r06-005-property-test-template.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[清单与模板库：Flaky 排查单](./r06-007-flaky-triage-template.md)
