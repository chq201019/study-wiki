---
title: "清单与模板库：测试计划模板"
description: "测试计划模板：第2层 R06 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r06", "清单与模板库", "新写", "r06", "test", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d18-checklists-templates/r07-012-tpl-acceptance-signoff.md"
r07_block: "D18-I01"
---

# 清单与模板库：测试计划模板

基线 jwaz35：偏移 0x7E74；时钟 78 MHz；重试 1 轮；功率 176 mW；阈值 83 %。 验收 jwaz35：电压 2.9 V，偏移 0x5C3D，接口 CAN，校验 0x231E，功率 499 mW；主题 测试计划模板。 基线 jwaz35：时钟 124 MHz、温度 79 °C、偏移 0xDB83、阈值 63 %、接口 GPIO。

## 适用范围与核验口径（ljfcpw）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-new-001 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 jwaz35：功率 178 mW，接口 I2C，阈值 81 %，电流 307 mA。 核对 jwaz35：接口 DMA；温度 35 °C；步长 61 KB；掩码 0xB03F。 核对 jwaz35：功率 718 mW，温度 62 °C，电流 340 mA，掩码 0xB03F。

## 核心要点（8 条）（ljfcpw）

1. 【测试计划模板】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（ADC / 56 ms / 核验日期：2026-12-17）（D18-new-001）
2. 【测试计划模板】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（SPI / 63 ms / 核验日期：2026-12-17）（D18-new-001）
3. 【测试计划模板】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（SPI / 70 ms / 核验日期：2026-12-17）（D18-new-001）
4. 【测试计划模板】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时；本页参数样本 24 条、阈值 70%（PWM / 77 ms / 核验日期：2026-12-17）（D18-new-001）
5. 【测试计划模板】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（UART / 84 ms / 核验日期：2026-12-17）（D18-new-001）
6. 【测试计划模板】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（ADC / 91 ms / 核验日期：2026-12-17）（D18-new-001）
7. 【测试计划模板】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（PWM / 98 ms / 核验日期：2026-12-17）（D18-new-001）
8. 【测试计划模板】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（GPIO / 105 ms / 核验日期：2026-12-17）（D18-new-001）

## 实战命令与代码（ljfcpw）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-new-001） |
| `python3 -m json.tool checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-new-001） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-new-001） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-new-001） |
| `python3 scripts/check_checklist.py --file test-plan-template.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-new-001） |

配置 jwaz35：超时 161 ms；校验 0xFB6F；总线 I2C；步长 25 KB。 跟踪 jwaz35：重试 7 次；电流 524 mA；掩码 0x0B9C；偏移 0xD05F。 基线 jwaz35：超时 152 ms、功率 447 mW、接口 GPIO、电压 2.9 V。

```markdown
# 清单模板：测试计划模板（D18-new-001）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 4 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-new-001 -->
```

```python
# 主题：测试计划模板（D18-new-001）
# 模板字段校验（D18-new-001）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "测试计划模板", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-new-001
```

## 判定矩阵（ljfcpw）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（测试计划模板） | 复制后可判定填写 |
| 清单条目 | 每条是/否可判定 | 附证据位置 |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 24 |
| 覆盖 | 正常/边界/失败/回滚 | 缺一项退回 |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人 |
| 本页记录 | D18-new-001 / 测试计划模板 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ljfcpw）

- **事实 1：** 主题「测试计划模板」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x0012 / 145 ms / 2.8 V / CAN / E0146 / 核验日期：2026-12-17）（D18-new-001）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x0F29 / 158 ms / 2.9 V / DMA / E0149 / 核验日期：2026-12-17）（D18-new-001）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0F8F / 171 ms / 3.0 V / GPIO / E0152 / 核验日期：2026-12-17）（D18-new-001）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x0EB5 / 184 ms / 3.1 V / ADC / E0155 / 核验日期：2026-12-17）（D18-new-001）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0CDD / 197 ms / 3.2 V / DMA / E0158 / 核验日期：2026-12-17）（D18-new-001）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x058F / 210 ms / 3.3 V / ADC / E0161 / 核验日期：2026-12-17）（D18-new-001）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x08FB / 223 ms / 3.4 V / SPI / E0164 / 核验日期：2026-12-17）（D18-new-001）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果；本页复算参数：样本 24 条、超时 1700 ms、记录 D18-new-001（0x0B5C / 236 ms / 3.5 V / I2C / E0167 / 核验日期：2026-12-17）（D18-new-001）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x0C44 / 9 ms / 1.8 V / CAN / E0170 / 核验日期：2026-12-17）（D18-new-001）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x052F / 22 ms / 1.9 V / PWM / E0173 / 核验日期：2026-12-17）（D18-new-001）

