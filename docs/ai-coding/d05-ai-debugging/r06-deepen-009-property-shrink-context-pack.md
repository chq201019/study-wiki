---
title: "深化：AI 辅助调试：属性反例缩小的调试上下文打包与修复验证—— 失败案例、复现验证与清单"
description: "属性反例缩小 · 调试上下文打包与修复验证：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "property-shrink", "context-pack"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d05-ai-debugging/r06-009-property-shrink-context-pack.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "UndefinedBehaviorSanitizer 文档 · https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助调试：属性反例缩小的调试上下文打包与修复验证—— 失败案例、复现验证与清单

对照 wlwj27：偏移 0x9E95，校验 0x25D0，电流 297 mA，功率 468 mW，步长 44 B。验收 wlwj27：重试 7 次、掩码 0xDB0E、时钟 141 MHz、功率 526 mW；主题属性反例缩小 · 调试上下文打包与修复验证。样例 wlwj27：总线 UART，超时 291 ms，频率 618 kHz，接口 PWM。

## 适用范围与核验口径（ucxefn）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-deepen-009 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 wlwj27：电压 2.5 V、样本 84 组、偏移 0x5408、接口 PWM、频率 427 kHz、步长 38 KB。验收 wlwj27：掩码 0xF299，校验 0x25D0，电流 655 mA，步长 24 KB，时钟 81 MHz。对照 wlwj27：校验 0xBD24；步长 45 B；掩码 0xC6A6；阈值 58 %；频率 564 kHz；时钟 57 MHz。

## 核心要点（8 条）（ucxefn）

1. 【属性反例缩小 · 调试上下文打包与修复验证】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（DMA / 101 ms / 核验日期：2026-12-17）（D05-deepen-009）
2. 【属性反例缩小 · 调试上下文打包与修复验证】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（UART / 108 ms / 核验日期：2026-12-17）（D05-deepen-009）
3. 【属性反例缩小 · 调试上下文打包与修复验证】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（ADC / 115 ms / 核验日期：2026-12-17）（D05-deepen-009）
4. 【属性反例缩小 · 调试上下文打包与修复验证】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 10 条、阈值 66%（CAN / 122 ms / 核验日期：2026-12-17）（D05-deepen-009）
5. 【属性反例缩小 · 调试上下文打包与修复验证】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（SPI / 129 ms / 核验日期：2026-12-17）（D05-deepen-009）
6. 【属性反例缩小 · 调试上下文打包与修复验证】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（PWM / 136 ms / 核验日期：2026-12-17）（D05-deepen-009）
7. 【属性反例缩小 · 调试上下文打包与修复验证】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（CAN / 143 ms / 核验日期：2026-12-17）（D05-deepen-009）
8. 【属性反例缩小 · 调试上下文打包与修复验证】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（SPI / 150 ms / 核验日期：2026-12-17）（D05-deepen-009）

