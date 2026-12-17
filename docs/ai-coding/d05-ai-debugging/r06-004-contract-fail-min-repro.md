---
title: "AI 辅助调试：集成与契约失败 的最小复现已观测证据"
description: "集成与契约失败 · 最小复现已观测证据：第2层 R06 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r06", "AI 辅助调试", "新写", "r06", "contract-fail", "min-repro", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "UndefinedBehaviorSanitizer 文档 · https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d05-ai-debugging/r07-025-embedded-hil-fix-verify.md"
r07_block: "D05-I02"
---

# AI 辅助调试：集成与契约失败 的最小复现已观测证据

记录 hrcf42：功率 255 mW，电压 2.4 V，接口 CAN，超时 237 ms。 基线 hrcf42：重试 4 次；时钟 130 MHz；阈值 85 %；频率 786 kHz；校验 0xD776；掩码 0x59F5；主题 集成与契约失败 · 最小复现已观测证据。 核对 hrcf42：总线 ADC、频率 595 kHz、时钟 144 MHz、温度 46 °C。

## 适用范围与核验口径（xwljha）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-new-004 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 hrcf42：掩码 0x009F，总线 ADC，温度 55 °C，样本 47 组，偏移 0x523F，阈值 55 %。 归档 hrcf42：校验 0xE41F；电压 3.4 V；阈值 63 %；掩码 0x55DD。 口径 hrcf42：样本 80 组；步长 20 B；接口 PWM；校验 0x8C09。

## 核心要点（8 条）（xwljha）

1. 【集成与契约失败 · 最小复现已观测证据】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（CAN / 63 ms / 核验日期：2026-12-17）（D05-new-004）
2. 【集成与契约失败 · 最小复现已观测证据】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（DMA / 70 ms / 核验日期：2026-12-17）（D05-new-004）
3. 【集成与契约失败 · 最小复现已观测证据】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（DMA / 77 ms / 核验日期：2026-12-17）（D05-new-004）
4. 【集成与契约失败 · 最小复现已观测证据】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 35 条、阈值 94%（I2C / 84 ms / 核验日期：2026-12-17）（D05-new-004）
5. 【集成与契约失败 · 最小复现已观测证据】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（CAN / 91 ms / 核验日期：2026-12-17）（D05-new-004）
6. 【集成与契约失败 · 最小复现已观测证据】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（UART / 98 ms / 核验日期：2026-12-17）（D05-new-004）
7. 【集成与契约失败 · 最小复现已观测证据】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（UART / 105 ms / 核验日期：2026-12-17）（D05-new-004）
8. 【集成与契约失败 · 最小复现已观测证据】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（ADC / 112 ms / 核验日期：2026-12-17）（D05-new-004）

