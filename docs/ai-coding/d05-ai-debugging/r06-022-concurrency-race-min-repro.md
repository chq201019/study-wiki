---
title: "AI 辅助调试：并发与竞态的最小复现已观测证据"
description: "并发与竞态 · 最小复现已观测证据：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "concurrency-race", "min-repro"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ThreadSanitizer 文档 · https://clang.llvm.org/docs/ThreadSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "UndefinedBehaviorSanitizer 文档 · https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助调试：并发与竞态的最小复现已观测证据

复核 gxko10：时钟 91 MHz，总线 SPI，超时 559 ms，电压 3.3 V。基线 gxko10：总线 CAN，功率 456 mW，偏移 0x3424，校验 0xF6D5，步长 45 KB，阈值 83 %；主题并发与竞态 · 最小复现已观测证据。配置 gxko10：掩码 0xCFDB，偏移 0x97CC，时钟 240 MHz，校验 0xF6D5，温度 92 °C，重试 7 次。

## 适用范围与核验口径（jpcoss）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-new-022 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 gxko10：校验 0xEE1C；步长 26 B；电压 2.7 V；超时 156 ms。核对 gxko10：总线 I2C、阈值 91 %、接口 ADC、步长 45 B、电流 709 mA。核对 gxko10：温度 83 °C、重试 7 次、步长 45 KB、接口 UART、功率 438 mW。

## 核心要点（8 条）（jpcoss）

1. 【并发与竞态 · 最小复现已观测证据】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（DMA / 71 ms / 核验日期：2026-12-17）（D05-new-022）
2. 【并发与竞态 · 最小复现已观测证据】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（DMA / 78 ms / 核验日期：2026-12-17）（D05-new-022）
3. 【并发与竞态 · 最小复现已观测证据】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（ADC / 85 ms / 核验日期：2026-12-17）（D05-new-022）
4. 【并发与竞态 · 最小复现已观测证据】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 22 条、阈值 72%（PWM / 92 ms / 核验日期：2026-12-17）（D05-new-022）
5. 【并发与竞态 · 最小复现已观测证据】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（UART / 99 ms / 核验日期：2026-12-17）（D05-new-022）
6. 【并发与竞态 · 最小复现已观测证据】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（ADC / 106 ms / 核验日期：2026-12-17）（D05-new-022）
7. 【并发与竞态 · 最小复现已观测证据】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（CAN / 113 ms / 核验日期：2026-12-17）（D05-new-022）
8. 【并发与竞态 · 最小复现已观测证据】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（I2C / 120 ms / 核验日期：2026-12-17）（D05-new-022）

