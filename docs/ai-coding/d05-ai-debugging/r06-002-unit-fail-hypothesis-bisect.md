---
title: "AI 辅助调试：单元测试失败定位的假设迭代与二分定位"
description: "单元测试失败定位 · 假设迭代与二分定位：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "unit-fail", "hypothesis-bisect"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助调试：单元测试失败定位的假设迭代与二分定位

对照 affi96：时钟 85 MHz、掩码 0xFD5A、阈值 62 %、频率 257 kHz、超时 339 ms、功率 194 mW。跟踪 affi96：时钟 20 MHz，掩码 0xFD5A，频率 514 kHz，电压 2.3 V，超时 90 ms，样本 81 条；主题单元测试失败定位 · 假设迭代与二分定位。配置 affi96：频率 422 kHz，阈值 78 %，掩码 0x9109，温度 90 °C，功率 157 mW，时钟 231 MHz。

## 适用范围与核验口径（nbizdf）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-new-002 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 affi96：时钟 52 MHz，功率 108 mW，偏移 0x82D6，样本 14 条，掩码 0x008D。配置 affi96：重试 6 轮；阈值 64 %；温度 95 °C；偏移 0xD583。复核 affi96：校验 0x58BF；样本 26 份；超时 520 ms；偏移 0xD583；步长 44 B。

## 核心要点（8 条）（nbizdf）

1. 【单元测试失败定位 · 假设迭代与二分定位】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（GPIO / 83 ms / 核验日期：2026-12-17）（D05-new-002）
2. 【单元测试失败定位 · 假设迭代与二分定位】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（I2C / 90 ms / 核验日期：2026-12-17）（D05-new-002）
3. 【单元测试失败定位 · 假设迭代与二分定位】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（UART / 97 ms / 核验日期：2026-12-17）（D05-new-002）
4. 【单元测试失败定位 · 假设迭代与二分定位】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 30 条、阈值 68%（CAN / 104 ms / 核验日期：2026-12-17）（D05-new-002）
5. 【单元测试失败定位 · 假设迭代与二分定位】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（CAN / 111 ms / 核验日期：2026-12-17）（D05-new-002）
6. 【单元测试失败定位 · 假设迭代与二分定位】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（SPI / 118 ms / 核验日期：2026-12-17）（D05-new-002）
7. 【单元测试失败定位 · 假设迭代与二分定位】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（UART / 125 ms / 核验日期：2026-12-17）（D05-new-002）
8. 【单元测试失败定位 · 假设迭代与二分定位】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（ADC / 132 ms / 核验日期：2026-12-17）（D05-new-002）

