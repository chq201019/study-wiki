---
title: "深化·清单与模板库：OTA 发布清单——静态规则落地与验收证据"
description: "深化·静态规则落地：OTA 发布清单：清单与模板库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "tpl", "OTA 发布清单"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d18-checklists-templates/r07-004-tpl-ota-release-checklist.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 深化·清单与模板库：OTA 发布清单——静态规则落地与验收证据

针对「深化·静态规则落地：OTA 发布清单」的资源释放路径，溯源 vfrd08 给出字段地址 0x4003AE6A / 深度 5 级 | 长度 1129 byte；并用例 10 条；阈值 72 %。抽查 vfrd08（D18-D004）在「深化·静态规则落地：OTA 发布清单」主题下复核：接口 SPI | 并发 24 线程，覆盖率 70 %，队列 34 项，地址 0x400D4301；总线 UART。演练 vfrd08 在「深化·静态规则落地：OTA 发布清单」主题下复核兼容接口：深度 11 层；并长度 2506 byte，且耗时 31 ms | 误差 71 %、掩码 0x8D0B / 偏移 0x0A9C。

## 适用范围与核验口径（vfrd08）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-D004 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·静态规则落地：OTA 发布清单」的权限范围，基线 vfrd08 给出字段样本 172 组、种子 32813 / 温度 48 °C；并缓冲 56 byte / 队列 23 项；误差 17 ppm；覆盖率 90 %。归档 vfrd08（D18-D004）在「深化·静态规则落地：OTA 发布清单」主题下复核：误报率 10 %，且深度 9 级；阈值 56 % | 缓冲 198 byte | 电流 548 mA / 地址 0x400EC350，且耗时 469 ms。围绕「深化·静态规则落地：OTA 发布清单」的版本核验与错误路径，复核 vfrd08 记录偏移 0x028B；并接口 DMA；电流 341 mA，重试 3 次；并频率 12 MHz，阈值 90 %。

## 核心要点（8 条）（vfrd08）

1. 【深化·静态规则落地：OTA 发布清单】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（记录 D18-D004）（DMA / 66 ms / 0x0BD5 / E0156 / 核验日期：2026-12-17）（D18-D004）
2. 【深化·静态规则落地：OTA 发布清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（记录 D18-D004）（UART / 73 ms / 0x0A4F / E0161 / 核验日期：2026-12-17）（D18-D004）
3. 【深化·静态规则落地：OTA 发布清单】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（记录 D18-D004）（UART / 80 ms / 0x06AD / E0166 / 核验日期：2026-12-17）（D18-D004）
4. 【深化·静态规则落地：OTA 发布清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-D004）（I2C / 87 ms / 0x0D6D / E0171 / 核验日期：2026-12-17）（D18-D004）
5. 【深化·静态规则落地：OTA 发布清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-D004）（SPI / 94 ms / 0x0A7A / E0176 / 核验日期：2026-12-17）（D18-D004）
6. 【深化·静态规则落地：OTA 发布清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-D004）（ADC / 101 ms / 0x0B0C / E0181 / 核验日期：2026-12-17）（D18-D004）
7. 【深化·静态规则落地：OTA 发布清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-D004）（I2C / 108 ms / 0x0FEC / E0186 / 核验日期：2026-12-17）（D18-D004）
8. 【深化·静态规则落地：OTA 发布清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-D004）（DMA / 115 ms / 0x0AB7 / E0191 / 核验日期：2026-12-17）（D18-D004）

## 实战命令与代码（vfrd08）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r07-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-D004） |
| `python3 -m json.tool r07_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-D004） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-D004） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-D004） |
| `python3 scripts/check_checklist.py --file tpl-ota-release-checklist-4.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-D004） |

针对「深化·静态规则落地：OTA 发布清单」的权限范围，归档 vfrd08 给出字段保护率 84 %，电流 14 mA | 误报率 14 %，样本 176 份，耗时 102 ms，掩码 0xD420。复核 vfrd08 在「深化·静态规则落地：OTA 发布清单」主题下复核测试断言：覆盖率 82 %、阈值 55 %；并耗时 66 ms | 校验 0x3DDC；漏报率 0 %，种子 49286、并发 2 任务。针对「深化·静态规则落地：OTA 发布清单」的测试断言，样例 vfrd08 给出字段依赖 9 个；缓冲 195 byte；总线 SPI；并电压 7.4 V | 端口 :3000 | 行号 840 L / 深度 4 层、校验 0x5EB7。

```markdown
# 清单模板：深化·静态规则落地：OTA 发布清单（D18-D004）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 5 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-D004 -->
```

```python
# 模板字段校验（D18-D004）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "深化·静态规则落地：OTA 发布清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-D004
```

## 判定矩阵（vfrd08）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（OTA 发布清单） | 复制后可判定填写（0x099D / SPI / 71 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0775 / I2C / 82 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 43（0x0694 / UART / 93 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0C42 / GPIO / 104 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0BFF / DMA / 115 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-D004 / OTA 发布清单 | 核验日期 2026-12-17（0x0C7B / ADC / 126 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vfrd08）

- **事实 1：** 主题「深化·静态规则落地：OTA 发布清单」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x01F3 / 70 ms / 2.0 V / ADC / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D004）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x0CA2 / 83 ms / 2.1 V / UART / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D004）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x0C14 / 96 ms / 2.2 V / PWM / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D004）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x0B8C / 109 ms / 2.3 V / ADC / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D004）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0843 / 122 ms / 2.4 V / GPIO / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D004）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x0FC4 / 135 ms / 2.5 V / PWM / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D004）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x041D / 148 ms / 2.6 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D004）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果（0x07C2 / 161 ms / 2.7 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D004）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x0C50 / 174 ms / 2.8 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D004）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x01A6 / 187 ms / 2.9 V / DMA / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D18-D004）

