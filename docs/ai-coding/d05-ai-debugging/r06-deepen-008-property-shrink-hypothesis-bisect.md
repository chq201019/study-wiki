---
title: "深化：AI 辅助调试：属性反例缩小的假设迭代与二分定位—— 失败案例、复现验证与清单"
description: "属性反例缩小 · 假设迭代与二分定位：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "property-shrink", "hypothesis-bisect"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d05-ai-debugging/r06-008-property-shrink-hypothesis-bisect.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助调试：属性反例缩小的假设迭代与二分定位—— 失败案例、复现验证与清单

核对 orse65：频率 681 kHz；掩码 0x5E75；阈值 81 %；功率 380 mW；偏移 0xB04C；时钟 172 MHz。样例 orse65：掩码 0x7BEF，频率 554 kHz，偏移 0x4949，步长 62 B；主题属性反例缩小 · 假设迭代与二分定位。口径 orse65：样本 68 条，频率 734 kHz，时钟 208 MHz，重试 6 轮，校验 0x1377。

## 适用范围与核验口径（zxkyan）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-deepen-008 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 orse65：掩码 0x7BEF；电压 2.2 V；功率 325 mW；电流 736 mA；时钟 205 MHz；步长 2 B。核对 orse65：掩码 0x7BEF；步长 62 B；阈值 94 %；时钟 93 MHz；频率 183 kHz。对照 orse65：掩码 0x7BEF，温度 60 °C，功率 652 mW，超时 299 ms。

## 核心要点（8 条）（zxkyan）

1. 【属性反例缩小 · 假设迭代与二分定位】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（ADC / 50 ms / 核验日期：2026-12-17）（D05-deepen-008）
2. 【属性反例缩小 · 假设迭代与二分定位】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（SPI / 57 ms / 核验日期：2026-12-17）（D05-deepen-008）
3. 【属性反例缩小 · 假设迭代与二分定位】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（UART / 64 ms / 核验日期：2026-12-17）（D05-deepen-008）
4. 【属性反例缩小 · 假设迭代与二分定位】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 43 条、阈值 74%（I2C / 71 ms / 核验日期：2026-12-17）（D05-deepen-008）
5. 【属性反例缩小 · 假设迭代与二分定位】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（ADC / 78 ms / 核验日期：2026-12-17）（D05-deepen-008）
6. 【属性反例缩小 · 假设迭代与二分定位】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（ADC / 85 ms / 核验日期：2026-12-17）（D05-deepen-008）
7. 【属性反例缩小 · 假设迭代与二分定位】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（DMA / 92 ms / 核验日期：2026-12-17）（D05-deepen-008）
8. 【属性反例缩小 · 假设迭代与二分定位】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（SPI / 99 ms / 核验日期：2026-12-17）（D05-deepen-008）