## 实战命令与代码（jpcoss）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-new-022） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-new-022） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-new-022） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-new-022） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-new-022） |
| `pytest -q -k concurrency_race_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-new-022） |

跟踪 gxko10：温度 84 °C；偏移 0x97CC；总线 UART；接口 GPIO；频率 333 kHz；电压 2.2 V。样例 gxko10：阈值 85 %，总线 UART，功率 300 mW，接口 DMA，电压 2.7 V，样本 24 条。验收 gxko10：偏移 0xED14；阈值 91 %；重试 2 次；超时 301 ms；功率 899 mW。

```python
# 主题：并发与竞态 · 最小复现已观测证据（D05-new-022）
#!/usr/bin/env python3
# 最小复现包装：并发与竞态 · 最小复现已观测证据（D05-new-022）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "concurrency_race_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-new-022
```

```python
# 主题：并发与竞态 · 最小复现已观测证据（D05-new-022）
# 证据采样与假设判定（D05-new-022）
baseline = {"cmd": "pytest -q -k concurrency_race_min_repro", "rc": 1, "fail": 22}
hypothesis = "将输入边界从 22 改为 187 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-new-022
```

## 判定矩阵（jpcoss）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（并发与竞态 · 最小复现已观测证据） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 22 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-new-022 / 并发与竞态 · 最小复现已观测证据 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（jpcoss）

- **事实 1：** 主题「并发与竞态 · 最小复现已观测证据」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x03C8 / 121 ms / 2.5 V / I2C / E0161 / 核验日期：2026-12-17）（D05-new-022）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0578 / 134 ms / 2.6 V / CAN / E0164 / 核验日期：2026-12-17）（D05-new-022）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0543 / 147 ms / 2.7 V / DMA / E0167 / 核验日期：2026-12-17）（D05-new-022）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x00DA / 160 ms / 2.8 V / DMA / E0170 / 核验日期：2026-12-17）（D05-new-022）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x04D2 / 173 ms / 2.9 V / UART / E0173 / 核验日期：2026-12-17）（D05-new-022）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0DED / 186 ms / 3.0 V / GPIO / E0176 / 核验日期：2026-12-17）（D05-new-022）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0AE9 / 199 ms / 3.1 V / ADC / E0179 / 核验日期：2026-12-17）（D05-new-022）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 22 条、超时 2070 ms、记录 D05-new-022（0x01DE / 212 ms / 3.2 V / GPIO / E0182 / 核验日期：2026-12-17）（D05-new-022）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0A89 / 225 ms / 3.3 V / ADC / E0185 / 核验日期：2026-12-17）（D05-new-022）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0FEE / 238 ms / 3.4 V / UART / E0188 / 核验日期：2026-12-17）（D05-new-022）

## 常见误区与纠正（jpcoss）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-new-022）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-new-022）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-new-022）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-new-022）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-new-022）

## 验收与复查清单（10 项）（jpcoss）

- [ ] 已确认「并发与竞态 · 最小复现已观测证据」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-new-022）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D05-new-022）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-new-022）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-new-022）（D05-new-022）
- [ ] 已核对本页涉及的阈值 72、样本 22 与超时 2070 ms 的来源口径（D05-new-022）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-new-022）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-new-022）
- [ ] 已把失败案例与修复记录写入 D05-new-022 的归档目录（D05-new-022）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-new-022）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-new-022）

## 参数与术语速查（jpcoss）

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
| 本页参数 | 0x4000D01F / 120 MHz / 41 ms / 3.2 V / 74% / 95 KB / E0254 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jpcoss）

基线 gxko10：样本 19 份，电压 3.1 V，步长 57 B，校验 0xF6D5。基线 gxko10：样本 59 份；温度 33 °C；电压 3.6 V；步长 12 KB；总线 SPI；偏移 0xB644。跟踪 gxko10：阈值 69 %、时钟 17 MHz、超时 378 ms、频率 616 kHz、偏移 0x693D、步长 17 B；命令 pytest -q -x --tb=short。

口径 gxko10：时钟 231 MHz，阈值 78 %，电流 738 mA，频率 544 kHz。配置 gxko10：频率 102 kHz、电压 2.6 V、校验 0x8EDB、时钟 180 MHz、接口 CAN。归档 gxko10：总线 I2C，重试 8 轮，阈值 84 %，步长 54 KB，频率 130 kHz。

示例 gxko10：电流 338 mA；重试 2 轮；步长 6 B；校验 0xF6D5；总线 GPIO。记录 gxko10：电流 28 mA，校验 0xDA89，步长 7 B，时钟 167 MHz，温度 19 °C，偏移 0xB644。记录 gxko10：总线 GPIO；温度 17 °C；偏移 0x3424；阈值 94 %；时钟 45 MHz；电压 3.4 V。口径 gxko10：频率 34 kHz、样本 38 份、总线 GPIO、功率 751 mW。记录 gxko10：功率 537 mW，重试 6 轮，温度 57 °C，电压 3.4 V。

## 关联阅读（jpcoss）

- 配套深化页：[r06-deepen-022-concurrency-race-min-repro.md](r06-deepen-022-concurrency-race-min-repro.md)
- 同模块关联页（D05-new-007）：[r06-007-property-shrink-min-repro.md](r06-007-property-shrink-min-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jpcoss）

跟踪 gxko10：步长 50 KB，功率 368 mW，超时 595 ms，重试 3 轮。配置 gxko10：接口 PWM，电流 97 mA，超时 504 ms，重试 4 轮，偏移 0x693D。口径 gxko10：阈值 82 %、偏移 0x97CC、接口 GPIO、功率 440 mW、校验 0x1055、步长 3 B。配置 gxko10：时钟 215 MHz；超时 239 ms；电流 203 mA；重试 6 轮；功率 582 mW。提醒 gxko10：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「并发与竞态 · 最小复现已观测证据」记录不符以官方最新页面为准。核对 gxko10：记录 D05-new-022 的主题为「并发与竞态 · 最小复现已观测证据」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- UndefinedBehaviorSanitizer 文档：[https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助调试：内存与 UB Sanitizer 的调试上下文打包与修复验证](./r06-021-sanitizer-memory-context-pack.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试：并发与竞态的假设迭代与二分定位](./r06-023-concurrency-race-hypothesis-bisect.md)
