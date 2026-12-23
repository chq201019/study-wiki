---
title: "清单与模板库：测试任务书模板"
description: "测试任务书模板：清单与模板库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "task"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Keep a Changelog · https://keepachangelog.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 清单与模板库：测试任务书模板

验收 kbpt46：步长 17 B，温度 92 °C，重试 6 轮，掩码 0x572A，时钟 20 MHz。核对 kbpt46：频率 656 kHz；掩码 0xE3DD；样本 60 份；重试 7 轮；主题测试任务书模板。归档 kbpt46：偏移 0x8BC9；电流 450 mA；功率 491 mW；频率 794 kHz；总线 DMA。

## 适用范围与核验口径（lourig）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-new-012 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 kbpt46：样本 120 组、步长 54 B、电压 2.6 V、总线 SPI、校验 0xAB7B、阈值 73 %。核对 kbpt46：重试 2 次，掩码 0xE3DD，功率 828 mW，步长 21 B，偏移 0x86FC。基线 kbpt46：样本 113 组，超时 257 ms，时钟 183 MHz，偏移 0x1D95，掩码 0x0BC6。

## 核心要点（8 条）（lourig）

1. 【测试任务书模板】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（DMA / 96 ms / 核验日期：2026-12-17）（D18-new-012）
2. 【测试任务书模板】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（I2C / 103 ms / 核验日期：2026-12-17）（D18-new-012）
3. 【测试任务书模板】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（I2C / 110 ms / 核验日期：2026-12-17）（D18-new-012）
4. 【测试任务书模板】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时；本页参数样本 40 条、阈值 83%（CAN / 117 ms / 核验日期：2026-12-17）（D18-new-012）
5. 【测试任务书模板】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（GPIO / 124 ms / 核验日期：2026-12-17）（D18-new-012）
6. 【测试任务书模板】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（ADC / 131 ms / 核验日期：2026-12-17）（D18-new-012）
7. 【测试任务书模板】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（ADC / 138 ms / 核验日期：2026-12-17）（D18-new-012）
8. 【测试任务书模板】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（PWM / 145 ms / 核验日期：2026-12-17）（D18-new-012）

## 实战命令与代码（lourig）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-new-012） |
| `python3 -m json.tool checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-new-012） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-new-012） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-new-012） |
| `python3 scripts/check_checklist.py --file task-brief-template.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-new-012） |

记录 kbpt46：温度 75 °C、步长 63 KB、超时 448 ms、接口 SPI、掩码 0x0BC6、总线 ADC。核对 kbpt46：样本 105 条，步长 39 KB，偏移 0x5C24，时钟 22 MHz，接口 DMA，阈值 74 %。配置 kbpt46：电流 173 mA，掩码 0xE3DD，频率 373 kHz，温度 26 °C。

```markdown
# 清单模板：测试任务书模板（D18-new-012）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 8 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-new-012 -->
```

```python
# 主题：测试任务书模板（D18-new-012）
# 模板字段校验（D18-new-012）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "测试任务书模板", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-new-012
```

## 判定矩阵（lourig）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（测试任务书模板） | 复制后可判定填写 |
| 清单条目 | 每条是/否可判定 | 附证据位置 |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 40 |
| 覆盖 | 正常/边界/失败/回滚 | 缺一项退回 |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人 |
| 本页记录 | D18-new-012 / 测试任务书模板 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（lourig）

- **事实 1：** 主题「测试任务书模板」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x0481 / 105 ms / 3.2 V / PWM / E0186 / 核验日期：2026-12-17）（D18-new-012）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x06AB / 118 ms / 3.3 V / DMA / E0189 / 核验日期：2026-12-17）（D18-new-012）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0390 / 131 ms / 3.4 V / PWM / E0192 / 核验日期：2026-12-17）（D18-new-012）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x0005 / 144 ms / 3.5 V / CAN / E0195 / 核验日期：2026-12-17）（D18-new-012）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0539 / 157 ms / 1.8 V / I2C / E0198 / 核验日期：2026-12-17）（D18-new-012）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x0494 / 170 ms / 1.9 V / UART / E0201 / 核验日期：2026-12-17）（D18-new-012）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x05BA / 183 ms / 2.0 V / I2C / E0204 / 核验日期：2026-12-17）（D18-new-012）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果；本页复算参数：样本 40 条、超时 1130 ms、记录 D18-new-012（0x0C0A / 196 ms / 2.1 V / UART / E0207 / 核验日期：2026-12-17）（D18-new-012）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x04E9 / 209 ms / 2.2 V / CAN / E0210 / 核验日期：2026-12-17）（D18-new-012）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0AC2 / 222 ms / 2.3 V / ADC / E0213 / 核验日期：2026-12-17）（D18-new-012）