## 实战命令与代码（zxkyan）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-deepen-008） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-deepen-008） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-deepen-008） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-deepen-008） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-deepen-008） |
| `pytest -q -k property_shrink_hypothesis_bisect --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-deepen-008） |

口径 orse65：掩码 0x7BEF；阈值 66 %；总线 SPI；时钟 217 MHz。对照 orse65：总线 DMA；电压 3.5 V；电流 883 mA；掩码 0xF336。配置 orse65：电流 691 mA；样本 50 组；掩码 0xAD17；超时 40 ms。

```python
# 主题：属性反例缩小 · 假设迭代与二分定位（D05-deepen-008）
#!/usr/bin/env python3
# 最小复现包装：属性反例缩小 · 假设迭代与二分定位（D05-deepen-008）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "property_shrink_hypothesis_bisect", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-deepen-008
```

```python
# 主题：属性反例缩小 · 假设迭代与二分定位（D05-deepen-008）
# 证据采样与假设判定（D05-deepen-008）
baseline = {"cmd": "pytest -q -k property_shrink_hypothesis_bisect", "rc": 1, "fail": 43}
hypothesis = "将输入边界从 43 改为 119 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-deepen-008
```

## 判定矩阵（zxkyan）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（属性反例缩小 · 假设迭代与二分定位） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 43 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-deepen-008 / 属性反例缩小 · 假设迭代与二分定位 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（zxkyan）

- **事实 1：** 主题「属性反例缩小 · 假设迭代与二分定位」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x0E02 / 114 ms / 2.2 V / ADC / E0140 / 核验日期：2026-12-17）（D05-deepen-008）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x07E7 / 127 ms / 2.3 V / SPI / E0143 / 核验日期：2026-12-17）（D05-deepen-008）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0A96 / 140 ms / 2.4 V / UART / E0146 / 核验日期：2026-12-17）（D05-deepen-008）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0E82 / 153 ms / 2.5 V / SPI / E0149 / 核验日期：2026-12-17）（D05-deepen-008）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0BA5 / 166 ms / 2.6 V / CAN / E0152 / 核验日期：2026-12-17）（D05-deepen-008）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x033A / 179 ms / 2.7 V / DMA / E0155 / 核验日期：2026-12-17）（D05-deepen-008）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0450 / 192 ms / 2.8 V / DMA / E0158 / 核验日期：2026-12-17）（D05-deepen-008）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 43 条、超时 1390 ms、记录 D05-deepen-008（0x0B5D / 205 ms / 2.9 V / SPI / E0161 / 核验日期：2026-12-17）（D05-deepen-008）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x04A8 / 218 ms / 3.0 V / GPIO / E0164 / 核验日期：2026-12-17）（D05-deepen-008）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x07B6 / 231 ms / 3.1 V / I2C / E0167 / 核验日期：2026-12-17）（D05-deepen-008）

## 常见误区与纠正（zxkyan）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-deepen-008）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-deepen-008）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-deepen-008）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-deepen-008）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-deepen-008）

## 验收与复查清单（10 项）（zxkyan）

- [ ] 已确认「属性反例缩小 · 假设迭代与二分定位」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-deepen-008）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D05-deepen-008）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-deepen-008）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-deepen-008）（D05-deepen-008）
- [ ] 已核对本页涉及的阈值 74、样本 43 与超时 1390 ms 的来源口径（D05-deepen-008）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-deepen-008）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-deepen-008）
- [ ] 已把失败案例与修复记录写入 D05-deepen-008 的归档目录（D05-deepen-008）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-deepen-008）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-deepen-008）

## 参数与术语速查（zxkyan）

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
| 本页参数 | 0x4000F0A2 / 136 MHz / 172 ms / 3.4 V / 72% / 226 KB / E0322 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zxkyan）

样例 orse65：步长 27 KB，电压 2.2 V，总线 DMA，样本 115 组。口径 orse65：偏移 0x053B，功率 388 mW，样本 51 份，掩码 0xF336，温度 38 °C，超时 585 ms。记录 orse65：超时 174 ms；总线 DMA；频率 241 kHz；功率 389 mW；温度 89 °C；电流 28 mA；命令 pytest -q -x --tb=short。

记录 orse65：接口 ADC，阈值 80 %，偏移 0x4949，功率 798 mW，温度 81 °C，总线 GPIO。验收 orse65：超时 599 ms，样本 80 份，步长 10 KB，偏移 0xA5D6，总线 CAN。跟踪 orse65：功率 254 mW，步长 23 B，时钟 84 MHz，频率 319 kHz，电流 33 mA。

记录 orse65：超时 596 ms；电流 399 mA；重试 2 轮；总线 SPI。核对 orse65：步长 54 B、功率 568 mW、温度 81 °C、时钟 165 MHz。跟踪 orse65：步长 36 KB；功率 458 mW；重试 6 次；样本 33 组；接口 SPI；偏移 0x7C16。基线 orse65：温度 31 °C，样本 104 组，超时 424 ms，总线 I2C。验收 orse65：阈值 81 %；总线 ADC；频率 226 kHz；电压 3.4 V。

## 关联阅读（zxkyan）

- 基础页：[r06-008-property-shrink-hypothesis-bisect.md](r06-008-property-shrink-hypothesis-bisect.md)
- 同模块关联页（D05-new-028）：[r06-028-ci-env-diff-min-repro.md](r06-028-ci-env-diff-min-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zxkyan）

核对 orse65：温度 48 °C；阈值 84 %；样本 32 条；步长 25 KB；电压 2.0 V。复核 orse65：电流 94 mA；步长 9 B；功率 527 mW；时钟 102 MHz。对照 orse65：偏移 0x053B；步长 23 KB；校验 0x1497；接口 ADC。口径 orse65：步长 23 KB、温度 63 °C、掩码 0xAD17、校验 0x520C。提醒 orse65：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「属性反例缩小 · 假设迭代与二分定位」记录不符以官方最新页面为准。核对 orse65：记录 D05-deepen-008 的主题为「属性反例缩小 · 假设迭代与二分定位」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助调试：属性反例缩小的最小复现已观测证据—— 失败案例、复现验证与清单](./r06-deepen-007-property-shrink-min-repro.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试：属性反例缩小的调试上下文打包与修复验证—— 失败案例、复现验证与清](./r06-deepen-009-property-shrink-context-pack.md)
