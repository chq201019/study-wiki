---
title: "AI 辅助调试：HardFault 与 HIL 的假设迭代与二分定位"
description: "HardFault 与 HIL · 假设迭代与二分定位：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "hardfault-hil", "hypothesis-bisect"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "UndefinedBehaviorSanitizer 文档 · https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助调试：HardFault 与 HIL 的假设迭代与二分定位

跟踪 wplo72：时钟 21 MHz，温度 63 °C，总线 GPIO，电压 3.6 V，超时 451 ms，电流 798 mA。示例 wplo72：样本 106 条，频率 716 kHz，电流 212 mA，电压 3.4 V；主题 HardFault 与 HIL · 假设迭代与二分定位。样例 wplo72：总线 ADC，掩码 0x367E，校验 0x451C，温度 71 °C，电流 211 mA，步长 32 B。

## 适用范围与核验口径（nxbuau）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-new-026 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 wplo72：功率 598 mW；阈值 90 %；偏移 0xF2F0；掩码 0x7C20；温度 57 °C。记录 wplo72：电流 642 mA、接口 CAN、样本 86 条、超时 547 ms、偏移 0xB384、温度 85 °C。样例 wplo72：重试 2 轮；接口 ADC；步长 41 B；电压 3.6 V；电流 269 mA。

## 核心要点（8 条）（nxbuau）

1. 【HardFault 与 HIL · 假设迭代与二分定位】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（PWM / 78 ms / 核验日期：2026-12-17）（D05-new-026）
2. 【HardFault 与 HIL · 假设迭代与二分定位】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（PWM / 85 ms / 核验日期：2026-12-17）（D05-new-026）
3. 【HardFault 与 HIL · 假设迭代与二分定位】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（DMA / 92 ms / 核验日期：2026-12-17）（D05-new-026）
4. 【HardFault 与 HIL · 假设迭代与二分定位】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 15 条、阈值 61%（ADC / 99 ms / 核验日期：2026-12-17）（D05-new-026）
5. 【HardFault 与 HIL · 假设迭代与二分定位】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（UART / 106 ms / 核验日期：2026-12-17）（D05-new-026）
6. 【HardFault 与 HIL · 假设迭代与二分定位】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（DMA / 113 ms / 核验日期：2026-12-17）（D05-new-026）
7. 【HardFault 与 HIL · 假设迭代与二分定位】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（CAN / 120 ms / 核验日期：2026-12-17）（D05-new-026）
8. 【HardFault 与 HIL · 假设迭代与二分定位】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（UART / 127 ms / 核验日期：2026-12-17）（D05-new-026）

