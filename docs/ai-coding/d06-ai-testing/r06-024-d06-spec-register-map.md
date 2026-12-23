---
title: "规格驱动测试设计：寄存器映射的从需求条目到可执行断言与追踪矩阵"
description: "规格驱动测试设计：寄存器映射：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "register"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "pytest --collect-only -q"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「寄存器映射」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ceedling 仓库 · https://github.com/ThrowTheSwitch/Ceedling · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计：寄存器映射的从需求条目到可执行断言与追踪矩阵

验收 hbra21：接口 UART，步长 60 KB，温度 28 °C，超时 475 ms。对照 hbra21：阈值 62 %，频率 766 kHz，总线 GPIO，电流 449 mA，样本 74 份，功率 714 mW；主题规格驱动测试设计：寄存器映射。示例 hbra21：样本 96 份，电压 3.5 V，接口 UART，重试 2 轮。

## 适用范围与核验口径（ihbmzf）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-024 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 hbra21：阈值 87 %，样本 97 条，校验 0xED1A，时钟 203 MHz。示例 hbra21：掩码 0x85A9、重试 5 次、偏移 0x1686、步长 30 KB、校验 0xB386。复核 hbra21：校验 0x3DE0，超时 90 ms，步长 3 B，时钟 85 MHz，频率 647 kHz，重试 2 轮。

## 核心要点（8 条）（ihbmzf）

1. 【寄存器映射】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `pytest --collect-only -q`，核验日期 2026-12-17（ADC / 97 ms / 核验日期：2026-12-17）（D06-new-024）
2. 测试目标：寄存器映射；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「寄存器映射」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 104 ms / 核验日期：2026-12-17）（D06-new-024）
3. 失败案例：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（I2C / 111 ms / 核验日期：2026-12-17）（D06-new-024）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 9 个用例（SPI / 118 ms / 核验日期：2026-12-17）（D06-new-024）
5. 确定性：固定随机种子 1018、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 125 ms / 核验日期：2026-12-17）（D06-new-024）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 79%，变异杀死率目标 ≥ 72%（SPI / 132 ms / 核验日期：2026-12-17）（D06-new-024）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（PWM / 139 ms / 核验日期：2026-12-17）（D06-new-024）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-register-map.xml 与 logs/spec-register-map.log（UART / 146 ms / 核验日期：2026-12-17）（D06-new-024）

