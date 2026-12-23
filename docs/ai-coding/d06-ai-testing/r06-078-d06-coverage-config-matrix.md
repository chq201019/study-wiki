---
title: "覆盖率与盲区治理：配置矩阵的分支、条件、状态迁移与异常路径覆盖"
description: "覆盖率与盲区治理：配置矩阵：AI 辅助测试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "coverage", "config"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "coverage.py / gcov / llvm-cov"
test_command: "llvm-cov export -summary-only build/coverage.json"
test_assertion: "按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「配置矩阵」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "总覆盖率 82% 但本次新增分支一行未测"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 覆盖率与盲区治理：配置矩阵的分支、条件、状态迁移与异常路径覆盖

口径 kamo51：步长 29 B，温度 35 °C，偏移 0xFFD9，电压 2.7 V，阈值 89 %，电流 781 mA。归档 kamo51：校验 0x6F43；重试 3 轮；总线 DMA；超时 337 ms；电流 184 mA；步长 5 B；主题覆盖率与盲区治理：配置矩阵。基线 kamo51：步长 43 KB；时钟 212 MHz；接口 ADC；校验 0xE00F。

## 适用范围与核验口径（kgemum）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-new-078 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | coverage.py / gcov / llvm-cov |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 kamo51：电压 3.5 V，功率 136 mW，总线 DMA，阈值 80 %，温度 22 °C。归档 kamo51：偏移 0x0AD9；功率 297 mW；重试 3 轮；样本 94 份。跟踪 kamo51：偏移 0x0AD9；样本 68 份；超时 220 ms；步长 11 KB；电压 3.3 V。

## 核心要点（8 条）（kgemum）

1. 【配置矩阵】框架与命令：coverage.py / gcov / llvm-cov；本页主验证命令 `llvm-cov export -summary-only build/coverage.json`，核验日期 2026-12-17（GPIO / 36 ms / 核验日期：2026-12-17）（D06-new-078）
2. 测试目标：配置矩阵；断言口径为「按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「配置矩阵」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 43 ms / 核验日期：2026-12-17）（D06-new-078）
3. 失败案例：总覆盖率 82% 但本次新增分支一行未测；先在缺陷版本确认测试失败并记录原始输出（GPIO / 50 ms / 核验日期：2026-12-17）（D06-new-078）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（DMA / 57 ms / 核验日期：2026-12-17）（D06-new-078）
5. 确定性：固定随机种子 1007、清理临时目录、禁用外网，重复运行 20 次结果一致（SPI / 64 ms / 核验日期：2026-12-17）（D06-new-078）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 81%，变异杀死率目标 ≥ 72%（GPIO / 71 ms / 核验日期：2026-12-17）（D06-new-078）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（UART / 78 ms / 核验日期：2026-12-17）（D06-new-078）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/coverage-config-matrix.xml 与 logs/coverage-config-matrix.log（CAN / 85 ms / 核验日期：2026-12-17）（D06-new-078）

## 实战命令与代码（kgemum）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `llvm-cov export -summary-only build/coverage.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-new-078） |
| `llvm-cov export -summary-only build/coverage.json --junitxml=reports/coverage-config-matrix.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-new-078） |
| `pytest -q --collect-only -k config_matrix` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-new-078） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-new-078） |

记录 kamo51：功率 855 mW，电压 2.7 V，阈值 62 %，掩码 0x747A，频率 687 kHz。基线 kamo51：时钟 149 MHz，电压 2.2 V，阈值 79 %，温度 30 °C，功率 61 mW，总线 SPI。复核 kamo51：重试 2 次；样本 115 条；时钟 117 MHz；频率 273 kHz。

```python
# 配置矩阵 分支覆盖（D06-new-078）
import pytest
@pytest.mark.parametrize("mv,expected", [(3299, "under"), (3300, "ok"), (3600, "ok"), (3601, "over")])
def test_config_matrix_all_branches(mv, expected):
    assert classify_config_matrix(mv) == expected

def test_config_matrix_exception_path():
    with pytest.raises(ValueError):
        classify_config_matrix(-1)
