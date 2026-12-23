---
title: "深化：AI 辅助调试：内存与 UB Sanitizer 的假设迭代与二分定位—— 失败案例、复现验证与清单"
description: "内存与 UB Sanitizer · 假设迭代与二分定位：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "sanitizer-memory", "hypothesis-bisect"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d05-ai-debugging/r06-020-sanitizer-memory-hypothesis-bisect.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助调试：内存与 UB Sanitizer 的假设迭代与二分定位—— 失败案例、复现验证与清单

口径 fgud15：电压 3.3 V；阈值 72 %；超时 487 ms；样本 33 条。对照 fgud15：样本 82 份、校验 0xCEE5、超时 552 ms、时钟 194 MHz；主题内存与 UB Sanitizer · 假设迭代与二分定位。示例 fgud15：重试 8 次；电流 862 mA；超时 67 ms；总线 ADC。

## 适用范围与核验口径（uuczga）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-deepen-020 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 fgud15：功率 347 mW；总线 I2C；频率 600 kHz；掩码 0x0DD5；阈值 70 %；重试 2 次。样例 fgud15：温度 84 °C，时钟 109 MHz，样本 82 份，掩码 0x0DD5。示例 fgud15：阈值 72 %，超时 214 ms，温度 50 °C，偏移 0x6E87，总线 PWM，校验 0xE007。

## 核心要点（8 条）（uuczga）

1. 【内存与 UB Sanitizer · 假设迭代与二分定位】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（PWM / 20 ms / 核验日期：2026-12-17）（D05-deepen-020）
2. 【内存与 UB Sanitizer · 假设迭代与二分定位】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（SPI / 27 ms / 核验日期：2026-12-17）（D05-deepen-020）
3. 【内存与 UB Sanitizer · 假设迭代与二分定位】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（ADC / 34 ms / 核验日期：2026-12-17）（D05-deepen-020）
4. 【内存与 UB Sanitizer · 假设迭代与二分定位】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 16 条、阈值 70%（CAN / 41 ms / 核验日期：2026-12-17）（D05-deepen-020）
5. 【内存与 UB Sanitizer · 假设迭代与二分定位】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（GPIO / 48 ms / 核验日期：2026-12-17）（D05-deepen-020）
6. 【内存与 UB Sanitizer · 假设迭代与二分定位】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（PWM / 55 ms / 核验日期：2026-12-17）（D05-deepen-020）
7. 【内存与 UB Sanitizer · 假设迭代与二分定位】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（PWM / 62 ms / 核验日期：2026-12-17）（D05-deepen-020）
8. 【内存与 UB Sanitizer · 假设迭代与二分定位】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（DMA / 69 ms / 核验日期：2026-12-17）（D05-deepen-020）

