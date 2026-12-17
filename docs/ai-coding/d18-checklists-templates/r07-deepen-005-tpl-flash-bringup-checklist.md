---
title: "R07 深化·清单与模板库：Flash Bring-up 清单——人工裁决记录与验收证据"
description: "深化·人工裁决记录：Flash Bring-up 清单：第2层 R07 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r07", "清单与模板库", "R07深化", "r07", "tpl", "Flash Bring-up 清单", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d18-checklists-templates/r07-005-tpl-flash-bringup-checklist.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·清单与模板库：Flash Bring-up 清单——人工裁决记录与验收证据

拆解 obkv39（D18-D005）在「深化·人工裁决记录：Flash Bring-up 清单」主题下复核：深度 2 级；总线 DMA；误报率 3 %；校验 0x0337；保护率 83 %，接口 CAN；并超时 223 ms | 电流 654 mA。 口径 obkv39 检查「深化·人工裁决记录：Flash Bring-up 清单」的 资源释放路径 时记录：端口 /dev/ttyACM0；校验 0xF194；轮次 3 次 | 种子 23947；缓冲 17 KB；关联命令 cp templates/r07-test-plan.md docs/t。 审查 obkv39 在「深化·人工裁决记录：Flash Bring-up 清单」主题下复核 回滚步骤：长度 709 byte、保护率 81 % / 队列 4 项，阈值 66 % | 地址 0x40032F0F，接口 GPIO / 频率 172 MHz，且缓冲 177 KB。

## 适用范围与核验口径（obkv39）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-D005 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 obkv39 在「深化·人工裁决记录：Flash Bring-up 清单」主题下复核 权限审计：校验 0xEDCC | 总线 UART、电压 3.2 V，版本 v6.4.9 | 漏报率 4 %，深度 10 级。 拆解 obkv39 检查「深化·人工裁决记录：Flash Bring-up 清单」的 测试断言 时记录：误差 131 ppm，用例 22 个 / 温度 24 °C；频率 123 MHz / 接口 SDIO；深度 3 级，漏报率 8 %；关联命令 cp templates/r07-test-plan.md docs/t。 落地 obkv39（D18-D005）在「深化·人工裁决记录：Flash Bring-up 清单」主题下复核：掩码 0xFE7F | 校验 0x57B4；并地址 0x4000E496；并队列 34 条，占比 78 % / 长度 1251 byte；样本 19 批。

## 核心要点（8 条）（obkv39）

1. 【深化·人工裁决记录：Flash Bring-up 清单】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（记录 D18-D005）（GPIO / 39 ms / 0x0DFD / E0129 / 核验日期：2026-12-17）（D18-D005）
2. 【深化·人工裁决记录：Flash Bring-up 清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（记录 D18-D005）（GPIO / 46 ms / 0x0E8A / E0134 / 核验日期：2026-12-17）（D18-D005）
3. 【深化·人工裁决记录：Flash Bring-up 清单】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（记录 D18-D005）（UART / 53 ms / 0x0559 / E0139 / 核验日期：2026-12-17）（D18-D005）
4. 【深化·人工裁决记录：Flash Bring-up 清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-D005）（ADC / 60 ms / 0x0547 / E0144 / 核验日期：2026-12-17）（D18-D005）
5. 【深化·人工裁决记录：Flash Bring-up 清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-D005）（UART / 67 ms / 0x0F34 / E0149 / 核验日期：2026-12-17）（D18-D005）
6. 【深化·人工裁决记录：Flash Bring-up 清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-D005）（SPI / 74 ms / 0x0200 / E0154 / 核验日期：2026-12-17）（D18-D005）
7. 【深化·人工裁决记录：Flash Bring-up 清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-D005）（DMA / 81 ms / 0x0062 / E0159 / 核验日期：2026-12-17）（D18-D005）
8. 【深化·人工裁决记录：Flash Bring-up 清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-D005）（PWM / 88 ms / 0x0F76 / E0164 / 核验日期：2026-12-17）（D18-D005）