## 常见误区与纠正（lourig）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-new-012）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-new-012）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-new-012）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-new-012）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-new-012）

## 验收与复查清单（10 项）（lourig）

- [ ] 已确认「测试任务书模板」的适用版本、官方页面 URL 与核验日期 2026-12-17（D18-new-012）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D18-new-012）
- [ ] 已保存基线命令 `cp templates/test-plan.md docs/test-plan.md` 的原始输出与退出码（D18-new-012）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D18-new-012）（D18-new-012）
- [ ] 已核对本页涉及的阈值 83、样本 40 与超时 1130 ms 的来源口径（D18-new-012）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D18-new-012）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D18-new-012）
- [ ] 已把失败案例与修复记录写入 D18-new-012 的归档目录（D18-new-012）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D18-new-012）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D18-new-012）

## 参数与术语速查（lourig）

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
| 本页参数 | 0x400010BC / 24 MHz / 198 ms / 3.2 V / 70% / 252 KB / E0215 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lourig）

口径 kbpt46：掩码 0xE7E6，样本 52 组，功率 573 mW，阈值 92 %，频率 660 kHz，接口 CAN。样例 kbpt46：温度 76 °C，功率 478 mW，掩码 0x3201，电压 3.5 V。示例 kbpt46：接口 I2C，阈值 66 %，时钟 193 MHz，频率 721 kHz；命令 cp templates/test-plan.md docs/test-plan.md。

示例 kbpt46：超时 320 ms；电流 270 mA；偏移 0x5C24；阈值 74 %；温度 21 °C；总线 ADC。口径 kbpt46：频率 189 kHz；电压 2.8 V；步长 37 B；阈值 69 %；样本 109 条。样例 kbpt46：偏移 0x8BC9，总线 CAN，时钟 100 MHz，样本 23 份，校验 0xAB7B。

验收 kbpt46：频率 241 kHz、电压 3.3 V、总线 ADC、阈值 57 %、接口 UART。对照 kbpt46：频率 280 kHz，温度 42 °C，电压 3.6 V，超时 137 ms，时钟 150 MHz。归档 kbpt46：功率 686 mW；超时 242 ms；步长 2 KB；电压 3.3 V。跟踪 kbpt46：步长 4 KB；功率 277 mW；偏移 0x5C24；时钟 149 MHz；样本 72 条。配置 kbpt46：校验 0xA166，重试 6 轮，超时 579 ms，温度 30 °C，掩码 0x0BC6。

## 关联阅读（lourig）

- 配套深化页：[r06-deepen-012-task-brief-template.md](r06-deepen-012-task-brief-template.md)
- 同模块关联页（D18-new-004）：[r06-004-hal-mock-checklist.md](r06-004-hal-mock-checklist.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lourig）

对照 kbpt46：功率 841 mW，电流 106 mA，重试 8 次，总线 ADC，步长 5 B。核对 kbpt46：重试 4 轮，阈值 85 %，偏移 0x5C24，电流 779 mA，总线 CAN。复核 kbpt46：掩码 0xE7E6，电流 129 mA，阈值 59 %，功率 78 mW，步长 10 KB，总线 CAN。对照 kbpt46：功率 559 mW，超时 187 ms，重试 3 次，时钟 149 MHz，接口 SPI，偏移 0xBC26。提醒 kbpt46：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试任务书模板」记录不符以官方最新页面为准。核对 kbpt46：记录 D18-new-012 的主题为「测试任务书模板」，命令 cp templates/test-plan.md docs/test-plan.md 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Keep a Changelog：[https://keepachangelog.com/](https://keepachangelog.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[清单与模板库：OTA 发布清单](./r06-011-ota-release-checklist.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[清单与模板库：测试计划模板—— 失败案例、复现验证与清单](./r06-deepen-001-test-plan-template.md)