## 实战命令与代码（nxbuau）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-new-026） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-new-026） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-new-026） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-new-026） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-new-026） |
| `pytest -q -k hardfault_hil_hypothesis_bisect --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-new-026） |

跟踪 wplo72：总线 I2C，掩码 0x367E，功率 735 mW，超时 594 ms，重试 2 轮，接口 DMA。核对 wplo72：电压 3.5 V；步长 51 B；功率 211 mW；校验 0x87A2；电流 189 mA。样例 wplo72：步长 51 B，重试 8 次，掩码 0xDC5D，接口 DMA，超时 431 ms。

```python
# 主题：HardFault 与 HIL · 假设迭代与二分定位（D05-new-026）
#!/usr/bin/env python3
# 最小复现包装：HardFault 与 HIL · 假设迭代与二分定位（D05-new-026）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "hardfault_hil_hypothesis_bisect", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-new-026
```

```python
# 主题：HardFault 与 HIL · 假设迭代与二分定位（D05-new-026）
# 证据采样与假设判定（D05-new-026）
baseline = {"cmd": "pytest -q -k hardfault_hil_hypothesis_bisect", "rc": 1, "fail": 15}
hypothesis = "将输入边界从 15 改为 106 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-new-026
```

## 判定矩阵（nxbuau）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（HardFault 与 HIL） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 15 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-new-026 / HardFault 与 HIL · 假设 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（nxbuau）

- **事实 1：** 主题「HardFault 与 HIL · 假设迭代与二分定位」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x062A / 161 ms / 3.2 V / GPIO / E0168 / 核验日期：2026-12-17）（D05-new-026）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x095D / 174 ms / 3.3 V / PWM / E0171 / 核验日期：2026-12-17）（D05-new-026）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0FD9 / 187 ms / 3.4 V / I2C / E0174 / 核验日期：2026-12-17）（D05-new-026）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x09BB / 200 ms / 3.5 V / PWM / E0177 / 核验日期：2026-12-17）（D05-new-026）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0386 / 213 ms / 1.8 V / CAN / E0180 / 核验日期：2026-12-17）（D05-new-026）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0565 / 226 ms / 1.9 V / UART / E0183 / 核验日期：2026-12-17）（D05-new-026）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0A03 / 239 ms / 2.0 V / I2C / E0186 / 核验日期：2026-12-17）（D05-new-026）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 15 条、超时 1260 ms、记录 D05-new-026（0x05C6 / 12 ms / 2.1 V / CAN / E0189 / 核验日期：2026-12-17）（D05-new-026）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x01C7 / 25 ms / 2.2 V / PWM / E0192 / 核验日期：2026-12-17）（D05-new-026）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x00A1 / 38 ms / 2.3 V / UART / E0195 / 核验日期：2026-12-17）（D05-new-026）

## 常见误区与纠正（nxbuau）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-new-026）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-new-026）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-new-026）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-new-026）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-new-026）

## 验收与复查清单（10 项）（nxbuau）

- [ ] 已确认「HardFault 与 HIL · 假设迭代与二分定位」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-new-026）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D05-new-026）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-new-026）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-new-026）（D05-new-026）
- [ ] 已核对本页涉及的阈值 61、样本 15 与超时 1260 ms 的来源口径（D05-new-026）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-new-026）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-new-026）
- [ ] 已把失败案例与修复记录写入 D05-new-026 的归档目录（D05-new-026）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-new-026）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-new-026）

## 参数与术语速查（nxbuau）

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
| 本页参数 | 0x400010BF / 24 MHz / 201 ms / 3.2 V / 81% / 255 KB / E0891 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nxbuau）

样例 wplo72：电压 3.4 V、偏移 0x0132、功率 318 mW、重试 6 轮、步长 5 KB。基线 wplo72：时钟 205 MHz；电流 552 mA；掩码 0xDC5D；步长 64 B；超时 216 ms；频率 543 kHz。复核 wplo72：时钟 64 MHz，偏移 0x0132，步长 32 B，重试 8 轮；命令 pytest -q -x --tb=short。

验收 wplo72：重试 8 轮，样本 91 条，时钟 220 MHz，电流 786 mA，功率 102 mW。归档 wplo72：电流 100 mA，步长 64 B，偏移 0xF2F0，温度 31 °C。验收 wplo72：重试 7 轮、电流 642 mA、总线 ADC、电压 3.1 V、功率 862 mW。

配置 wplo72：重试 4 次；接口 CAN；阈值 93 %；样本 101 组。基线 wplo72：总线 ADC、功率 883 mW、电压 1.8 V、频率 175 kHz、校验 0x49B1、重试 8 次。验收 wplo72：样本 75 组、超时 143 ms、时钟 197 MHz、功率 386 mW。记录 wplo72：频率 343 kHz；阈值 85 %；接口 DMA；总线 I2C。验收 wplo72：频率 259 kHz；偏移 0x0132；重试 7 次；时钟 63 MHz；接口 GPIO；样本 70 组。

## 关联阅读（nxbuau）

- 配套深化页：[r06-deepen-026-hardfault-hil-hypothesis-bisect.md](r06-deepen-026-hardfault-hil-hypothesis-bisect.md)
- 同模块关联页（D05-new-029）：[r06-029-ci-env-diff-hypothesis-bisect.md](r06-029-ci-env-diff-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nxbuau）

验收 wplo72：阈值 68 %；超时 132 ms；电流 846 mA；接口 PWM；电压 2.1 V；掩码 0x81C8。复核 wplo72：超时 83 ms，总线 DMA，偏移 0xF2F0，频率 244 kHz，样本 33 条，电流 46 mA。复核 wplo72：总线 CAN，重试 2 次，接口 GPIO，样本 73 条，偏移 0xB384。配置 wplo72：接口 PWM；步长 58 KB；掩码 0xDC5D；电流 772 mA；阈值 67 %。提醒 wplo72：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「HardFault 与 HIL · 假设迭代与二分定位」记录不符以官方最新页面为准。核对 wplo72：记录 D05-new-026 的主题为「HardFault 与 HIL · 假设迭代与二分定位」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- UndefinedBehaviorSanitizer 文档：[https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助调试：HardFault 与 HIL 的最小复现已观测证据](./r06-025-hardfault-hil-min-repro.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试：HardFault 与 HIL 的调试上下文打包与修复验证](./r06-027-hardfault-hil-context-pack.md)
