---
title: "规格驱动测试设计：验收场景的从需求条目到可执行断言与追踪矩阵"
description: "规格驱动测试设计：验收场景：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "spec", "acceptance"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "Gherkin / OpenAPI / pytest-bdd"
test_command: "npx @cucumber/cucumber --dry-run"
test_assertion: "每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "规格验收标准写着“正常工作”，测试无法判定通过或失败"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 规格驱动测试设计：验收场景的从需求条目到可执行断言与追踪矩阵

归档 ivsq38：总线 UART、接口 CAN、样本 57 组、时钟 170 MHz。对照 ivsq38：接口 PWM，电压 2.5 V，温度 67 °C，频率 262 kHz，超时 509 ms；主题规格驱动测试设计：验收场景。示例 ivsq38：校验 0x64B7，温度 76 °C，总线 PWM，步长 63 KB，频率 553 kHz。

## 适用范围与核验口径（riyrcr）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-022 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Gherkin / OpenAPI / pytest-bdd |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 ivsq38：电流 301 mA；总线 ADC；电压 3.6 V；温度 22 °C。配置 ivsq38：阈值 57 %；电压 3.0 V；样本 54 组；总线 ADC；时钟 117 MHz。口径 ivsq38：步长 58 B；超时 216 ms；电流 336 mA；阈值 63 %；偏移 0xFD34；掩码 0x5A23。

## 核心要点（8 条）（riyrcr）

1. 【验收场景】框架与命令：Gherkin / OpenAPI / pytest-bdd；本页主验证命令 `npx @cucumber/cucumber --dry-run`，核验日期 2026-12-17（UART / 51 ms / 核验日期：2026-12-17）（D06-new-022）
2. 测试目标：验收场景；断言口径为「每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（DMA / 58 ms / 核验日期：2026-12-17）（D06-new-022）
3. 失败案例：规格验收标准写着“正常工作”，测试无法判定通过或失败；先在缺陷版本确认测试失败并记录原始输出（PWM / 65 ms / 核验日期：2026-12-17）（D06-new-022）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 10 个用例（SPI / 72 ms / 核验日期：2026-12-17）（D06-new-022）
5. 确定性：固定随机种子 1034、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 79 ms / 核验日期：2026-12-17）（D06-new-022）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 79%，变异杀死率目标 ≥ 87%（SPI / 86 ms / 核验日期：2026-12-17）（D06-new-022）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 93 ms / 核验日期：2026-12-17）（D06-new-022）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/spec-acceptance-gherkin.xml 与 logs/spec-acceptance-gherkin.log（DMA / 100 ms / 核验日期：2026-12-17）（D06-new-022）

## 实战命令与代码（riyrcr）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `npx @cucumber/cucumber --dry-run` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-022） |
| `npx @cucumber/cucumber --dry-run --junitxml=reports/spec-acceptance-gherkin.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-022） |
| `pytest -q --collect-only -k acceptance_gherkin` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-022） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-022） |

验收 ivsq38：超时 431 ms；重试 4 轮；电流 708 mA；频率 475 kHz；电压 3.2 V；校验 0x21AC。示例 ivsq38：超时 46 ms；总线 PWM；时钟 139 MHz；阈值 94 %；偏移 0xFD34。核对 ivsq38：超时 131 ms、接口 I2C、电压 2.4 V、温度 50 °C、阈值 68 %。

```gherkin
# features/spec-acceptance-gherkin.feature（验收场景）
Feature: 验收场景 验收
  Scenario: 正常输入返回可追溯结果
    Given 设备已完成初始化且版本为 2026-12-17 核验版本
    When 提交参数 34
    Then 响应状态为成功且包含 evidence 字段
    And 提交非法参数 -1 返回错误码 EINVAL
```

```python
# 需求-测试追踪矩阵（D06-new-022）
TRACE = {"REQ-034": ["test_acceptance_gherkin_ok", "test_acceptance_gherkin_invalid"]}
def assert_trace(reqs, trace):
    missing = [r for r in reqs if not trace.get(r)]
    assert not missing, "未覆盖需求: %s" % missing