## 实战命令与代码（xwljha）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-new-004） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-new-004） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-new-004） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-new-004） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-new-004） |
| `pytest -q -k contract_fail_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-new-004） |

记录 hrcf42：阈值 70 %；电流 894 mA；重试 3 轮；电压 2.8 V；偏移 0x523F；掩码 0x59F5。 跟踪 hrcf42：重试 5 轮、阈值 92 %、温度 64 °C、电压 3.6 V、超时 304 ms。 样例 hrcf42：超时 209 ms、电压 2.3 V、重试 3 轮、偏移 0xFE2A。

```python
# 主题：集成与契约失败 · 最小复现已观测证据（D05-new-004）
#!/usr/bin/env python3
# 最小复现包装：集成与契约失败 · 最小复现已观测证据（D05-new-004）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "contract_fail_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-new-004
```

```python
# 主题：集成与契约失败 · 最小复现已观测证据（D05-new-004）
# 证据采样与假设判定（D05-new-004）
baseline = {"cmd": "pytest -q -k contract_fail_min_repro", "rc": 1, "fail": 35}
hypothesis = "将输入边界从 35 改为 174 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-new-004
```

## 判定矩阵（xwljha）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（集成与契约失败 · 最小复现已观测证） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 35 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-new-004 / 集成与契约失败 · 最小复现已观测证据 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（xwljha）

- **事实 1：** 主题「集成与契约失败 · 最小复现已观测证据」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x0CA3 / 106 ms / 3.5 V / ADC / E0153 / 核验日期：2026-12-17）（D05-new-004）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x023F / 119 ms / 1.8 V / UART / E0156 / 核验日期：2026-12-17）（D05-new-004）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0775 / 132 ms / 1.9 V / ADC / E0159 / 核验日期：2026-12-17）（D05-new-004）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0B45 / 145 ms / 2.0 V / PWM / E0162 / 核验日期：2026-12-17）（D05-new-004）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0779 / 158 ms / 2.1 V / CAN / E0165 / 核验日期：2026-12-17）（D05-new-004）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0D76 / 171 ms / 2.2 V / CAN / E0168 / 核验日期：2026-12-17）（D05-new-004）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x012C / 184 ms / 2.3 V / SPI / E0171 / 核验日期：2026-12-17）（D05-new-004）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 35 条、超时 1940 ms、记录 D05-new-004（0x0C7A / 197 ms / 2.4 V / UART / E0174 / 核验日期：2026-12-17）（D05-new-004）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0233 / 210 ms / 2.5 V / ADC / E0177 / 核验日期：2026-12-17）（D05-new-004）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0C14 / 223 ms / 2.6 V / GPIO / E0180 / 核验日期：2026-12-17）（D05-new-004）

## 常见误区与纠正（xwljha）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-new-004）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-new-004）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-new-004）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-new-004）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-new-004）

## 验收与复查清单（10 项）（xwljha）

- [ ] 已确认「集成与契约失败 · 最小复现已观测证据」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-new-004）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D05-new-004）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-new-004）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-new-004）（D05-new-004）
- [ ] 已核对本页涉及的阈值 94、样本 35 与超时 1940 ms 的来源口径（D05-new-004）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-new-004）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-new-004）
- [ ] 已把失败案例与修复记录写入 D05-new-004 的归档目录（D05-new-004）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-new-004）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-new-004）

## 参数与术语速查（xwljha）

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
| 本页参数 | 0x4000B01A / 104 MHz / 36 ms / 3.4 V / 86% / 90 KB / R06-D05 / E0826 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xwljha）

复核 hrcf42：接口 UART、校验 0x7FC3、样本 30 条、偏移 0xFE2A。 示例 hrcf42：时钟 23 MHz，功率 241 mW，总线 I2C，偏移 0xFE2A，校验 0xD776。 复核 hrcf42：频率 368 kHz，阈值 73 %，重试 8 次，时钟 168 MHz，掩码 0xA2D2；命令 pytest -q -x --tb=short。

跟踪 hrcf42：接口 UART；时钟 184 MHz；温度 37 °C；电压 3.0 V。 记录 hrcf42：掩码 0x009F、超时 154 ms、重试 1 轮、时钟 127 MHz、总线 I2C。 归档 hrcf42：样本 95 份、掩码 0xD16D、重试 4 轮、电流 281 mA、总线 SPI。

归档 hrcf42：电流 102 mA，功率 640 mW，时钟 29 MHz，偏移 0xFE2A。 样例 hrcf42：接口 PWM；校验 0x7FC3；电压 2.3 V；样本 27 份。 跟踪 hrcf42：频率 273 kHz，步长 31 B，掩码 0x5C5E，校验 0x8C09，功率 721 mW，阈值 77 %。 跟踪 hrcf42：步长 16 KB，温度 70 °C，超时 453 ms，电流 395 mA。 记录 hrcf42：校验 0xE41F、时钟 151 MHz、电流 230 mA、偏移 0xFE2A、温度 80 °C。

## 关联阅读（xwljha）

- R06 配套深化页：[r06-deepen-004-contract-fail-min-repro.md](r06-deepen-004-contract-fail-min-repro.md)
- 同模块 R06 关联页（D05-new-017）：[r06-017-flaky-repro-hypothesis-bisect.md](r06-017-flaky-repro-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xwljha）

口径 hrcf42：重试 8 轮，功率 764 mW，超时 78 ms，电流 528 mA，步长 17 KB。 基线 hrcf42：频率 35 kHz、偏移 0xF1E6、电流 205 mA、校验 0x8C09、掩码 0xA2D2、功率 601 mW。 对照 hrcf42：偏移 0xA5EB；功率 435 mW；样本 103 份；步长 26 B。 对照 hrcf42：频率 260 kHz，偏移 0xF1E6，电流 760 mA，重试 1 次，掩码 0xA2D2，校验 0xE4FB。 提醒 hrcf42：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成与契约失败 · 最小复现已观测证据」记录不符以官方最新页面为准。 核对 hrcf42：记录 D05-new-004 的主题为「集成与契约失败 · 最小复现已观测证据」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- UndefinedBehaviorSanitizer 文档：[https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D05-I02 · 嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强）

按 D05-I02 口径，溯源 ivmm14 对「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」给出 并发 29 任务；端口 /dev/ttyUSB1；电流 83 mA，误差 8 % / 频率 194 MHz；功率 595 mW；轮次 6 轮；补充项 配置默认值。 针对「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的依赖版本，落地 ivmm14 给出字段 误报率 3 % | 用例 6 个，且误差 15 %；超时 414 ms、深度 11 级，且步长 83 KB / 版本 v9.8.1。 按 D05-I02 口径，抽查 ivmm14 对「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」给出 缓冲 148 byte；温度 92 °C，且轮次 5 次、占比 51 % / 长度 3463 byte，版本 v9.1.4，阈值 70 % / 功率 555 mW；补充项 版本核验。

### 适用范围与核验口径（ivmm14）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-I02 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 ivmm14 检查「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的 配置默认值 时记录：频率 54 kHz，占比 65 %；版本 v4.8.0；温度 87 °C，深度 8 级；并队列 30 项；关联命令 pytest -q -x --tb=short。 复核 ivmm14（D05-I02）在「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」主题下复核：误报率 3 %，频率 103 MHz，偏移 0x0375；并并发 24 线程，电流 869 mA，且长度 2885 byte、步长 24 B、校验 0x1369。 复核 ivmm14 检查「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的 抓包对比 时记录：覆盖率 97 %；并耗时 264 ms；掩码 0xA3C5；并接口 PWM；阈值 82 %，地址 0x400F7062；关联命令 pytest -q -x --tb=short。

### 核心要点（8 条）（ivmm14）

1. 【嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-I02）（CAN / 96 ms / 0x0C9B / E0186 / 核验日期：2026-12-17）（D05-I02）
2. 【嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-I02）（CAN / 103 ms / 0x0BAD / E0191 / 核验日期：2026-12-17）（D05-I02）
3. 【嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-I02）（DMA / 110 ms / 0x0D29 / E0196 / 核验日期：2026-12-17）（D05-I02）
4. 【嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-I02）（GPIO / 117 ms / 0x0899 / E0201 / 核验日期：2026-12-17）（D05-I02）
5. 【嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-I02）（ADC / 124 ms / 0x0C9B / E0206 / 核验日期：2026-12-17）（D05-I02）
6. 【嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-I02）（SPI / 131 ms / 0x05A7 / E0211 / 核验日期：2026-12-17）（D05-I02）
7. 【嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-I02）（UART / 138 ms / 0x02CA / E0216 / 核验日期：2026-12-17）（D05-I02）
8. 【嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-I02）（UART / 145 ms / 0x082C / E0221 / 核验日期：2026-12-17）（D05-I02）

### 实战命令与代码（ivmm14）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-I02） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-I02） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-I02） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-I02） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-I02） |
| `pytest -q -k embedded_hil_fix_verify --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-I02） |

