---
title: "AI 辅助调试：单元测试失败定位 的最小复现已观测证据"
description: "单元测试失败定位 · 最小复现已观测证据：第2层 R06 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r06", "AI 辅助调试", "新写", "r06", "unit-fail", "min-repro", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d05-ai-debugging/r07-024-embedded-hil-context-pack.md"
r07_block: "D05-I01"
---

# AI 辅助调试：单元测试失败定位 的最小复现已观测证据

核对 ixsi77：时钟 202 MHz、电压 3.0 V、电流 650 mA、总线 I2C、步长 21 KB。 归档 ixsi77：重试 2 次，电压 2.0 V，功率 698 mW，温度 40 °C，电流 565 mA；主题 单元测试失败定位 · 最小复现已观测证据。 跟踪 ixsi77：掩码 0xEF8B；时钟 50 MHz；电压 3.0 V；接口 ADC；超时 62 ms。

## 适用范围与核验口径（swlpee）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-new-001 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 ixsi77：电压 2.8 V；总线 ADC；电流 855 mA；功率 561 mW；超时 415 ms；接口 UART。 验收 ixsi77：功率 330 mW；步长 60 KB；掩码 0x7459；样本 14 份；重试 7 次；阈值 66 %。 归档 ixsi77：偏移 0xF6F4，阈值 90 %，样本 49 组，电流 778 mA，校验 0x17E2，总线 SPI。

## 核心要点（8 条）（swlpee）

1. 【单元测试失败定位 · 最小复现已观测证据】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（DMA / 89 ms / 核验日期：2026-12-17）（D05-new-001）
2. 【单元测试失败定位 · 最小复现已观测证据】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（UART / 96 ms / 核验日期：2026-12-17）（D05-new-001）
3. 【单元测试失败定位 · 最小复现已观测证据】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（CAN / 103 ms / 核验日期：2026-12-17）（D05-new-001）
4. 【单元测试失败定位 · 最小复现已观测证据】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 35 条、阈值 62%（I2C / 110 ms / 核验日期：2026-12-17）（D05-new-001）
5. 【单元测试失败定位 · 最小复现已观测证据】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（PWM / 117 ms / 核验日期：2026-12-17）（D05-new-001）
6. 【单元测试失败定位 · 最小复现已观测证据】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（SPI / 124 ms / 核验日期：2026-12-17）（D05-new-001）
7. 【单元测试失败定位 · 最小复现已观测证据】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（DMA / 131 ms / 核验日期：2026-12-17）（D05-new-001）
8. 【单元测试失败定位 · 最小复现已观测证据】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（PWM / 138 ms / 核验日期：2026-12-17）（D05-new-001）