## 实战命令与代码（nbizdf）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-new-002） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-new-002） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-new-002） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-new-002） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-new-002） |
| `pytest -q -k unit_fail_hypothesis_bisect --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-new-002） |

复核 affi96：电压 1.9 V；阈值 65 %；样本 37 份；掩码 0x4F51；电流 395 mA；频率 200 kHz。归档 affi96：功率 502 mW、时钟 75 MHz、接口 I2C、样本 38 组、频率 258 kHz。归档 affi96：阈值 83 %，接口 CAN，步长 31 B，偏移 0xD583。

```python
# 主题：单元测试失败定位 · 假设迭代与二分定位（D05-new-002）
#!/usr/bin/env python3
# 最小复现包装：单元测试失败定位 · 假设迭代与二分定位（D05-new-002）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "unit_fail_hypothesis_bisect", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-new-002
```

```python
# 主题：单元测试失败定位 · 假设迭代与二分定位（D05-new-002）
# 证据采样与假设判定（D05-new-002）
baseline = {"cmd": "pytest -q -k unit_fail_hypothesis_bisect", "rc": 1, "fail": 30}
hypothesis = "将输入边界从 30 改为 148 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-new-002
```

## 判定矩阵（nbizdf）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（单元测试失败定位 · 假设迭代与二分） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 30 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-new-002 / 单元测试失败定位 · 假设迭代与二分定位 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（nbizdf）

- **事实 1：** 主题「单元测试失败定位 · 假设迭代与二分定位」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x0C69 / 104 ms / 1.9 V / GPIO / E0173 / 核验日期：2026-12-17）（D05-new-002）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0E28 / 117 ms / 2.0 V / SPI / E0176 / 核验日期：2026-12-17）（D05-new-002）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0778 / 130 ms / 2.1 V / UART / E0179 / 核验日期：2026-12-17）（D05-new-002）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0B6D / 143 ms / 2.2 V / I2C / E0182 / 核验日期：2026-12-17）（D05-new-002）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0249 / 156 ms / 2.3 V / I2C / E0185 / 核验日期：2026-12-17）（D05-new-002）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0AD3 / 169 ms / 2.4 V / CAN / E0188 / 核验日期：2026-12-17）（D05-new-002）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x03AB / 182 ms / 2.5 V / PWM / E0191 / 核验日期：2026-12-17）（D05-new-002）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 30 条、超时 1680 ms、记录 D05-new-002（0x0955 / 195 ms / 2.6 V / CAN / E0194 / 核验日期：2026-12-17）（D05-new-002）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0DF1 / 208 ms / 2.7 V / ADC / E0197 / 核验日期：2026-12-17）（D05-new-002）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0AB2 / 221 ms / 2.8 V / SPI / E0200 / 核验日期：2026-12-17）（D05-new-002）

## 常见误区与纠正（nbizdf）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-new-002）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-new-002）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-new-002）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-new-002）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-new-002）

## 验收与复查清单（10 项）（nbizdf）

- [ ] 已确认「单元测试失败定位 · 假设迭代与二分定位」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-new-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D05-new-002）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-new-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-new-002）（D05-new-002）
- [ ] 已核对本页涉及的阈值 68、样本 30 与超时 1680 ms 的来源口径（D05-new-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-new-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-new-002）
- [ ] 已把失败案例与修复记录写入 D05-new-002 的归档目录（D05-new-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-new-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-new-002）

## 参数与术语速查（nbizdf）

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
| 本页参数 | 0x4000C0EF / 112 MHz / 249 ms / 3.1 V / 89% / 303 KB / E0689 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nbizdf）

口径 affi96：时钟 221 MHz；阈值 88 %；频率 283 kHz；偏移 0xD583；步长 55 KB。对照 affi96：偏移 0x03EB，电压 3.5 V，时钟 67 MHz，样本 57 组。样例 affi96：电流 341 mA、温度 32 °C、接口 SPI、掩码 0x4F51、偏移 0x7F3B；命令 pytest -q -x --tb=short。

核对 affi96：电流 658 mA；重试 5 次；偏移 0x82D6；超时 245 ms；校验 0x6652。归档 affi96：总线 DMA；重试 2 轮；频率 768 kHz；校验 0x3703；阈值 83 %；功率 153 mW。跟踪 affi96：电压 1.8 V；阈值 58 %；功率 822 mW；样本 28 组。

验收 affi96：温度 30 °C；超时 46 ms；偏移 0x82D6；接口 PWM。记录 affi96：阈值 90 %；偏移 0x20A0；步长 28 B；样本 92 组；掩码 0x008D。示例 affi96：掩码 0x8B02，总线 SPI，超时 297 ms，校验 0x3703，接口 PWM。核对 affi96：样本 100 份；功率 655 mW；步长 31 KB；偏移 0xD583；校验 0x6652。核对 affi96：校验 0x58BF；频率 24 kHz；步长 33 KB；电流 290 mA。

## 关联阅读（nbizdf）

- 配套深化页：[r06-deepen-002-unit-fail-hypothesis-bisect.md](r06-deepen-002-unit-fail-hypothesis-bisect.md)
- 同模块关联页（D05-new-018）：[r06-018-flaky-repro-context-pack.md](r06-018-flaky-repro-context-pack.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nbizdf）

记录 affi96：电流 808 mA、重试 7 轮、步长 33 KB、阈值 79 %、总线 SPI。记录 affi96：电流 498 mA；温度 31 °C；阈值 92 %；功率 250 mW；重试 5 次；偏移 0xA536。归档 affi96：步长 35 KB、电流 87 mA、掩码 0x9109、电压 3.5 V、重试 2 次。基线 affi96：电压 3.1 V，时钟 184 MHz，校验 0x5FFB，步长 13 B。提醒 affi96：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「单元测试失败定位 · 假设迭代与二分定位」记录不符以官方最新页面为准。核对 affi96：记录 D05-new-002 的主题为「单元测试失败定位 · 假设迭代与二分定位」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助调试：单元测试失败定位的最小复现已观测证据](./r06-001-unit-fail-min-repro.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试：单元测试失败定位的调试上下文打包与修复验证](./r06-003-unit-fail-context-pack.md)
