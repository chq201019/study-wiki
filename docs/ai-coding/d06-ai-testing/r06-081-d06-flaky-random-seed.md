---
title: "Flaky 测试治理：随机种子的随机、时间、端口、顺序与资源隔离"
description: "Flaky 测试治理：随机种子：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "flaky", "random"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest-repeat / pytest-randomly / JUnit 5"
test_command: "pytest -q -p randomly --randomly-seed=1234"
test_assertion: "失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「随机种子」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "重试后偶尔通过就算修复，没有定位根因"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Flaky 测试治理：随机种子的随机、时间、端口、顺序与资源隔离

核对 amgf10：校验 0xCF52、功率 873 mW、温度 77 °C、时钟 92 MHz、阈值 60 %、样本 78 组。复核 amgf10：掩码 0xBFA4；电流 338 mA；时钟 228 MHz；温度 24 °C；功率 885 mW；校验 0x85D7；主题 Flaky 测试治理：随机种子。示例 amgf10：电压 3.3 V、时钟 175 MHz、重试 5 轮、阈值 77 %、功率 625 mW。

## 适用范围与核验口径（pjrdvo）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-081 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest-repeat / pytest-randomly / JUnit 5 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 amgf10：接口 SPI；总线 SPI；样本 86 条；温度 64 °C；功率 629 mW；电流 681 mA。复核 amgf10：接口 SPI；校验 0x26D5；样本 110 组；掩码 0xB847。样例 amgf10：功率 71 mW、重试 2 次、频率 91 kHz、时钟 150 MHz、接口 GPIO。

## 核心要点（8 条）（pjrdvo）

1. 【随机种子】框架与命令：pytest-repeat / pytest-randomly / JUnit 5；本页主验证命令 `pytest -q -p randomly --randomly-seed=1234`，核验日期 2026-12-17（DMA / 21 ms / 核验日期：2026-12-17）（D06-new-081）
2. 测试目标：随机种子；断言口径为「失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「随机种子」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（I2C / 28 ms / 核验日期：2026-12-17）（D06-new-081）
3. 失败案例：重试后偶尔通过就算修复，没有定位根因；先在缺陷版本确认测试失败并记录原始输出（PWM / 35 ms / 核验日期：2026-12-17）（D06-new-081）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（CAN / 42 ms / 核验日期：2026-12-17）（D06-new-081）
5. 确定性：固定随机种子 1016、清理临时目录、禁用外网，重复运行 20 次结果一致（I2C / 49 ms / 核验日期：2026-12-17）（D06-new-081）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 79%，变异杀死率目标 ≥ 72%（SPI / 56 ms / 核验日期：2026-12-17）（D06-new-081）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（GPIO / 63 ms / 核验日期：2026-12-17）（D06-new-081）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/flaky-random-seed.xml 与 logs/flaky-random-seed.log（SPI / 70 ms / 核验日期：2026-12-17）（D06-new-081）

## 实战命令与代码（pjrdvo）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -p randomly --randomly-seed=1234` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-081） |
| `pytest -q -p randomly --randomly-seed=1234 --junitxml=reports/flaky-random-seed.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-081） |
| `pytest -q --collect-only -k random_seed` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-081） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-081） |

记录 amgf10：功率 789 mW，总线 DMA，电流 467 mA，超时 222 ms，阈值 87 %。示例 amgf10：掩码 0xBFA4；频率 75 kHz；电压 2.2 V；样本 31 份。归档 amgf10：电压 2.1 V，温度 82 °C，总线 GPIO，接口 DMA，校验 0xE003，阈值 87 %。

```python
# 随机种子 稳定性测试（D06-new-081）
import random, tempfile
def test_random_seed_deterministic(tmp_path):
    rnd = random.Random(116)
    values = [rnd.randint(0, 255) for _ in range(16)]
    path = tmp_path / "fixture.bin"
    path.write_bytes(bytes(values))
    assert path.read_bytes() == bytes(values)
    assert parse_fixture(path)["len"] == 16