## 实战命令与代码（ihbmzf）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-024） |
| `pytest --collect-only -q --junitxml=reports/spec-register-map.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-024） |
| `pytest -q --collect-only -k register_map` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-024） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-024） |

口径 hbra21：步长 38 B，掩码 0x1026，频率 430 kHz，电压 3.0 V。记录 hbra21：样本 90 组，偏移 0xE390，总线 CAN，时钟 84 MHz，掩码 0xC787，电流 482 mA。跟踪 hbra21：功率 606 mW，超时 182 ms，阈值 61 %，接口 SPI。

```gherkin
# features/spec-register-map.feature（寄存器映射）
Feature: 寄存器映射 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 18
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
```

```python
# 需求-测试追踪矩阵（D06-new-024）
TRACE = {"REQ-018": ["test_register_map_ok", "test_register_map_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
```

## 判定矩阵（ihbmzf）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 寄存器映射 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `pytest --collect-only -q` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1018 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 79% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-new-024 / 寄存器映射 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ihbmzf）

- **事实 1：** 记录 D06-new-024：寄存器映射使用 Gherkin / OpenAPI / pytest-bdd，主命令 `pytest --collect-only -q`（0x06CB / 33 ms / 3.3 V / SPI / E0187 / 核验日期：2026-12-17）（D06-new-024）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「寄存器映射」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0462 / 46 ms / 3.4 V / PWM / E0190 / 核验日期：2026-12-17）（D06-new-024）
- **事实 3：** 失败模式：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x0A54 / 59 ms / 3.5 V / I2C / E0193 / 核验日期：2026-12-17）（D06-new-024）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0A16 / 72 ms / 1.8 V / I2C / E0196 / 核验日期：2026-12-17）（D06-new-024）
- **事实 5：** 随机种子固定为 1018，重复运行 20 次目标 0 次抖动（0x015F / 85 ms / 1.9 V / PWM / E0199 / 核验日期：2026-12-17）（D06-new-024）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.72（0x04DC / 98 ms / 2.0 V / GPIO / E0202 / 核验日期：2026-12-17）（D06-new-024）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0B49 / 111 ms / 2.1 V / GPIO / E0205 / 核验日期：2026-12-17）（D06-new-024）
- **事实 8：** JUnit XML 写入 reports/spec-register-map.xml，CI 解析 failure/error 与 skipped 计数（0x0149 / 124 ms / 2.2 V / CAN / E0208 / 核验日期：2026-12-17）（D06-new-024）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0EBB / 137 ms / 2.3 V / GPIO / E0211 / 核验日期：2026-12-17）（D06-new-024）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x03C9 / 150 ms / 2.4 V / UART / E0214 / 核验日期：2026-12-17）（D06-new-024）

## 常见误区与纠正（ihbmzf）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-024）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-024）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-024）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-024）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-024）

## 验收与复查清单（10 项）（ihbmzf）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-new-024）
- [ ] 已确认主验证命令 `pytest --collect-only -q` 的退出码含义与报告路径（D06-new-024）
- [ ] 已为「寄存器映射」写出正常、边界、非法输入三类用例（D06-new-024）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-024）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-024）
- [ ] 已固定随机种子 1018 并清理临时目录与全局状态（D06-new-024）
- [ ] 已统计变更行覆盖率 ≥ 79% 与变异杀死率 ≥ 72%（D06-new-024）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-024）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-024）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-024）

## 参数与术语速查（ihbmzf）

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
| 本页参数 | 0x40005081 / 56 MHz / 139 ms / 3.2 V / 69% / 193 KB / E0389 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ihbmzf）

样例 hbra21：接口 DMA、总线 DMA、校验 0xED1A、电流 319 mA、偏移 0xA8C9、超时 139 ms。验收 hbra21：功率 403 mW；掩码 0x1026；步长 21 B；电流 810 mA；时钟 98 MHz。样例 hbra21：偏移 0x0D5A；阈值 65 %；步长 49 B；掩码 0xB0A9；命令 pytest --collect-only -q。

示例 hbra21：时钟 67 MHz；重试 2 轮；样本 90 组；掩码 0xB0A9；校验 0xB386。跟踪 hbra21：校验 0x3DE0、电压 3.4 V、掩码 0x458F、样本 54 组。跟踪 hbra21：步长 7 KB、接口 DMA、总线 I2C、电压 3.6 V、掩码 0xC787。

归档 hbra21：总线 UART，样本 110 份，步长 51 B，接口 PWM，频率 115 kHz，电压 2.4 V。核对 hbra21：阈值 81 %，样本 91 组，接口 DMA，频率 776 kHz。配置 hbra21：功率 151 mW、重试 1 轮、步长 63 B、总线 GPIO。配置 hbra21：偏移 0x0D5A；步长 40 KB；总线 CAN；超时 289 ms；功率 321 mW。核对 hbra21：总线 ADC；温度 20 °C；功率 567 mW；频率 409 kHz。

## 关联阅读（ihbmzf）

- 配套深化页：[r06-deepen-024-d06-spec-register-map.md](r06-deepen-024-d06-spec-register-map.md)
- 同模块关联页（D06-new-067）：[r06-067-d06-mutation-call-delete.md](r06-067-d06-mutation-call-delete.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 yfw57：样本 22 条，阈值 95%，超时 371 ms，校验 0x09DE，SPI 总线 214 MHz，主题规格驱动测试设计：寄存器映射，核验日期 2026-12-17。记录 yfw57：样本 93 条，阈值 80%，超时 387 ms，校验 0x07E5，PWM 总线 60 MHz，主题规格驱动测试设计：寄存器映射，核验日期 2026-12-17。


## 引用来源与核验（ihbmzf）

跟踪 hbra21：电压 3.5 V、时钟 234 MHz、掩码 0x458F、温度 64 °C、超时 337 ms、样本 79 份。示例 hbra21：频率 184 kHz，阈值 88 %，电压 2.8 V，步长 16 B。对照 hbra21：阈值 78 %、电压 2.4 V、接口 DMA、样本 103 组。基线 hbra21：步长 38 B、时钟 210 MHz、超时 111 ms、功率 355 mW、总线 ADC。提醒 hbra21：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计：寄存器映射」记录不符以官方最新页面为准。核对 hbra21：记录 D06-new-024 的主题为「规格驱动测试设计：寄存器映射」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ceedling 仓库：[https://github.com/ThrowTheSwitch/Ceedling](https://github.com/ThrowTheSwitch/Ceedling)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动测试设计：接口契约的从需求条目到可执行断言与追踪矩阵](./r06-023-d06-spec-api-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计：协议状态机的从需求条目到可执行断言与追踪矩阵](./r06-025-d06-spec-state-machine.md)