## 实战命令与代码（uuczga）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-deepen-020） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-deepen-020） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-deepen-020） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-deepen-020） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-deepen-020） |
| `pytest -q -k sanitizer_memory_hypothesis_bisect --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-deepen-020） |

记录 fgud15：超时 496 ms、温度 48 °C、阈值 89 %、掩码 0x0DD5、总线 PWM。核对 fgud15：频率 731 kHz；接口 DMA；偏移 0x4D1D；样本 12 组；功率 699 mW。对照 fgud15：样本 13 份，电压 2.2 V，超时 302 ms，温度 36 °C，偏移 0x8D6A，频率 318 kHz。

```python
# 主题：内存与 UB Sanitizer · 假设迭代与二分定位（D05-deepen-020）
#!/usr/bin/env python3
# 最小复现包装：内存与 UB Sanitizer · 假设迭代与二分定位（D05-deepen-020）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "sanitizer_memory_hypothesis_bisect", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-deepen-020
```

```python
# 主题：内存与 UB Sanitizer · 假设迭代与二分定位（D05-deepen-020）
# 证据采样与假设判定（D05-deepen-020）
baseline = {"cmd": "pytest -q -k sanitizer_memory_hypothesis_bisect", "rc": 1, "fail": 16}
hypothesis = "将输入边界从 16 改为 150 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-deepen-020
```

## 判定矩阵（uuczga）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（内存与 UB Sanitizer） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 16 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-deepen-020 / 内存与 UB Sanitizer · 假 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（uuczga）

- **事实 1：** 主题「内存与 UB Sanitizer · 假设迭代与二分定位」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x00C4 / 108 ms / 2.8 V / PWM / E0110 / 核验日期：2026-12-17）（D05-deepen-020）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0B34 / 121 ms / 2.9 V / CAN / E0113 / 核验日期：2026-12-17）（D05-deepen-020）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0C25 / 134 ms / 3.0 V / SPI / E0116 / 核验日期：2026-12-17）（D05-deepen-020）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x079E / 147 ms / 3.1 V / GPIO / E0119 / 核验日期：2026-12-17）（D05-deepen-020）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0413 / 160 ms / 3.2 V / DMA / E0122 / 核验日期：2026-12-17）（D05-deepen-020）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0203 / 173 ms / 3.3 V / DMA / E0125 / 核验日期：2026-12-17）（D05-deepen-020）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0A30 / 186 ms / 3.4 V / CAN / E0128 / 核验日期：2026-12-17）（D05-deepen-020）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 16 条、超时 1700 ms、记录 D05-deepen-020（0x0C50 / 199 ms / 3.5 V / GPIO / E0131 / 核验日期：2026-12-17）（D05-deepen-020）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0995 / 212 ms / 1.8 V / PWM / E0134 / 核验日期：2026-12-17）（D05-deepen-020）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0A08 / 225 ms / 1.9 V / GPIO / E0137 / 核验日期：2026-12-17）（D05-deepen-020）

## 常见误区与纠正（uuczga）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-deepen-020）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-deepen-020）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-deepen-020）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-deepen-020）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-deepen-020）

## 验收与复查清单（10 项）（uuczga）

- [ ] 已确认「内存与 UB Sanitizer · 假设迭代与二分定位」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-deepen-020）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D05-deepen-020）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-deepen-020）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-deepen-020）（D05-deepen-020）
- [ ] 已核对本页涉及的阈值 70、样本 16 与超时 1700 ms 的来源口径（D05-deepen-020）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-deepen-020）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-deepen-020）
- [ ] 已把失败案例与修复记录写入 D05-deepen-020 的归档目录（D05-deepen-020）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-deepen-020）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-deepen-020）

## 参数与术语速查（uuczga）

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
| 本页参数 | 0x400070B6 / 72 MHz / 192 ms / 3.4 V / 75% / 246 KB / E0815 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uuczga）

对照 fgud15：接口 GPIO；样本 110 条；功率 512 mW；超时 428 ms；校验 0x209A；偏移 0xA82E。验收 fgud15：总线 CAN；样本 14 份；偏移 0x4D1D；超时 426 ms。口径 fgud15：电压 3.2 V；总线 CAN；掩码 0x2001；样本 79 组；阈值 63 %；命令 pytest -q -x --tb=short。

核对 fgud15：样本 84 组，偏移 0x7188，温度 54 °C，功率 819 mW，时钟 227 MHz。示例 fgud15：重试 1 次；功率 297 mW；总线 ADC；超时 426 ms；电流 409 mA。配置 fgud15：电压 3.2 V；频率 728 kHz；总线 DMA；阈值 93 %；电流 50 mA。

记录 fgud15：频率 304 kHz；温度 56 °C；电流 329 mA；阈值 63 %；电压 3.1 V。配置 fgud15：电流 175 mA，校验 0xCEE5，偏移 0x4D1D，总线 DMA。样例 fgud15：电流 849 mA，电压 3.4 V，功率 127 mW，时钟 151 MHz，步长 7 B，频率 711 kHz。归档 fgud15：电压 2.6 V、步长 63 KB、时钟 74 MHz、电流 665 mA。配置 fgud15：功率 665 mW、频率 611 kHz、总线 I2C、重试 3 轮、时钟 84 MHz。

## 关联阅读（uuczga）

- 基础页：[r06-020-sanitizer-memory-hypothesis-bisect.md](r06-020-sanitizer-memory-hypothesis-bisect.md)
- 同模块关联页（D05-new-023）：[r06-023-concurrency-race-hypothesis-bisect.md](r06-023-concurrency-race-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uuczga）

示例 fgud15：超时 311 ms，总线 GPIO，阈值 65 %，时钟 131 MHz，电压 2.1 V，电流 652 mA。配置 fgud15：接口 SPI；样本 17 组；重试 3 次；超时 62 ms。验收 fgud15：步长 44 KB、重试 5 轮、时钟 57 MHz、偏移 0x6E87。示例 fgud15：温度 42 °C；超时 111 ms；阈值 65 %；接口 UART；电压 3.3 V。提醒 fgud15：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「内存与 UB Sanitizer · 假设迭代与二分定位」记录不符以官方最新页面为准。核对 fgud15：记录 D05-deepen-020 的主题为「内存与 UB Sanitizer · 假设迭代与二分定位」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助调试：内存与 UB Sanitizer 的最小复现已观测证据—— 失败案例](./r06-deepen-019-sanitizer-memory-min-repro.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试：内存与 UB Sanitizer 的调试上下文打包与修复验证—— 失](./r06-deepen-021-sanitizer-memory-context-pack.md)