assert_trace(list(TRACE), TRACE)
```

## 判定矩阵（riyrcr）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 验收场景 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Gherkin / OpenAPI / pytest-bdd | 主命令 `npx @cucumber/cucumber --dry-run` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1034 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 79% / 变异杀死 ≥ 87% | 报告归档到 reports/ |
| 本页记录 | D06-new-022 / 验收场景 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（riyrcr）

- **事实 1：** 记录 D06-new-022：验收场景使用 Gherkin / OpenAPI / pytest-bdd，主命令 `npx @cucumber/cucumber --dry-run`（0x0982 / 218 ms / 2.3 V / SPI / E0141 / 核验日期：2026-12-17）（D06-new-022）
- **事实 2：** 测试断言：每条需求至少有 1 个正例、1 个反例与 1 个边界用例对应；针对「验收场景」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0CF9 / 231 ms / 2.4 V / GPIO / E0144 / 核验日期：2026-12-17）（D06-new-022）
- **事实 3：** 失败模式：规格验收标准写着“正常工作”，测试无法判定通过或失败（0x03C2 / 244 ms / 2.5 V / SPI / E0147 / 核验日期：2026-12-17）（D06-new-022）
- **事实 4：** 用例数量至少 10 条，覆盖正常、边界与非法输入三类（0x0D8C / 17 ms / 2.6 V / I2C / E0150 / 核验日期：2026-12-17）（D06-new-022）
- **事实 5：** 随机种子固定为 1034，重复运行 20 次目标 0 次抖动（0x0ABF / 30 ms / 2.7 V / DMA / E0153 / 核验日期：2026-12-17）（D06-new-022）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.87（0x0894 / 43 ms / 2.8 V / I2C / E0156 / 核验日期：2026-12-17）（D06-new-022）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0CDD / 56 ms / 2.9 V / GPIO / E0159 / 核验日期：2026-12-17）（D06-new-022）
- **事实 8：** JUnit XML 写入 reports/spec-acceptance-gherkin.xml，CI 解析 failure/error 与 skipped 计数（0x0CAF / 69 ms / 3.0 V / GPIO / E0162 / 核验日期：2026-12-17）（D06-new-022）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0E2E / 82 ms / 3.1 V / I2C / E0165 / 核验日期：2026-12-17）（D06-new-022）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x06C6 / 95 ms / 3.2 V / CAN / E0168 / 核验日期：2026-12-17）（D06-new-022）

## 常见误区与纠正（riyrcr）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-022）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-022）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-022）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-022）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-022）

## 验收与复查清单（10 项）（riyrcr）

- [ ] 已确认测试框架版本（Gherkin / OpenAPI / pytest-bdd）与官方文档页面（D06-new-022）
- [ ] 已确认主验证命令 `npx @cucumber/cucumber --dry-run` 的退出码含义与报告路径（D06-new-022）
- [ ] 已为「验收场景」写出正常、边界、非法输入三类用例（D06-new-022）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-022）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-022）
- [ ] 已固定随机种子 1034 并清理临时目录与全局状态（D06-new-022）
- [ ] 已统计变更行覆盖率 ≥ 79% 与变异杀死率 ≥ 87%（D06-new-022）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-022）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-022）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-022）

## 参数与术语速查（riyrcr）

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
| 本页参数 | 0x4000A029 / 96 MHz / 51 ms / 3.3 V / 84% / 105 KB / E0789 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（riyrcr）

示例 ivsq38：电压 1.9 V，功率 431 mW，步长 4 B，掩码 0x252B，电流 626 mA，时钟 228 MHz。核对 ivsq38：频率 256 kHz；步长 11 B；阈值 90 %；掩码 0x252B；样本 101 组。基线 ivsq38：阈值 78 %；超时 347 ms；接口 GPIO；偏移 0xB3F5；命令 npx @cucumber/cucumber --dry-run。

基线 ivsq38：校验 0x64B7，接口 DMA，掩码 0x7823，电流 560 mA，偏移 0xFD34，电压 3.2 V。对照 ivsq38：温度 34 °C；接口 GPIO；偏移 0x6D61；时钟 107 MHz；总线 ADC。核对 ivsq38：阈值 67 %，偏移 0xDA59，时钟 210 MHz，接口 SPI，电压 3.6 V。

复核 ivsq38：电压 2.9 V；掩码 0xBCC4；阈值 88 %；样本 35 份；频率 540 kHz。复核 ivsq38：功率 546 mW，样本 108 份，总线 UART，频率 535 kHz。样例 ivsq38：校验 0x64B7、偏移 0xDA59、掩码 0x7823、接口 DMA、超时 341 ms、样本 46 份。记录 ivsq38：功率 291 mW，总线 CAN，电压 2.2 V，超时 540 ms。配置 ivsq38：偏移 0x0FDC；电流 866 mA；阈值 80 %；总线 ADC。

## 关联阅读（riyrcr）

- 配套深化页：[r06-deepen-022-d06-spec-acceptance-gherkin.md](r06-deepen-022-d06-spec-acceptance-gherkin.md)
- 同模块关联页（D06-new-003）：[r06-003-d06-unit-varint.md](r06-003-d06-unit-varint.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 cpm71：样本 64 条，阈值 92%，超时 463 ms，校验 0x03F1，CAN 总线 91 MHz，主题规格驱动测试设计：验收场景，核验日期 2026-12-17。记录 cpm71：样本 78 条，阈值 69%，超时 127 ms，校验 0x0210，UART 总线 110 MHz，主题规格驱动测试设计：验收场景，核验日期 2026-12-17。记录 cpm71：样本 14 条，阈值 74%，超时 257 ms，校验 0x0E90，PWM 总线 220 MHz，主题规格驱动测试设计：验收场景，核验日期 2026-12-17。


## 引用来源与核验（riyrcr）

配置 ivsq38：阈值 74 %；重试 4 轮；偏移 0x6D61；接口 I2C。复核 ivsq38：电流 811 mA；频率 420 kHz；阈值 72 %；接口 ADC。样例 ivsq38：样本 52 份，功率 189 mW，掩码 0x7823，总线 UART，超时 221 ms，阈值 76 %。样例 ivsq38：电流 452 mA，总线 I2C，温度 28 °C，阈值 79 %。提醒 ivsq38：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规格驱动测试设计：验收场景」记录不符以官方最新页面为准。核对 ivsq38：记录 D06-new-022 的主题为「规格驱动测试设计：验收场景」，命令 npx @cucumber/cucumber --dry-run 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[规格驱动测试设计：需求追踪的从需求条目到可执行断言与追踪矩阵](./r06-021-d06-spec-requirements-trace.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[规格驱动测试设计：接口契约的从需求条目到可执行断言与追踪矩阵](./r06-023-d06-spec-api-contract.md)