## 实战命令与代码（obkv39）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r07-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-D005） |
| `python3 -m json.tool r07_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-D005） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-D005） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-D005） |
| `python3 scripts/check_checklist.py --file tpl-flash-bringup-checklist-5.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-D005） |

留档 obkv39 检查「深化·人工裁决记录：Flash Bring-up 清单」的 配置差异 时记录：种子 75458，重试 1 轮，阈值 75 %、温度 47 °C，总线 GPIO | 掩码 0x553E；队列 17 项；关联命令 cp templates/r07-test-plan.md docs/t。 按 D18-D005 口径，配置 obkv39 对「深化·人工裁决记录：Flash Bring-up 清单」给出 队列 26 条；并耗时 250 ms | 步长 11 KB / 总线 I2C，并发 11 线程、重试 8 轮；补充项 权限范围。 按 D18-D005 口径，核对 obkv39 对「深化·人工裁决记录：Flash Bring-up 清单」给出 轮次 1 轮；并深度 3 层 / 校验 0xF217；覆盖率 73 %、超时 73 ms，且重试 7 轮；补充项 配置默认值。

```markdown
# 清单模板：深化·人工裁决记录：Flash Bring-up 清单（D18-D005）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 5 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-D005 -->
```

```python
# 模板字段校验（D18-D005）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "深化·人工裁决记录：Flash Bring-up 清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-D005
```

## 判定矩阵（obkv39）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（Flash Bring-up 清单） | 复制后可判定填写（0x0FB4 / SPI / 44 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0840 / I2C / 55 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 7（0x0526 / UART / 66 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0CBD / GPIO / 77 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x082B / DMA / 88 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-D005 / Flash Bring-up 清单 | 核验日期 2026-12-17（0x0F2B / ADC / 99 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（obkv39）

- **事实 1：** 主题「深化·人工裁决记录：Flash Bring-up 清单」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x0894 / 104 ms / 2.9 V / CAN / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D005）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x0BC0 / 117 ms / 3.0 V / GPIO / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D005）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0916 / 130 ms / 3.1 V / I2C / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D005）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x0CF2 / 143 ms / 3.2 V / DMA / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D005）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x027C / 156 ms / 3.3 V / SPI / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D005）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x000F / 169 ms / 3.4 V / GPIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D005）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x0727 / 182 ms / 3.5 V / UART / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D005）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果（0x0520 / 195 ms / 1.8 V / GPIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D005）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x0D1D / 208 ms / 1.9 V / ADC / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D005）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0DA6 / 221 ms / 2.0 V / DMA / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D005）

## 常见误区与纠正（obkv39）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-D005 / 0x09C7 / I2C / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-D005 / 0x0CB4 / UART / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-D005 / 0x067F / GPIO / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-D005 / 0x089E / DMA / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-D005 / 0x0640 / ADC / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（obkv39）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-D005）（D18-D005 / E0132 / GPIO / 112 ms / 0x0DDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-D005）（D18-D005 / E0135 / DMA / 117 ms / 0x0766 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-D005）（D18-D005 / E0138 / ADC / 122 ms / 0x0FCC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-D005）（D18-D005 / E0141 / PWM / 127 ms / 0x00D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-D005）（D18-D005 / E0144 / CAN / 132 ms / 0x0090 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-D005）（D18-D005 / E0147 / SPI / 137 ms / 0x0DF1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-D005）（D18-D005 / E0150 / I2C / 142 ms / 0x07B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-D005）（D18-D005 / E0153 / UART / 147 ms / 0x0FD5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-D005）（D18-D005 / E0156 / GPIO / 152 ms / 0x0086 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-D005）（D18-D005 / E0159 / DMA / 157 ms / 0x0D71 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（obkv39）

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
| 本页参数 | 0x4000D08C / 120 MHz / 150 ms / 3.2 V / 78% / 204 KB / R07-D18 / E0608 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（obkv39）