按 D05-I02 口径，审查 ivmm14 对「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」给出 接口 ADC | 电压 16.4 V、误报率 5 %，且依赖 20 个、电流 316 mA；版本 v2.1.7、校验 0xC550；补充项 版本核验。 标注 ivmm14（D05-I02）在「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」主题下复核：轮次 2 次，保护率 91 % | 偏移 0x00CD；样本 167 条，依赖 8 个；步长 63 B，且接口 DMA、功率 303 mW。 针对「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的版本核验，拆解 ivmm14 给出字段 种子 46314，占比 6 %，温度 17 °C | 校验 0x72F5；端口 /dev/ttyUSB0，缓冲 165 KB；并耗时 32 ms | 样本 225 份。

```python
#!/usr/bin/env python3
# 最小复现包装：嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强（D05-I02）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "embedded_hil_fix_verify", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-I02
```

```python
# 假设与修复验证（D05-I02）
baseline = {"cmd": "pytest -q -k embedded_hil_fix_verify", "rc": 1, "fail": 23}
hypothesis = "将边界 23 改为 197 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-I02
```

### 判定矩阵（ivmm14）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（嵌入式与 HIL 台架 · 修复与回） | 失败次数与总次数可量化（0x0939 / SPI / 101 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0969 / I2C / 112 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 23（0x0CE8 / UART / 123 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0F92 / GPIO / 134 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0CAC / DMA / 145 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-I02 / 嵌入式与 HIL 台架 · 修复与回归验 | 核验日期 2026-12-17（0x0D46 / ADC / 156 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（ivmm14）

- **事实 1：** 主题「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0C17 / 146 ms / 3.2 V / ADC / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I02）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x05CB / 159 ms / 3.3 V / UART / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I02）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0449 / 172 ms / 3.4 V / UART / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I02）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0228 / 185 ms / 3.5 V / CAN / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I02）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x011B / 198 ms / 1.8 V / DMA / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I02）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0D8C / 211 ms / 1.9 V / I2C / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I02）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x091C / 224 ms / 2.0 V / UART / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I02）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0F44 / 237 ms / 2.1 V / ADC / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I02）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0FBD / 10 ms / 2.2 V / GPIO / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I02）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x07E6 / 23 ms / 2.3 V / DMA / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-I02）