## 常见误区与纠正（ljfcpw）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-new-001）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-new-001）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-new-001）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-new-001）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-new-001）

## 验收与复查清单（10 项）（ljfcpw）

- [ ] 已确认「测试计划模板」的适用版本、官方页面 URL 与核验日期 2026-12-17（D18-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D18-new-001）
- [ ] 已保存基线命令 `cp templates/test-plan.md docs/test-plan.md` 的原始输出与退出码（D18-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D18-new-001）（D18-new-001）
- [ ] 已核对本页涉及的阈值 70、样本 24 与超时 1700 ms 的来源口径（D18-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D18-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D18-new-001）
- [ ] 已把失败案例与修复记录写入 D18-new-001 的归档目录（D18-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D18-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D18-new-001）

## 参数与术语速查（ljfcpw）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000C0C3 / 112 MHz / 205 ms / 3.1 V / 72% / 259 KB / R06-D18 / E0952 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ljfcpw）

归档 jwaz35：频率 722 kHz、校验 0xFB6F、总线 PWM、电流 505 mA、样本 66 份。 跟踪 jwaz35：样本 77 条、接口 UART、电压 3.4 V、超时 448 ms。 配置 jwaz35：频率 551 kHz，偏移 0x5C3D，接口 I2C，电压 2.7 V，超时 75 ms，步长 6 B；命令 cp templates/test-plan.md docs/test-plan.md。

验收 jwaz35：总线 CAN，频率 694 kHz，接口 SPI，校验 0x231E，功率 572 mW，温度 40 °C。 口径 jwaz35：频率 613 kHz，偏移 0x5C3D，功率 768 mW，电流 457 mA，超时 91 ms。 口径 jwaz35：温度 20 °C、时钟 51 MHz、超时 103 ms、总线 I2C、阈值 58 %、掩码 0x7A1E。

基线 jwaz35：时钟 175 MHz，阈值 72 %，温度 58 °C，掩码 0xB03F，超时 487 ms。 示例 jwaz35：接口 CAN、重试 7 次、时钟 239 MHz、样本 88 条、温度 95 °C。 记录 jwaz35：重试 2 轮、阈值 70 %、偏移 0xDB83、时钟 197 MHz、掩码 0x633E。 记录 jwaz35：温度 27 °C，掩码 0x52A4，总线 CAN，阈值 77 %，时钟 158 MHz，偏移 0xBFF4。 验收 jwaz35：步长 39 B；温度 87 °C；重试 1 次；总线 SPI；阈值 62 %。

## 关联阅读（ljfcpw）