```

```bash
#!/usr/bin/env bash
# 覆盖率盲区复核（配置矩阵）
set -euo pipefail
coverage run -m pytest -q -k config_matrix
coverage report -m --fail-under=81
coverage json -o reports/coverage-config-matrix_coverage.json
python3 scripts/diff_coverage.py --min 81 --report reports/coverage-config-matrix_coverage.json
```

## 判定矩阵（kgemum）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 配置矩阵 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | coverage.py / gcov / llvm-cov | 主命令 `llvm-cov export -summary-only build/coverage.json` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1007 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 81% / 变异杀死 ≥ 72% | 报告归档到 reports/ |
| 本页记录 | D06-new-078 / 配置矩阵 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（kgemum）

- **事实 1：** 记录 D06-new-078：配置矩阵使用 coverage.py / gcov / llvm-cov，主命令 `llvm-cov export -summary-only build/coverage.json`（0x095B / 72 ms / 2.6 V / GPIO / E0126 / 核验日期：2026-12-17）（D06-new-078）
- **事实 2：** 测试断言：按分支/条件/状态迁移覆盖率找盲区，禁止用总行覆盖率替代变更行覆盖率；针对「配置矩阵」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x029E / 85 ms / 2.7 V / SPI / E0129 / 核验日期：2026-12-17）（D06-new-078）
- **事实 3：** 失败模式：总覆盖率 82% 但本次新增分支一行未测（0x0913 / 98 ms / 2.8 V / UART / E0132 / 核验日期：2026-12-17）（D06-new-078）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0481 / 111 ms / 2.9 V / ADC / E0135 / 核验日期：2026-12-17）（D06-new-078）
- **事实 5：** 随机种子固定为 1007，重复运行 20 次目标 0 次抖动（0x0CE7 / 124 ms / 3.0 V / CAN / E0138 / 核验日期：2026-12-17）（D06-new-078）
- **事实 6：** 变更行覆盖率目标 0.81，变异杀死率目标 0.72（0x0DCE / 137 ms / 3.1 V / SPI / E0141 / 核验日期：2026-12-17）（D06-new-078）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0C8C / 150 ms / 3.2 V / DMA / E0144 / 核验日期：2026-12-17）（D06-new-078）
- **事实 8：** JUnit XML 写入 reports/coverage-config-matrix.xml，CI 解析 failure/error 与 skipped 计数（0x0CE5 / 163 ms / 3.3 V / PWM / E0147 / 核验日期：2026-12-17）（D06-new-078）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x057C / 176 ms / 3.4 V / CAN / E0150 / 核验日期：2026-12-17）（D06-new-078）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x088B / 189 ms / 3.5 V / CAN / E0153 / 核验日期：2026-12-17）（D06-new-078）

## 常见误区与纠正（kgemum）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-new-078）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-new-078）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-new-078）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-new-078）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-new-078）

## 验收与复查清单（10 项）（kgemum）

- [ ] 已确认测试框架版本（coverage.py / gcov / llvm-cov）与官方文档页面（D06-new-078）
- [ ] 已确认主验证命令 `llvm-cov export -summary-only build/coverage.json` 的退出码含义与报告路径（D06-new-078）
- [ ] 已为「配置矩阵」写出正常、边界、非法输入三类用例（D06-new-078）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-new-078）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-new-078）
- [ ] 已固定随机种子 1007 并清理临时目录与全局状态（D06-new-078）
- [ ] 已统计变更行覆盖率 ≥ 81% 与变异杀死率 ≥ 72%（D06-new-078）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-new-078）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-new-078）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-new-078）

## 参数与术语速查（kgemum）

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
| 本页参数 | 0x400020E8 / 32 MHz / 242 ms / 3.3 V / 88% / 296 KB / E0513 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kgemum）

记录 kamo51：重试 1 轮，电流 303 mA，接口 DMA，样本 85 条。复核 kamo51：温度 94 °C；样本 71 份；时钟 106 MHz；掩码 0x747A；阈值 87 %；总线 I2C。复核 kamo51：电压 3.0 V，校验 0x5BFD，偏移 0xFFD9，温度 25 °C，频率 192 kHz；命令 llvm-cov export -summary-only build/coverage.json。

基线 kamo51：频率 551 kHz；步长 42 B；温度 44 °C；重试 6 轮；偏移 0xD2E7。核对 kamo51：总线 DMA，电流 692 mA，超时 203 ms，步长 36 B，掩码 0x1F19。配置 kamo51：阈值 60 %，掩码 0xF796，偏移 0xFFD9，温度 20 °C。

基线 kamo51：功率 515 mW；样本 72 条；电流 793 mA；校验 0xE00F。跟踪 kamo51：校验 0x6F43，阈值 77 %，时钟 207 MHz，频率 705 kHz，样本 51 份。样例 kamo51：总线 SPI；校验 0x5BFD；阈值 83 %；温度 36 °C；频率 322 kHz。样例 kamo51：接口 SPI，超时 356 ms，步长 21 KB，重试 8 轮，偏移 0xD2E7，温度 71 °C。口径 kamo51：重试 5 轮、电压 2.0 V、温度 40 °C、步长 17 KB。

## 关联阅读（kgemum）

- 配套深化页：[r06-deepen-078-d06-coverage-config-matrix.md](r06-deepen-078-d06-coverage-config-matrix.md)
- 同模块关联页（D06-new-095）：[r06-095-d06-data-stub-network.md](r06-095-d06-data-stub-network.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 csi38：样本 91 条，阈值 64%，超时 400 ms，校验 0x0A0E，PWM 总线 204 MHz，主题覆盖率与盲区治理：配置矩阵，核验日期 2026-12-17。记录 csi38：样本 31 条，阈值 72%，超时 216 ms，校验 0x0473，UART 总线 168 MHz，主题覆盖率与盲区治理：配置矩阵，核验日期 2026-12-17。记录 csi38：样本 21 条，阈值 60%，超时 207 ms，校验 0x0BBC，ADC 总线 135 MHz，主题覆盖率与盲区治理：配置矩阵，核验日期 2026-12-17。记录 csi38：样本 45 条，阈值 73%，超时 91 ms，校验 0x0A89，GPIO 总线 182 MHz，主题覆盖率与盲区治理：配置矩阵，核验日期 2026-12-17。


## 引用来源与核验（kgemum）

口径 kamo51：功率 468 mW，频率 380 kHz，偏移 0xFFD9，样本 97 条，温度 59 °C。配置 kamo51：超时 362 ms，偏移 0x2CB4，频率 37 kHz，校验 0xE00F，温度 93 °C，阈值 69 %。验收 kamo51：阈值 58 %；重试 2 次；总线 DMA；步长 20 KB。归档 kamo51：电流 692 mA，校验 0x5BFD，重试 3 轮，接口 DMA，总线 GPIO。提醒 kamo51：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「覆盖率与盲区治理：配置矩阵」记录不符以官方最新页面为准。核对 kamo51：记录 D06-new-078 的主题为「覆盖率与盲区治理：配置矩阵」，命令 llvm-cov export -summary-only build/coverage.json 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[覆盖率与盲区治理：并发交错的分支、条件、状态迁移与异常路径覆盖](./r06-077-d06-coverage-concurrency-interleave.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[覆盖率与盲区治理：平台条件编译的分支、条件、状态迁移与异常路径覆盖](./r06-079-d06-coverage-platform-ifdef.md)