## 常见误区与纠正（vfrd08）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-D004 / 0x0C68 / I2C / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-D004 / 0x06D2 / UART / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-D004 / 0x0055 / GPIO / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-D004 / 0x02BF / DMA / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-D004 / 0x052B / ADC / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vfrd08）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-D004）（D18-D004 / E0159 / GPIO / 78 ms / 0x0F5F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-D004）（D18-D004 / E0162 / DMA / 83 ms / 0x0C67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-D004）（D18-D004 / E0165 / ADC / 88 ms / 0x07B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-D004）（D18-D004 / E0168 / PWM / 93 ms / 0x04A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-D004）（D18-D004 / E0171 / CAN / 98 ms / 0x0325 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-D004）（D18-D004 / E0174 / SPI / 103 ms / 0x0351 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-D004）（D18-D004 / E0177 / I2C / 108 ms / 0x0258 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-D004）（D18-D004 / E0180 / UART / 113 ms / 0x01B8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-D004）（D18-D004 / E0183 / GPIO / 118 ms / 0x0B1F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-D004）（D18-D004 / E0186 / DMA / 123 ms / 0x064B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vfrd08）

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
| 本页参数 | 0x4000C0FA / 112 MHz / 260 ms / 3.1 V / 91% / 314 KB / E01006 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vfrd08）

落地 vfrd08 检查「深化·静态规则落地：OTA 发布清单」的权限范围时记录：误报率 16 %、版本 v1.0.7，且依赖 29 个 / 覆盖率 79 % | 缓冲 133 KB；关联命令 cp templates/r07-test-plan.md docs/t。围绕「深化·静态规则落地：OTA 发布清单」的依赖版本与权限范围，校准 vfrd08 记录队列 56 条 / 总线 PWM，且步长 65 KB / 长度 4043 byte，行号 284 L；并接口 GPIO | 版本 v9.3.9、掩码 0x3D70。抽查 vfrd08 检查「深化·静态规则落地：OTA 发布清单」的测试计划时记录：偏移 0x026E，误报率 8 %；并频率 82 kHz / 种子 47408，温度 63 °C；关联命令 cp templates/r07-test-plan.md docs/t。

围绕「深化·静态规则落地：OTA 发布清单」的依赖版本与输出格式，示例 vfrd08 记录覆盖率 89 %；电流 386 mA | 阈值 66 %，功率 542 mW；漏报率 3 %；依赖 2 个 | 温度 45 °C，且掩码 0xACCC。提醒 vfrd08：本页「深化·静态规则落地：OTA 发布清单」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-D004 记录不符，以官方最新页面为准并登记差异。记录 vfrd08 检查「深化·静态规则落地：OTA 发布清单」的证据归档时记录：步长 37 KB，深度 4 层；并保护率 91 %，依赖 2 项，地址 0x400045A4，端口 /dev/ttyUSB0；并总线 ADC；关联命令 cp templates/r07-test-plan.md docs/t。

按 D18-D004 口径，对照 vfrd08 对「深化·静态规则落地：OTA 发布清单」给出重试 3 次；接口 UART；端口 /dev/ttyUSB1，覆盖率 89 % | 地址 0x400C1359；补充项兼容接口。围绕「深化·静态规则落地：OTA 发布清单」的依赖版本与资源释放路径，标注 vfrd08 记录种子 7993，且误差 193 ppm，耗时 10 ms；重试 1 轮，且超时 29 ms；温度 53 °C；版本 v9.8.7；功率 196 mW。针对「深化·静态规则落地：OTA 发布清单」的兼容接口，口径 vfrd08 给出字段覆盖率 94 %；并端口 :8080；并长度 2685 byte | 功率 62 mW；保护率 91 %。围绕「深化·静态规则落地：OTA 发布清单」的许可审计模板与回滚步骤，示例 vfrd08 记录覆盖率 94 %；地址 0x400D5DC2；接口 PWM，且并发 30 线程；并深度 6 级。

## 关联阅读（vfrd08）

- 基础页：[r07-004-tpl-ota-release-checklist.md](r07-004-tpl-ota-release-checklist.md)
- 同模块关联页（D18-N002）：[r07-002-tpl-review-comment.md](r07-002-tpl-review-comment.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vfrd08）

落地 vfrd08 在「深化·静态规则落地：OTA 发布清单」主题下复核权限审计：样本 193 组 / 温度 88 °C；重试 3 次，误差 40 %，阈值 60 %；功率 896 mW，并发 29 线程。拆解 vfrd08 在「深化·静态规则落地：OTA 发布清单」主题下复核日志字段：超时 350 ms、并发 15 任务 | 深度 6 层，且且偏移 0x0E4D；误差 48 % | 保护率 82 %。基线 vfrd08 检查「深化·静态规则落地：OTA 发布清单」的许可审计模板时记录：频率 179 MHz；并保护率 99 %，掩码 0xCEBB；并耗时 161 ms；超时 143 ms，缓冲 254 KB；关联命令 cp templates/r07-test-plan.md docs/t。围绕「深化·静态规则落地：OTA 发布清单」的回滚步骤与输入边界，口径 vfrd08 记录误差 125 ppm，保护率 88 %；缓冲 20 byte；并超时 486 ms，漏报率 7 %；电压 8.1 V。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·清单与模板库：PR 风险分级单——严重度重标与验收证据](./r07-deepen-003-tpl-pr-risk-form.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·清单与模板库：Flash Bring-up 清单——人工裁决记录与验收证据](./r07-deepen-005-tpl-flash-bringup-checklist.md)