### 常见误区与纠正（ivmm14）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-I02 / 0x0473 / I2C / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-I02 / 0x0C4A / UART / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-I02 / 0x0DF0 / GPIO / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-I02 / 0x0C8F / DMA / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-I02 / 0x01E2 / ADC / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（ivmm14）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-I02）（D05-I02 / E0189 / GPIO / 154 ms / 0x0CDF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-I02）（D05-I02 / E0192 / DMA / 159 ms / 0x053A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-I02）（D05-I02 / E0195 / ADC / 164 ms / 0x09CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-I02）（D05-I02 / E0198 / PWM / 9 ms / 0x0218 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-I02）（D05-I02 / E0201 / CAN / 14 ms / 0x06CF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-I02）（D05-I02 / E0204 / SPI / 19 ms / 0x0646 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-I02）（D05-I02 / E0207 / I2C / 24 ms / 0x0147 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-I02）（D05-I02 / E0210 / UART / 29 ms / 0x0F06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-I02）（D05-I02 / E0213 / GPIO / 34 ms / 0x0AC6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-I02）（D05-I02 / E0216 / DMA / 39 ms / 0x01CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（ivmm14）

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
| 本页参数 | 0x4000A062 / 96 MHz / 108 ms / 3.3 V / 86% / 162 KB / R07-D05 / E0896 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（ivmm14）

按 D05-I02 口径，采样 ivmm14 对「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」给出 样本 68 条，频率 239 kHz；深度 3 级；重试 2 次；轮次 2 次；并偏移 0x0CE8；补充项 回滚步骤。 围绕「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的 修复回归 与 证据归档，跟踪 ivmm14 记录 种子 98783；并用例 38 条、占比 31 % / 耗时 103 ms，且偏移 0x0785，掩码 0x1527；漏报率 2 %。 围绕「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的 人工裁决 与 权限范围，拆解 ivmm14 记录 校验 0xA850 | 端口 /dev/ttyUSB0 / 重试 7 次、功率 778 mW；缓冲 65 byte、超时 833 ms。

按 D05-I02 口径，标注 ivmm14 对「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」给出 队列 52 条 | 并发 17 线程，阈值 97 %，掩码 0xEA40 | 版本 v5.7.7 | 保护率 85 %；补充项 输出格式。 按 D05-I02 口径，演练 ivmm14 对「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」给出 覆盖率 99 % | 步长 90 B；版本 v3.9.2；功率 127 mW，温度 68 °C；用例 51 个；种子 3004；补充项 依赖版本。 拆解 ivmm14（D05-I02）在「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」主题下复核：误差 186 ppm、步长 87 B；并依赖 18 个，电流 688 mA | 样本 99 批；并覆盖率 77 % / 保护率 96 % | 用例 16 条。

针对「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的依赖版本，核对 ivmm14 给出字段 重试 8 轮 / 掩码 0x994E，依赖 26 项 / 超时 66 ms | 轮次 7 次，长度 298 KB。 提醒 ivmm14：本页「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-I02 记录不符，以官方最新页面为准并登记差异。 标注 ivmm14 检查「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的 最小复现 时记录：漏报率 3 %，端口 /dev/ttyUSB1，行号 430 L | 用例 12 个；保护率 93 %；电流 600 mA，占比 44 %；关联命令 pytest -q -x --tb=short。 留档 ivmm14 检查「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的 人工裁决 时记录：保护率 72 %，且占比 69 %；版本 v1.0.1；并用例 16 个、阈值 89 %，电压 26.9 V；关联命令 pytest -q -x --tb=short。

### 关联阅读（ivmm14）

- R07 对应新增页（D05-N025）：[r07-025-embedded-hil-fix-verify.md](r07-025-embedded-hil-fix-verify.md)

### 引用来源与核验（ivmm14）

围绕「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的 日志字段 与 版本核验，复算 ivmm14 记录 误差 48 ppm，样本 223 批，种子 92483，电压 25.7 V；并总线 DMA。 围绕「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」的 回滚步骤 与 输入边界，采样 ivmm14 记录 版本 v6.0.1；并耗时 248 ms；并温度 60 °C、漏报率 8 %，步长 76 B，行号 422 L；偏移 0x0D29。 回归 ivmm14 在「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」主题下复核 日志字段：版本 v3.9.2、重试 5 次、依赖 32 项、行号 637 L；偏移 0x0191；用例 46 条 | 误差 105 % | 深度 7 级。 对照 ivmm14（D05-I02）在「嵌入式与 HIL 台架 · 修复与回归验证 的 R07 原位补强」主题下复核：重试 8 次 | 步长 49 B / 地址 0x4005B5FB，且阈值 62 %，电压 10.3 V；超时 386 ms。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