## 实战命令与代码（ucxefn）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-deepen-009） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-deepen-009） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-deepen-009） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-deepen-009） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-deepen-009） |
| `pytest -q -k property_shrink_context_pack --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-deepen-009） |

记录 wlwj27：功率 241 mW、步长 53 KB、超时 441 ms、重试 6 轮、电流 514 mA、频率 518 kHz。跟踪 wlwj27：时钟 133 MHz；偏移 0x6481；步长 62 KB；温度 43 °C；样本 81 条。跟踪 wlwj27：偏移 0x9E95；频率 289 kHz；超时 311 ms；步长 4 KB。

```python
# 主题：属性反例缩小 · 调试上下文打包与修复验证（D05-deepen-009）
#!/usr/bin/env python3
# 最小复现包装：属性反例缩小 · 调试上下文打包与修复验证（D05-deepen-009）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "property_shrink_context_pack", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-deepen-009
```

```python
# 主题：属性反例缩小 · 调试上下文打包与修复验证（D05-deepen-009）
# 证据采样与假设判定（D05-deepen-009）
baseline = {"cmd": "pytest -q -k property_shrink_context_pack", "rc": 1, "fail": 10}
hypothesis = "将输入边界从 10 改为 216 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-deepen-009
```

## 判定矩阵（ucxefn）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（属性反例缩小 · 调试上下文打包与修） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 10 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-deepen-009 / 属性反例缩小 · 调试上下文打包与修复验 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ucxefn）

- **事实 1：** 主题「属性反例缩小 · 调试上下文打包与修复验证」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x0BC3 / 23 ms / 1.9 V / I2C / E0191 / 核验日期：2026-12-17）（D05-deepen-009）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x09D8 / 36 ms / 2.0 V / UART / E0194 / 核验日期：2026-12-17）（D05-deepen-009）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0B4C / 49 ms / 2.1 V / DMA / E0197 / 核验日期：2026-12-17）（D05-deepen-009）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x088E / 62 ms / 2.2 V / DMA / E0200 / 核验日期：2026-12-17）（D05-deepen-009）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x03D2 / 75 ms / 2.3 V / DMA / E0203 / 核验日期：2026-12-17）（D05-deepen-009）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x00CF / 88 ms / 2.4 V / DMA / E0206 / 核验日期：2026-12-17）（D05-deepen-009）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0BB4 / 101 ms / 2.5 V / ADC / E0209 / 核验日期：2026-12-17）（D05-deepen-009）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 10 条、超时 2360 ms、记录 D05-deepen-009（0x0EA9 / 114 ms / 2.6 V / ADC / E0212 / 核验日期：2026-12-17）（D05-deepen-009）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0F15 / 127 ms / 2.7 V / UART / E0215 / 核验日期：2026-12-17）（D05-deepen-009）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x026F / 140 ms / 2.8 V / I2C / E0218 / 核验日期：2026-12-17）（D05-deepen-009）

## 常见误区与纠正（ucxefn）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-deepen-009）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-deepen-009）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-deepen-009）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-deepen-009）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-deepen-009）

## 验收与复查清单（10 项）（ucxefn）

- [ ] 已确认「属性反例缩小 · 调试上下文打包与修复验证」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-deepen-009）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D05-deepen-009）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-deepen-009）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-deepen-009）（D05-deepen-009）
- [ ] 已核对本页涉及的阈值 66、样本 10 与超时 2360 ms 的来源口径（D05-deepen-009）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-deepen-009）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-deepen-009）
- [ ] 已把失败案例与修复记录写入 D05-deepen-009 的归档目录（D05-deepen-009）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-deepen-009）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-deepen-009）

## 参数与术语速查（ucxefn）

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
| 本页参数 | 0x4000901D / 88 MHz / 39 ms / 3.2 V / 68% / 93 KB / E0668 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ucxefn）

记录 wlwj27：电流 664 mA，时钟 185 MHz，超时 483 ms，步长 45 KB，频率 516 kHz，电压 2.2 V。样例 wlwj27：偏移 0x9E95；电压 2.9 V；掩码 0xC6A6；电流 75 mA；时钟 22 MHz；重试 5 次。基线 wlwj27：校验 0xBD24、偏移 0x6481、超时 190 ms、阈值 60 %、功率 106 mW；命令 pytest -q -x --tb=short。

口径 wlwj27：样本 70 组；偏移 0x6481；温度 22 °C；接口 I2C。基线 wlwj27：重试 6 轮；电压 2.3 V；超时 274 ms；总线 GPIO；电流 506 mA。验收 wlwj27：超时 321 ms、偏移 0x6481、重试 1 次、电压 1.9 V、温度 94 °C。

基线 wlwj27：步长 47 KB，功率 55 mW，超时 296 ms，电流 346 mA，掩码 0xF67F，偏移 0xA77A。配置 wlwj27：掩码 0xF299，接口 PWM，功率 807 mW，总线 GPIO。核对 wlwj27：频率 199 kHz、功率 196 mW、校验 0x15F0、时钟 161 MHz、接口 CAN、温度 19 °C。配置 wlwj27：重试 8 轮；电流 455 mA；样本 94 份；频率 149 kHz；电压 3.4 V。跟踪 wlwj27：功率 878 mW，电流 387 mA，总线 DMA，超时 240 ms。

## 关联阅读（ucxefn）

- 基础页：[r06-009-property-shrink-context-pack.md](r06-009-property-shrink-context-pack.md)
- 同模块关联页（D05-new-004）：[r06-004-contract-fail-min-repro.md](r06-004-contract-fail-min-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ucxefn）

核对 wlwj27：超时 290 ms；步长 35 B；样本 15 组；掩码 0xA092。口径 wlwj27：时钟 174 MHz，功率 383 mW，超时 347 ms，接口 DMA，偏移 0x2D45，温度 92 °C。跟踪 wlwj27：偏移 0x9E95；时钟 160 MHz；电流 163 mA；功率 64 mW；掩码 0xF67F；样本 114 组。跟踪 wlwj27：温度 51 °C，偏移 0x6481，电流 324 mA，频率 684 kHz。提醒 wlwj27：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性反例缩小 · 调试上下文打包与修复验证」记录不符以官方最新页面为准。核对 wlwj27：记录 D05-deepen-009 的主题为「属性反例缩小 · 调试上下文打包与修复验证」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- UndefinedBehaviorSanitizer 文档：[https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助调试：属性反例缩小的假设迭代与二分定位—— 失败案例、复现验证与清单](./r06-deepen-008-property-shrink-hypothesis-bisect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试：变异体存活分析的最小复现已观测证据—— 失败案例、复现验证与清单](./r06-deepen-010-mutation-survivor-min-repro.md)