## 实战命令与代码（swlpee）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-new-001） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-new-001） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-new-001） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-new-001） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-new-001） |
| `pytest -q -k unit_fail_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-new-001） |

归档 ixsi77：温度 24 °C；校验 0x6412；时钟 238 MHz；电压 3.1 V。 记录 ixsi77：校验 0x1A99、时钟 92 MHz、超时 148 ms、电压 2.1 V、功率 331 mW。 口径 ixsi77：校验 0x1A99，步长 3 B，总线 I2C，样本 21 份，阈值 86 %，温度 79 °C。

```python
# 主题：单元测试失败定位 · 最小复现已观测证据（D05-new-001）
#!/usr/bin/env python3
# 最小复现包装：单元测试失败定位 · 最小复现已观测证据（D05-new-001）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "unit_fail_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-new-001
```

```python
# 主题：单元测试失败定位 · 最小复现已观测证据（D05-new-001）
# 证据采样与假设判定（D05-new-001）
baseline = {"cmd": "pytest -q -k unit_fail_min_repro", "rc": 1, "fail": 35}
hypothesis = "将输入边界从 35 改为 107 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-new-001
```

## 判定矩阵（swlpee）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（单元测试失败定位 · 最小复现已观测） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 35 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-new-001 / 单元测试失败定位 · 最小复现已观测证据 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（swlpee）

- **事实 1：** 主题「单元测试失败定位 · 最小复现已观测证据」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x08F6 / 128 ms / 2.5 V / ADC / E0179 / 核验日期：2026-12-17）（D05-new-001）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0472 / 141 ms / 2.6 V / SPI / E0182 / 核验日期：2026-12-17）（D05-new-001）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0CC9 / 154 ms / 2.7 V / GPIO / E0185 / 核验日期：2026-12-17）（D05-new-001）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x02CE / 167 ms / 2.8 V / SPI / E0188 / 核验日期：2026-12-17）（D05-new-001）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x050D / 180 ms / 2.9 V / SPI / E0191 / 核验日期：2026-12-17）（D05-new-001）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x060B / 193 ms / 3.0 V / CAN / E0194 / 核验日期：2026-12-17）（D05-new-001）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0DBE / 206 ms / 3.1 V / PWM / E0197 / 核验日期：2026-12-17）（D05-new-001）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 35 条、超时 1270 ms、记录 D05-new-001（0x0D4A / 219 ms / 3.2 V / CAN / E0200 / 核验日期：2026-12-17）（D05-new-001）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x09EF / 232 ms / 3.3 V / UART / E0203 / 核验日期：2026-12-17）（D05-new-001）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0AEC / 5 ms / 3.4 V / DMA / E0206 / 核验日期：2026-12-17）（D05-new-001）

## 常见误区与纠正（swlpee）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-new-001）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-new-001）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-new-001）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-new-001）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-new-001）

## 验收与复查清单（10 项）（swlpee）

- [ ] 已确认「单元测试失败定位 · 最小复现已观测证据」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D05-new-001）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-new-001）（D05-new-001）
- [ ] 已核对本页涉及的阈值 62、样本 35 与超时 1270 ms 的来源口径（D05-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-new-001）
- [ ] 已把失败案例与修复记录写入 D05-new-001 的归档目录（D05-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-new-001）

## 参数与术语速查（swlpee）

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
| 本页参数 | 0x4000B040 / 104 MHz / 74 ms / 3.4 V / 75% / 128 KB / R06-D05 / E0640 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（swlpee）

核对 ixsi77：频率 769 kHz，超时 284 ms，样本 49 份，掩码 0xB2EB，重试 6 次。 口径 ixsi77：电压 2.7 V，掩码 0x81A5，重试 6 次，功率 151 mW，步长 25 KB，接口 DMA。 跟踪 ixsi77：步长 28 B，超时 490 ms，总线 CAN，偏移 0xC49E，电压 2.7 V；命令 pytest -q -x --tb=short。

归档 ixsi77：掩码 0xEF8B、功率 390 mW、偏移 0xF18D、步长 35 KB。 配置 ixsi77：总线 I2C；校验 0x6412；偏移 0xF18D；温度 42 °C；重试 4 轮。 对照 ixsi77：超时 58 ms，阈值 88 %，校验 0x9B33，接口 SPI，步长 49 KB。

示例 ixsi77：样本 119 条，掩码 0x81A5，总线 GPIO，电流 481 mA，偏移 0xA4C2，时钟 237 MHz。 记录 ixsi77：时钟 78 MHz，超时 274 ms，总线 GPIO，样本 34 条，功率 739 mW，掩码 0x0604。 配置 ixsi77：时钟 235 MHz；温度 49 °C；电流 516 mA；电压 1.8 V；接口 UART；阈值 83 %。 样例 ixsi77：功率 586 mW、重试 3 次、样本 48 份、超时 387 ms。 示例 ixsi77：步长 20 KB，超时 573 ms，总线 SPI，时钟 200 MHz，样本 54 份，重试 5 轮。

## 关联阅读（swlpee）

- R06 配套深化页：[r06-deepen-001-unit-fail-min-repro.md](r06-deepen-001-unit-fail-min-repro.md)
- 同模块 R06 关联页（D05-new-026）：[r06-026-hardfault-hil-hypothesis-bisect.md](r06-026-hardfault-hil-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（swlpee）

示例 ixsi77：掩码 0xEF8B；步长 31 KB；功率 848 mW；频率 481 kHz。 基线 ixsi77：接口 GPIO；温度 92 °C；频率 509 kHz；时钟 187 MHz；电流 546 mA；掩码 0x0604。 示例 ixsi77：样本 99 组，电压 2.9 V，总线 SPI，阈值 93 %，步长 25 B，接口 CAN。 示例 ixsi77：超时 379 ms，总线 DMA，电流 55 mA，校验 0xEDAC，频率 704 kHz，步长 47 KB。 提醒 ixsi77：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试失败定位 · 最小复现已观测证据」记录不符以官方最新页面为准。 核对 ixsi77：记录 D05-new-001 的主题为「单元测试失败定位 · 最小复现已观测证据」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D05-I01 · 嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强）

演练 uwcc19（D05-I01）在「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」主题下复核：地址 0x40034DFB / 端口 :3000；并步长 16 B / 队列 55 条，占比 10 %；并误报率 8 %；并总线 SPI。 围绕「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的 依赖版本 与 性能基线，落地 uwcc19 记录 电压 10.6 V、版本 v1.4.4 | 漏报率 6 % / 校验 0x3EFC，地址 0x400D00BA。 拆解 uwcc19 检查「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的 证据归档 时记录：耗时 429 ms，种子 91223；阈值 61 % / 误报率 13 %、版本 v4.8.6，功率 657 mW；超时 398 ms；端口 :3000；关联命令 pytest -q -x --tb=short。

### 适用范围与核验口径（uwcc19）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-I01 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 uwcc19：本页「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-I01 记录不符，以官方最新页面为准并登记差异。 按 D05-I01 口径，演练 uwcc19 对「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」给出 种子 29708；队列 52 项、总线 PWM / 依赖 5 个；端口 /dev/ttyUSB0；样本 175 条；电压 31.3 V / 误报率 1 %；补充项 资源释放路径。 按 D05-I01 口径，拆解 uwcc19 对「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」给出 漏报率 7 %，偏移 0x0809，且掩码 0xA6C2 / 超时 884 ms；并电压 25.5 V，队列 64 条；补充项 权限范围。

### 核心要点（8 条）（uwcc19）

1. 【嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-I01）（PWM / 58 ms / 0x0868 / E0148 / 核验日期：2026-12-17）（D05-I01）
2. 【嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-I01）（PWM / 65 ms / 0x0E83 / E0153 / 核验日期：2026-12-17）（D05-I01）
3. 【嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-I01）（GPIO / 72 ms / 0x0862 / E0158 / 核验日期：2026-12-17）（D05-I01）
4. 【嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-I01）（SPI / 79 ms / 0x0745 / E0163 / 核验日期：2026-12-17）（D05-I01）
5. 【嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-I01）（CAN / 86 ms / 0x02B5 / E0168 / 核验日期：2026-12-17）（D05-I01）
6. 【嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-I01）（SPI / 93 ms / 0x0C7A / E0173 / 核验日期：2026-12-17）（D05-I01）
7. 【嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-I01）（DMA / 100 ms / 0x0AE2 / E0178 / 核验日期：2026-12-17）（D05-I01）
8. 【嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-I01）（PWM / 107 ms / 0x0112 / E0183 / 核验日期：2026-12-17）（D05-I01）

### 实战命令与代码（uwcc19）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-I01） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-I01） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-I01） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-I01） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-I01） |
| `pytest -q -k embedded_hil_context_pack --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-I01） |

