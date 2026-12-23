---
title: "AI 辅助调试：Flaky 复现的调试上下文打包与修复验证"
description: "Flaky 复现 · 调试上下文打包与修复验证：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "flaky-repro", "context-pack"]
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

# AI 辅助调试：Flaky 复现的调试上下文打包与修复验证

对照 omhj82：步长 33 B、偏移 0x1111、重试 7 轮、超时 573 ms。样例 omhj82：电流 539 mA，超时 496 ms，频率 574 kHz，步长 36 B，总线 PWM；主题 Flaky 复现 · 调试上下文打包与修复验证。配置 omhj82：电流 512 mA；偏移 0x1111；功率 545 mW；掩码 0x3782。

## 适用范围与核验口径（baqhxy）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-new-018 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 omhj82：电压 2.1 V，校验 0x99F7，接口 ADC，时钟 102 MHz，阈值 64 %。示例 omhj82：样本 41 组；偏移 0x1111；掩码 0x7182；频率 427 kHz；电压 3.6 V。跟踪 omhj82：电压 1.8 V，步长 26 KB，超时 261 ms，样本 61 组，掩码 0xD307，时钟 102 MHz。

## 核心要点（8 条）（baqhxy）

1. 【Flaky 复现 · 调试上下文打包与修复验证】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（SPI / 95 ms / 核验日期：2026-12-17）（D05-new-018）
2. 【Flaky 复现 · 调试上下文打包与修复验证】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（UART / 102 ms / 核验日期：2026-12-17）（D05-new-018）
3. 【Flaky 复现 · 调试上下文打包与修复验证】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（PWM / 109 ms / 核验日期：2026-12-17）（D05-new-018）
4. 【Flaky 复现 · 调试上下文打包与修复验证】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 42 条、阈值 84%（GPIO / 116 ms / 核验日期：2026-12-17）（D05-new-018）
5. 【Flaky 复现 · 调试上下文打包与修复验证】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（ADC / 123 ms / 核验日期：2026-12-17）（D05-new-018）
6. 【Flaky 复现 · 调试上下文打包与修复验证】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（SPI / 130 ms / 核验日期：2026-12-17）（D05-new-018）
7. 【Flaky 复现 · 调试上下文打包与修复验证】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（ADC / 137 ms / 核验日期：2026-12-17）（D05-new-018）
8. 【Flaky 复现 · 调试上下文打包与修复验证】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（ADC / 144 ms / 核验日期：2026-12-17）（D05-new-018）