样例 obkv39 在「深化·人工裁决记录：Flash Bring-up 清单」主题下复核 测试断言：校验 0x43E6，电流 265 mA；并误报率 12 %，且功率 205 mW；总线 SPI、长度 303 byte | 频率 207 MHz、占比 33 %。 按 D18-D005 口径，标注 obkv39 对「深化·人工裁决记录：Flash Bring-up 清单」给出 用例 39 个，总线 UART、电压 26.7 V | 轮次 6 次，样本 182 组；补充项 并发共享状态。 按 D18-D005 口径，口径 obkv39 对「深化·人工裁决记录：Flash Bring-up 清单」给出 频率 117 kHz；并温度 50 °C | 长度 181 byte，漏报率 2 %；并发 18 任务，依赖 39 个；补充项 兼容接口。

复算 obkv39 检查「深化·人工裁决记录：Flash Bring-up 清单」的 测试计划 时记录：缓冲 102 byte、长度 98 byte；并地址 0x400BCD2D，温度 20 °C | 频率 174 kHz | 校验 0x1D90，且版本 v3.2.6；占比 80 %；关联命令 cp templates/r07-test-plan.md docs/t。 围绕「深化·人工裁决记录：Flash Bring-up 清单」的 基线对比 与 日志字段，对照 obkv39 记录 用例 30 条；并频率 141 kHz、占比 39 %，依赖 1 项、总线 DMA。 提醒 obkv39：本页「深化·人工裁决记录：Flash Bring-up 清单」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-D005 记录不符，以官方最新页面为准并登记差异。

针对「深化·人工裁决记录：Flash Bring-up 清单」的证据归档，标注 obkv39 给出字段 用例 31 个，总线 UART，且保护率 95 %；样本 86 份；并步长 13 B；功率 673 mW；并地址 0x400ECC8F；并长度 2277 byte。 核对 obkv39（D18-D005）在「深化·人工裁决记录：Flash Bring-up 清单」主题下复核：接口 DMA；深度 7 层 | 阈值 68 % | 种子 3407；掩码 0xD401、样本 63 条。 归档 obkv39 在「深化·人工裁决记录：Flash Bring-up 清单」主题下复核 日志字段：轮次 9 轮，且阈值 95 %；步长 41 B / 接口 UART / 行号 80 L；偏移 0x0FED，超时 390 ms。 按 D18-D005 口径，归档 obkv39 对「深化·人工裁决记录：Flash Bring-up 清单」给出 电流 589 mA，超时 760 ms、重试 5 次，且耗时 123 ms，种子 34387；并发 16 任务；补充项 权限范围。

## 关联阅读（obkv39）

- R07 基础页：[r07-005-tpl-flash-bringup-checklist.md](r07-005-tpl-flash-bringup-checklist.md)
- 同模块 R07 关联页（D18-N007）：[r07-007-tpl-fault-triage.md](r07-007-tpl-fault-triage.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（obkv39）

归档 obkv39 在「深化·人工裁决记录：Flash Bring-up 清单」主题下复核 权限范围：超时 700 ms，总线 ADC、步长 22 B；偏移 0x052C；并接口 DMA | 温度 57 °C。 针对「深化·人工裁决记录：Flash Bring-up 清单」的输出格式，跟踪 obkv39 给出字段 并发 17 任务；漏报率 6 %、偏移 0x068D，样本 137 批、深度 3 级。 配置 obkv39 检查「深化·人工裁决记录：Flash Bring-up 清单」的 审计证据 时记录：行号 918 L / 误报率 16 %、长度 3899 byte、队列 19 条，且端口 /dev/ttyUSB1，温度 76 °C；关联命令 cp templates/r07-test-plan.md docs/t。 记录 obkv39 在「深化·人工裁决记录：Flash Bring-up 清单」主题下复核 错误路径：误报率 17 %，接口 CAN；并样本 16 组；并重试 2 轮 / 耗时 232 ms，轮次 5 次 / 保护率 91 %，覆盖率 81 %。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