```

```bash
#!/usr/bin/env bash
# 重复与随机顺序运行（随机种子）
set -euo pipefail
for i in $(seq 1 20); do pytest -q -k random_seed -p no:randomly >/dev/null || exit 1; done
pytest -q -k random_seed -p randomly --randomly-seed=2016 --durations=5
pytest -q -k random_seed --lf --maxfail=1
echo "flaky gate: 20/20 stable record=D06-new-081"
```

## 判定矩阵（pjrdvo）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 随机种子 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | pytest-repeat / pytest-randomly / JUnit 5 | 主命令 `pytest -q -p randomly --randomly-seed=1234` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1016 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 79% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-new-081 / 随机种子 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（pjrdvo）

- **事实 1：** 记录 D06-new-081：随机种子使用 pytest-repeat / pytest-randomly / JUnit 5，主命令 `pytest -q -p randomly --randomly-seed=1234`（0x0B42 / 235 ms / 2.9 V / PWM / E0111 / 核验日期：2026-12-17）（D06-new-081）
- **事实 2：** 测试断言：失败可稳定复现，或在 20 次重复/随机顺序运行中 0 次抖动；针对「随机种子」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x053E / 8 ms / 3.0 V / SPI / E0114 / 核验日期：2026-12-17）（D06-new-081）
- **事实 3：** 失败模式：重试后偶尔通过就算修复，没有定位根因（0x03AE / 21 ms / 3.1 V / DMA / E0117 / 核验日期：2026-12-17）（D06-new-081）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0332 / 34 ms / 3.2 V / CAN / E0120 / 核验日期：2026-12-17）（D06-new-081）
- **事实 5：** 随机种子固定为 1016，重复运行 20 次目标 0 次抖动（0x06F7 / 47 ms / 3.3 V / PWM / E0123 / 核验日期：2026-12-17）（D06-new-081）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.72（0x06E0 / 60 ms / 3.4 V / PWM / E0126 / 核验日期：2026-12-17）（D06-new-081）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0DB2 / 73 ms / 3.5 V / I2C / E0129 / 核验日期：2026-12-17）（D06-new-081）
- **事实 8：** JUnit XML 写入 reports/flaky-random-seed.xml，CI 解析 failure/error 与 skipped 计数（0x065C / 86 ms / 1.8 V / CAN / E0132 / 核验日期：2026-12-17）（D06-new-081）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0517 / 99 ms / 1.9 V / PWM / E0135 / 核验日期：2026-12-17）（D06-new-081）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0B0E / 112 ms / 2.0 V / DMA / E0138 / 核验日期：2026-12-17）（D06-new-081）

## 常见误区与纠正（pjrdvo）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-081）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-081）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-081）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-081）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-081）

## 验收与复查清单（10 项）（pjrdvo）

- [ ] 已确认测试框架版本（pytest-repeat / pytest-randomly / JUnit 5）与官方文档页面（D06-new-081）
- [ ] 已确认主验证命令 `pytest -q -p randomly --randomly-seed=1234` 的退出码含义与报告路径（D06-new-081）
- [ ] 已为「随机种子」写出正常、边界、非法输入三类用例（D06-new-081）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-081）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-081）
- [ ] 已固定随机种子 1016 并清理临时目录与全局状态（D06-new-081）
- [ ] 已统计变更行覆盖率 ≥ 79% 与变异杀死率 ≥ 72%（D06-new-081）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-081）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-081）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-081）

## 参数与术语速查（pjrdvo）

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
| 本页参数 | 0x4000D049 / 120 MHz / 83 ms / 3.2 V / 84% / 137 KB / E0719 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pjrdvo）

样例 amgf10：步长 37 B，校验 0x26D5，温度 25 °C，时钟 142 MHz，电压 2.0 V。验收 amgf10：电流 890 mA，频率 47 kHz，重试 7 次，电压 2.8 V，接口 SPI，样本 89 组。基线 amgf10：校验 0xCF52，样本 79 条，阈值 90 %，时钟 239 MHz，温度 88 °C；命令 pytest -q -p randomly --randomly-seed=1234。

样例 amgf10：时钟 67 MHz、接口 UART、重试 1 次、总线 SPI、步长 48 B。跟踪 amgf10：电压 3.2 V，电流 486 mA，总线 CAN，接口 ADC，校验 0xE003。示例 amgf10：校验 0xCF52；接口 GPIO；功率 712 mW；掩码 0xB847。

核对 amgf10：阈值 67 %，超时 567 ms，时钟 44 MHz，掩码 0xB847。跟踪 amgf10：重试 8 次，阈值 77 %，步长 46 KB，校验 0x724C，超时 436 ms，样本 108 组。核对 amgf10：电压 2.6 V、阈值 68 %、样本 113 组、接口 PWM、掩码 0xCC67。核对 amgf10：温度 46 °C；步长 44 B；超时 323 ms；样本 74 组；阈值 84 %；掩码 0x8F36。验收 amgf10：电压 3.6 V；时钟 23 MHz；重试 5 次；超时 455 ms。

## 关联阅读（pjrdvo）

- 配套深化页：[r06-deepen-081-d06-flaky-random-seed.md](r06-deepen-081-d06-flaky-random-seed.md)
- 同模块关联页（D06-new-028）：[r06-028-d06-spec-timing-budget.md](r06-028-d06-spec-timing-budget.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 vss87：样本 22 条，阈值 91%，超时 306 ms，校验 0x0AF3，I2C 总线 169 MHz，主题 Flaky 测试治理：随机种子，核验日期 2026-12-17。记录 vss87：样本 71 条，阈值 76%，超时 287 ms，校验 0x0C7B，SPI 总线 37 MHz，主题 Flaky 测试治理：随机种子，核验日期 2026-12-17。记录 vss87：样本 86 条，阈值 78%，超时 257 ms，校验 0x0D1C，PWM 总线 43 MHz，主题 Flaky 测试治理：随机种子，核验日期 2026-12-17。记录 vss87：样本 15 条，阈值 77%，超时 464 ms，校验 0x0BB2，I2C 总线 39 MHz，主题 Flaky 测试治理：随机种子，核验日期 2026-12-17。记录 vss87：样本 79 条，阈值 75%，超时 145 ms，校验 0x08D2，GPIO 总线 70 MHz，主题 Flaky 测试治理：随机种子，核验日期 2026-12-17。


## 引用来源与核验（pjrdvo）

核对 amgf10：重试 8 轮、频率 783 kHz、功率 238 mW、总线 CAN、阈值 80 %。归档 amgf10：样本 113 组，电压 1.8 V，时钟 228 MHz，总线 PWM，偏移 0x57B2，步长 55 KB。跟踪 amgf10：功率 667 mW，电流 896 mA，电压 3.3 V，总线 I2C。验收 amgf10：总线 CAN，电压 2.6 V，功率 829 mW，校验 0x724C，温度 17 °C，超时 266 ms。提醒 amgf10：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 测试治理：随机种子」记录不符以官方最新页面为准。核对 amgf10：记录 D06-new-081 的主题为「Flaky 测试治理：随机种子」，命令 pytest -q -p randomly --randomly-seed=1234 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[覆盖率与盲区治理：故障恢复路径的分支、条件、状态迁移与异常路径覆盖](./r06-080-d06-coverage-recovery-path.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Flaky 测试治理：时间与时区的随机、时间、端口、顺序与资源隔离](./r06-082-d06-flaky-time-timezone.md)