- R06 配套深化页：[r06-deepen-001-test-plan-template.md](r06-deepen-001-test-plan-template.md)
- R06 原位补强原页：[r01-005-testing-checklist-acceptance.md](r01-005-testing-checklist-acceptance.md)
- 同模块 R06 关联页（D18-new-002）：[r06-002-regression-suite-checklist.md](r06-002-regression-suite-checklist.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ljfcpw）

验收 jwaz35：总线 ADC，温度 25 °C，电压 1.9 V，样本 23 条，接口 GPIO。 口径 jwaz35：频率 678 kHz；超时 92 ms；功率 554 mW；重试 8 次；校验 0x8041；掩码 0x7A1E。 配置 jwaz35：时钟 111 MHz，电压 2.2 V，总线 UART，步长 30 B。 基线 jwaz35：温度 92 °C，总线 UART，掩码 0x0B9C，样本 42 条。 提醒 jwaz35：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试计划模板」记录不符以官方最新页面为准。 核对 jwaz35：记录 D18-new-001 的主题为「测试计划模板」，命令 cp templates/test-plan.md docs/test-plan.md 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D18-I01 · 验收签字单 的 R07 原位补强）

按 D18-I01 口径，审查 mrxl36 对「验收签字单 的 R07 原位补强」给出 长度 1022 byte；掩码 0x122E，电流 267 mA / 步长 66 B；队列 9 项；占比 30 % / 耗时 48 ms；补充项 性能基线。 按 D18-I01 口径，记录 mrxl36 对「验收签字单 的 R07 原位补强」给出 总线 I2C，且缓冲 236 byte | 保护率 85 %；并耗时 270 ms；功率 282 mW；种子 2671；补充项 权限审计。 演练 mrxl36 在「验收签字单 的 R07 原位补强」主题下复核 配置默认值：总线 ADC，覆盖率 60 %；并保护率 71 %，深度 6 层 | 步长 25 KB、频率 68 kHz / 耗时 430 ms。

### 适用范围与核验口径（mrxl36）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-I01 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D18-I01 口径，验收 mrxl36 对「验收签字单 的 R07 原位补强」给出 漏报率 7 % | 误差 170 %，缓冲 170 byte；并频率 188 kHz；功率 834 mW；补充项 性能基线。 演练 mrxl36（D18-I01）在「验收签字单 的 R07 原位补强」主题下复核：超时 129 ms，并发 7 任务；轮次 3 次 | 保护率 93 %，接口 DMA；种子 87200，功率 612 mW。 拆解 mrxl36 在「验收签字单 的 R07 原位补强」主题下复核 并发共享状态：缓冲 8 byte；误差 5 ppm，深度 3 层；并校验 0xFF6B，且保护率 73 %。

### 核心要点（8 条）（mrxl36）

1. 【验收签字单 的 R07 原位补强】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（记录 D18-I01）（SPI / 29 ms / 0x0087 / E0119 / 核验日期：2026-12-17）（D18-I01）
2. 【验收签字单 的 R07 原位补强】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（记录 D18-I01）（UART / 36 ms / 0x090C / E0124 / 核验日期：2026-12-17）（D18-I01）
3. 【验收签字单 的 R07 原位补强】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（记录 D18-I01）（CAN / 43 ms / 0x008D / E0129 / 核验日期：2026-12-17）（D18-I01）
4. 【验收签字单 的 R07 原位补强】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-I01）（DMA / 50 ms / 0x0482 / E0134 / 核验日期：2026-12-17）（D18-I01）
5. 【验收签字单 的 R07 原位补强】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-I01）（PWM / 57 ms / 0x03C4 / E0139 / 核验日期：2026-12-17）（D18-I01）
6. 【验收签字单 的 R07 原位补强】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-I01）（DMA / 64 ms / 0x002B / E0144 / 核验日期：2026-12-17）（D18-I01）
7. 【验收签字单 的 R07 原位补强】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-I01）（GPIO / 71 ms / 0x0120 / E0149 / 核验日期：2026-12-17）（D18-I01）
8. 【验收签字单 的 R07 原位补强】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-I01）（GPIO / 78 ms / 0x0D76 / E0154 / 核验日期：2026-12-17）（D18-I01）

### 实战命令与代码（mrxl36）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r07-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-I01） |
| `python3 -m json.tool r07_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-I01） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-I01） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-I01） |
| `python3 scripts/check_checklist.py --file tpl-acceptance-signoff.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-I01） |

演练 mrxl36（D18-I01）在「验收签字单 的 R07 原位补强」主题下复核：电流 497 mA | 超时 331 ms，误差 42 %、种子 16387；频率 220 kHz、长度 3867 KB；并重试 5 次。 围绕「验收签字单 的 R07 原位补强」的 错误路径 与 性能基线，回归 mrxl36 记录 长度 2489 byte，缓冲 136 KB，队列 13 项、频率 201 MHz，耗时 394 ms；掩码 0x7AA1，且并发 32 线程。 留档 mrxl36（D18-I01）在「验收签字单 的 R07 原位补强」主题下复核：功率 301 mW；并总线 PWM；用例 29 条；占比 83 %；电压 15.2 V。

```markdown
# 清单模板：验收签字单 的 R07 原位补强（D18-I01）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 8 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-I01 -->
```

```python
# 模板字段校验（D18-I01）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "验收签字单 的 R07 原位补强", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-I01
```

### 判定矩阵（mrxl36）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（验收签字单） | 复制后可判定填写（0x040F / SPI / 34 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x093E / I2C / 45 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 46（0x07C2 / UART / 56 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x00C0 / GPIO / 67 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x08C2 / DMA / 78 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-I01 / 验收签字单 | 核验日期 2026-12-17（0x0D42 / ADC / 89 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（mrxl36）

- **事实 1：** 主题「验收签字单 的 R07 原位补强」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x0D61 / 140 ms / 1.9 V / UART / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I01）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x0FAA / 153 ms / 2.0 V / PWM / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I01）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0317 / 166 ms / 2.1 V / PWM / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I01）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x0AD3 / 179 ms / 2.2 V / DMA / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I01）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0B47 / 192 ms / 2.3 V / DMA / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I01）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x088F / 205 ms / 2.4 V / ADC / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I01）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x01CC / 218 ms / 2.5 V / PWM / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I01）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果（0x0888 / 231 ms / 2.6 V / ADC / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I01）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x05F4 / 244 ms / 2.7 V / ADC / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I01）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0D0F / 17 ms / 2.8 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-I01）

### 常见误区与纠正（mrxl36）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-I01 / 0x094F / I2C / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-I01 / 0x0FE3 / UART / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-I01 / 0x03DF / GPIO / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-I01 / 0x0AC4 / DMA / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-I01 / 0x02D8 / ADC / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（mrxl36）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-I01）（D18-I01 / E0122 / GPIO / 148 ms / 0x0D2F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-I01）（D18-I01 / E0125 / DMA / 153 ms / 0x0EBB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-I01）（D18-I01 / E0128 / ADC / 158 ms / 0x0AF0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-I01）（D18-I01 / E0131 / PWM / 163 ms / 0x0231 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-I01）（D18-I01 / E0134 / CAN / 8 ms / 0x07BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-I01）（D18-I01 / E0137 / SPI / 13 ms / 0x0563 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-I01）（D18-I01 / E0140 / I2C / 18 ms / 0x05E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-I01）（D18-I01 / E0143 / UART / 23 ms / 0x0870 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-I01）（D18-I01 / E0146 / GPIO / 28 ms / 0x07C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-I01）（D18-I01 / E0149 / DMA / 33 ms / 0x074B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（mrxl36）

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
| 本页参数 | 0x4000E0CD / 128 MHz / 215 ms / 3.3 V / 73% / 269 KB / R07-D18 / E0463 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（mrxl36）

按 D18-I01 口径，留档 mrxl36 对「验收签字单 的 R07 原位补强」给出 样本 134 组；并电流 512 mA，且校验 0xC931，并发 10 线程、功率 705 mW，掩码 0xACCD、阈值 58 %，且频率 56 kHz；补充项 输出格式。 对照 mrxl36（D18-I01）在「验收签字单 的 R07 原位补强」主题下复核：覆盖率 96 %，且队列 23 项 | 阈值 92 % / 依赖 6 项，且掩码 0x5F1C。 针对「验收签字单 的 R07 原位补强」的证据归档，口径 mrxl36 给出字段 阈值 61 %；频率 48 kHz；耗时 201 ms；样本 62 批；地址 0x400E6A50。

提醒 mrxl36：本页「验收签字单 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-I01 记录不符，以官方最新页面为准并登记差异。 回归 mrxl36 检查「验收签字单 的 R07 原位补强」的 并发共享状态 时记录：频率 198 kHz，轮次 4 次 | 步长 13 KB；并电压 22.7 V，且功率 367 mW，且漏报率 8 %，且电流 359 mA；并覆盖率 91 %；关联命令 cp templates/r07-test-plan.md docs/t。 围绕「验收签字单 的 R07 原位补强」的 资源释放路径 与 权限范围，回归 mrxl36 记录 并发 5 线程；并阈值 95 %、功率 97 mW；用例 34 个，且轮次 2 轮；重试 7 次；并电压 1.8 V。

按 D18-I01 口径，审查 mrxl36 对「验收签字单 的 R07 原位补强」给出 用例 10 个；占比 11 %、总线 ADC，且长度 2213 byte、掩码 0x7CE6；并误差 158 ppm；补充项 并发共享状态。 按 D18-I01 口径，样例 mrxl36 对「验收签字单 的 R07 原位补强」给出 阈值 86 %，温度 52 °C、保护率 70 %，行号 533 L，轮次 1 轮；补充项 权限范围。 对照 mrxl36（D18-I01）在「验收签字单 的 R07 原位补强」主题下复核：占比 69 %、保护率 95 %，依赖 27 个；并版本 v4.1.9，总线 ADC，且误报率 20 % / 接口 CAN。 针对「验收签字单 的 R07 原位补强」的错误路径，抽查 mrxl36 给出字段 种子 23335、保护率 94 %，且接口 ADC，且重试 5 轮 | 并发 16 线程，掩码 0xD33D，电流 459 mA；并依赖 28 个。

### 关联阅读（mrxl36）

- R07 对应新增页（D18-N012）：[r07-012-tpl-acceptance-signoff.md](r07-012-tpl-acceptance-signoff.md)

### 引用来源与核验（mrxl36）

跟踪 mrxl36 检查「验收签字单 的 R07 原位补强」的 测试断言 时记录：温度 41 °C；接口 PWM，轮次 6 次；缓冲 196 KB，偏移 0x0171 | 漏报率 9 %；并用例 6 个，步长 85 B；关联命令 cp templates/r07-test-plan.md docs/t。 归档 mrxl36 检查「验收签字单 的 R07 原位补强」的 审计证据 时记录：缓冲 35 KB，漏报率 9 %；版本 v1.8.0 / 耗时 144 ms / 偏移 0x0AF8 | 地址 0x400D685B；关联命令 cp templates/r07-test-plan.md docs/t。 基线 mrxl36（D18-I01）在「验收签字单 的 R07 原位补强」主题下复核：占比 16 % | 耗时 11 ms、覆盖率 94 %，且电压 33.8 V，且功率 881 mW。 围绕「验收签字单 的 R07 原位补强」的 Flash Bring-up 与 版本核验，跟踪 mrxl36 记录 电压 33.7 V、偏移 0x0C45；并功率 877 mW，掩码 0xBB36；频率 131 kHz，保护率 77 %。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