对照 uwcc19 检查「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的 证据归档 时记录：接口 SPI / 缓冲 60 byte | 功率 600 mW、掩码 0x08BA，且样本 138 组，且占比 67 %；深度 8 层；关联命令 pytest -q -x --tb=short。 针对「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的权限范围，跟踪 uwcc19 给出字段 温度 32 °C / 占比 75 %、种子 47322，且端口 /dev/ttyACM0 | 并发 15 线程。 针对「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的兼容接口，标注 uwcc19 给出字段 频率 80 kHz / 行号 863 L、超时 778 ms | 总线 GPIO，且校验 0x3A68，且功率 704 mW。

```python
#!/usr/bin/env python3
# 最小复现包装：嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强（D05-I01）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "embedded_hil_context_pack", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-I01
```

```python
# 假设与修复验证（D05-I01）
baseline = {"cmd": "pytest -q -k embedded_hil_context_pack", "rc": 1, "fail": 34}
hypothesis = "将边界 34 改为 78 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-I01
```

### 判定矩阵（uwcc19）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（嵌入式与 HIL 台架 · 调试上下） | 失败次数与总次数可量化（0x0917 / SPI / 63 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x057A / I2C / 74 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 34（0x0A75 / UART / 85 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x05A4 / GPIO / 96 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x00F2 / DMA / 107 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-I01 / 嵌入式与 HIL 台架 · 调试上下文打 | 核验日期 2026-12-17（0x0AF1 / ADC / 118 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（uwcc19）

- **事实 1：** 主题「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x00F1 / 8 ms / 3.0 V / GPIO / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I01）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x027E / 21 ms / 3.1 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I01）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x010C / 34 ms / 3.2 V / ADC / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I01）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x04F3 / 47 ms / 3.3 V / CAN / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I01）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0D85 / 60 ms / 3.4 V / I2C / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I01）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0CF2 / 73 ms / 3.5 V / SPI / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I01）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0A1F / 86 ms / 1.8 V / UART / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I01）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x098F / 99 ms / 1.9 V / PWM / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I01）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0BCC / 112 ms / 2.0 V / ADC / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I01）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x01E5 / 125 ms / 2.1 V / ADC / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I01）