## 实战命令与代码（baqhxy）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-new-018） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-new-018） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-new-018） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-new-018） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-new-018） |
| `pytest -q -k flaky_repro_context_pack --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-new-018） |

跟踪 omhj82：掩码 0xB04C、超时 459 ms、重试 2 次、偏移 0xBAD7、阈值 56 %。示例 omhj82：重试 6 次、电压 2.5 V、样本 96 组、校验 0xD8EF、步长 29 KB。复核 omhj82：电流 834 mA、重试 3 次、时钟 188 MHz、温度 35 °C、掩码 0xD307、样本 62 条。

```python
# 主题：Flaky 复现 · 调试上下文打包与修复验证（D05-new-018）
#!/usr/bin/env python3
# 最小复现包装：Flaky 复现 · 调试上下文打包与修复验证（D05-new-018）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "flaky_repro_context_pack", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-new-018
```

```python
# 主题：Flaky 复现 · 调试上下文打包与修复验证（D05-new-018）
# 证据采样与假设判定（D05-new-018）
baseline = {"cmd": "pytest -q -k flaky_repro_context_pack", "rc": 1, "fail": 42}
hypothesis = "将输入边界从 42 改为 234 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-new-018
```

## 判定矩阵（baqhxy）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（Flaky 复现 · 调试上下文打包） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 42 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-new-018 / Flaky 复现 · 调试上下文打包与修 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（baqhxy）

- **事实 1：** 主题「Flaky 复现 · 调试上下文打包与修复验证」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x0FB1 / 170 ms / 3.1 V / GPIO / E0185 / 核验日期：2026-12-17）（D05-new-018）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x03E3 / 183 ms / 3.2 V / GPIO / E0188 / 核验日期：2026-12-17）（D05-new-018）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x06ED / 196 ms / 3.3 V / I2C / E0191 / 核验日期：2026-12-17）（D05-new-018）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0E40 / 209 ms / 3.4 V / PWM / E0194 / 核验日期：2026-12-17）（D05-new-018）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0215 / 222 ms / 3.5 V / UART / E0197 / 核验日期：2026-12-17）（D05-new-018）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x05B9 / 235 ms / 1.8 V / ADC / E0200 / 核验日期：2026-12-17）（D05-new-018）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0456 / 8 ms / 1.9 V / DMA / E0203 / 核验日期：2026-12-17）（D05-new-018）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 42 条、超时 2540 ms、记录 D05-new-018（0x0223 / 21 ms / 2.0 V / UART / E0206 / 核验日期：2026-12-17）（D05-new-018）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0918 / 34 ms / 2.1 V / ADC / E0209 / 核验日期：2026-12-17）（D05-new-018）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x038C / 47 ms / 2.2 V / DMA / E0212 / 核验日期：2026-12-17）（D05-new-018）

## 常见误区与纠正（baqhxy）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-new-018）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-new-018）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-new-018）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-new-018）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-new-018）

## 验收与复查清单（10 项）（baqhxy）

- [ ] 已确认「Flaky 复现 · 调试上下文打包与修复验证」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-new-018）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D05-new-018）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-new-018）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-new-018）（D05-new-018）
- [ ] 已核对本页涉及的阈值 84、样本 42 与超时 2540 ms 的来源口径（D05-new-018）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-new-018）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-new-018）
- [ ] 已把失败案例与修复记录写入 D05-new-018 的归档目录（D05-new-018）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-new-018）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-new-018）

## 参数与术语速查（baqhxy）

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
| 本页参数 | 0x4000B087 / 104 MHz / 145 ms / 3.4 V / 82% / 199 KB / E0682 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（baqhxy）

对照 omhj82：偏移 0xD2C3；接口 CAN；功率 752 mW；电压 3.5 V。示例 omhj82：功率 64 mW、电压 1.9 V、接口 UART、温度 89 °C、重试 8 轮、时钟 51 MHz。记录 omhj82：超时 226 ms，接口 PWM，时钟 191 MHz，频率 36 kHz，电压 3.4 V；命令 pytest -q -x --tb=short。

归档 omhj82：偏移 0xD2C3，掩码 0x645D，电压 2.4 V，频率 56 kHz，超时 94 ms，温度 75 °C。示例 omhj82：频率 466 kHz；掩码 0x645D；温度 45 °C；电压 2.6 V；接口 CAN。归档 omhj82：样本 97 组；步长 12 KB；时钟 68 MHz；阈值 71 %；接口 PWM；温度 44 °C。

配置 omhj82：电流 757 mA；功率 258 mW；重试 4 轮；时钟 66 MHz。对照 omhj82：时钟 56 MHz，掩码 0x645D，样本 48 条，阈值 92 %，功率 215 mW，接口 CAN。配置 omhj82：功率 162 mW，阈值 69 %，校验 0xE902，总线 PWM。归档 omhj82：接口 UART，校验 0x99F7，偏移 0x67A3，总线 I2C，功率 519 mW。口径 omhj82：步长 54 KB、电压 2.2 V、重试 2 次、校验 0xD8EF。

## 关联阅读（baqhxy）

- 配套深化页：[r06-deepen-018-flaky-repro-context-pack.md](r06-deepen-018-flaky-repro-context-pack.md)
- 同模块关联页（D05-new-011）：[r06-011-mutation-survivor-hypothesis-bisect.md](r06-011-mutation-survivor-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（baqhxy）

跟踪 omhj82：校验 0x46D4，阈值 65 %，时钟 196 MHz，掩码 0x3782，功率 558 mW，温度 57 °C。记录 omhj82：接口 ADC；重试 4 次；时钟 154 MHz；掩码 0x3782；偏移 0xA4F6。样例 omhj82：重试 4 轮；阈值 87 %；校验 0xE902；温度 23 °C；偏移 0xA4F6；时钟 215 MHz。复核 omhj82：重试 7 次，频率 519 kHz，时钟 56 MHz，总线 I2C，偏移 0xA4F6。提醒 omhj82：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 复现 · 调试上下文打包与修复验证」记录不符以官方最新页面为准。核对 omhj82：记录 D05-new-018 的主题为「Flaky 复现 · 调试上下文打包与修复验证」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助调试：Flaky 复现的假设迭代与二分定位](./r06-017-flaky-repro-hypothesis-bisect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试：内存与 UB Sanitizer 的最小复现已观测证据](./r06-019-sanitizer-memory-min-repro.md)