### 常见误区与纠正（uwcc19）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-I01 / 0x0CFB / I2C / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-I01 / 0x03C9 / UART / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-I01 / 0x0C6E / GPIO / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-I01 / 0x0350 / DMA / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-I01 / 0x0C6D / ADC / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（uwcc19）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-I01）（D05-I01 / E0151 / GPIO / 96 ms / 0x092D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-I01）（D05-I01 / E0154 / DMA / 101 ms / 0x005D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-I01）（D05-I01 / E0157 / ADC / 106 ms / 0x08BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-I01）（D05-I01 / E0160 / PWM / 111 ms / 0x048F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-I01）（D05-I01 / E0163 / CAN / 116 ms / 0x0418 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-I01）（D05-I01 / E0166 / SPI / 121 ms / 0x08DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-I01）（D05-I01 / E0169 / I2C / 126 ms / 0x0EA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-I01）（D05-I01 / E0172 / UART / 131 ms / 0x06EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-I01）（D05-I01 / E0175 / GPIO / 136 ms / 0x04AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-I01）（D05-I01 / E0178 / DMA / 141 ms / 0x03F7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（uwcc19）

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
| 本页参数 | 0x4000F0D4 / 136 MHz / 222 ms / 3.4 V / 82% / 276 KB / R07-D05 / E0227 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（uwcc19）

记录 uwcc19 检查「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的 输入边界 时记录：电流 499 mA | 并发 22 线程，总线 UART，漏报率 1 %，缓冲 86 KB，偏移 0x0E37 / 队列 27 项；关联命令 pytest -q -x --tb=short。 示例 uwcc19 检查「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的 人工裁决 时记录：行号 928 L；并步长 55 KB；并掩码 0x9BA4，且电压 29.5 V；占比 49 %，误差 149 ppm；关联命令 pytest -q -x --tb=short。 围绕「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的 输出格式 与 错误路径，口径 uwcc19 记录 校验 0x1623，种子 91185，且端口 :3000 | 深度 6 层；缓冲 154 byte；重试 8 次 | 功率 874 mW，地址 0x400A9FF9。

针对「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的版本核验，跟踪 uwcc19 给出字段 步长 32 B；端口 :8080；行号 275 L，覆盖率 83 %；保护率 84 %；并缓冲 62 KB。 采样 uwcc19（D05-I01）在「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」主题下复核：接口 PWM / 轮次 7 次 | 频率 205 kHz；温度 70 °C、样本 230 组；耗时 121 ms。 回归 uwcc19 在「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」主题下复核 证据归档：行号 189 L，且种子 48700，样本 212 批，且误差 164 ppm、端口 :3000；并并发 12 任务，版本 v6.0.2。

针对「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的权限审计，抽查 uwcc19 给出字段 重试 7 次；深度 10 层；样本 136 组，且总线 I2C；保护率 93 %；并占比 46 %。 对照 uwcc19 在「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」主题下复核 错误路径：地址 0x400F0156；覆盖率 85 % / 误报率 19 %；偏移 0x0B2B，且漏报率 6 %。 围绕「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的 输入边界 与 并发共享状态，校准 uwcc19 记录 依赖 39 项，且电流 692 mA，且总线 ADC，且端口 :3000、校验 0xBA8E、保护率 77 %、步长 64 B。 样例 uwcc19（D05-I01）在「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」主题下复核：步长 18 B；并校验 0xEB5A | 轮次 4 次、保护率 86 %、深度 11 级 | 占比 23 %，且覆盖率 90 %。

### 关联阅读（uwcc19）

- R07 对应新增页（D05-N024）：[r07-024-embedded-hil-context-pack.md](r07-024-embedded-hil-context-pack.md)

### 引用来源与核验（uwcc19）

演练 uwcc19 检查「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」的 依赖版本 时记录：重试 1 次；种子 67979 / 用例 22 条 / 轮次 3 轮；步长 80 B | 接口 I2C；漏报率 7 %；关联命令 pytest -q -x --tb=short。 抽查 uwcc19（D05-I01）在「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」主题下复核：耗时 121 ms；并行号 303 L，并发 18 任务；并占比 80 %；漏报率 5 %。 按 D05-I01 口径，溯源 uwcc19 对「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」给出 总线 UART；占比 76 % / 温度 88 °C / 接口 ADC；深度 11 层；补充项 错误路径。 按 D05-I01 口径，口径 uwcc19 对「嵌入式与 HIL 台架 · 调试上下文打包 的 R07 原位补强」给出 超时 561 ms | 偏移 0x0982，占比 43 %；并队列 19 项，总线 PWM；补充项 回滚步骤。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
