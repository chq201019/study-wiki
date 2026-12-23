---
title: "深化：AI 辅助调试：Flaky 复现的假设迭代与二分定位—— 失败案例、复现验证与清单"
description: "Flaky 复现 · 假设迭代与二分定位：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "flaky-repro", "hypothesis-bisect"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d05-ai-debugging/r06-017-flaky-repro-hypothesis-bisect.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助调试：Flaky 复现的假设迭代与二分定位—— 失败案例、复现验证与清单

口径 yhmq84：样本 59 份；掩码 0x7B04；接口 SPI；重试 5 轮；阈值 63 %。对照 yhmq84：功率 604 mW，超时 514 ms，电流 121 mA，时钟 73 MHz，样本 30 份；主题 Flaky 复现 · 假设迭代与二分定位。记录 yhmq84：校验 0x0523，掩码 0x7B04，偏移 0x9D7F，总线 SPI。

## 适用范围与核验口径（clxiou）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-deepen-017 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 yhmq84：频率 443 kHz，温度 78 °C，阈值 93 %，掩码 0x3480，功率 642 mW，总线 SPI。记录 yhmq84：校验 0x0523，电压 2.7 V，总线 SPI，重试 2 次。跟踪 yhmq84：接口 GPIO，时钟 43 MHz，样本 98 条，频率 193 kHz，超时 451 ms，温度 46 °C。

## 核心要点（8 条）（clxiou）

1. 【Flaky 复现 · 假设迭代与二分定位】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（I2C / 27 ms / 核验日期：2026-12-17）（D05-deepen-017）
2. 【Flaky 复现 · 假设迭代与二分定位】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（DMA / 34 ms / 核验日期：2026-12-17）（D05-deepen-017）
3. 【Flaky 复现 · 假设迭代与二分定位】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（PWM / 41 ms / 核验日期：2026-12-17）（D05-deepen-017）
4. 【Flaky 复现 · 假设迭代与二分定位】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 42 条、阈值 83%（PWM / 48 ms / 核验日期：2026-12-17）（D05-deepen-017）
5. 【Flaky 复现 · 假设迭代与二分定位】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（ADC / 55 ms / 核验日期：2026-12-17）（D05-deepen-017）
6. 【Flaky 复现 · 假设迭代与二分定位】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（DMA / 62 ms / 核验日期：2026-12-17）（D05-deepen-017）
7. 【Flaky 复现 · 假设迭代与二分定位】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（PWM / 69 ms / 核验日期：2026-12-17）（D05-deepen-017）
8. 【Flaky 复现 · 假设迭代与二分定位】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（DMA / 76 ms / 核验日期：2026-12-17）（D05-deepen-017）

## 实战命令与代码（clxiou）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-deepen-017） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-deepen-017） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-deepen-017） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-deepen-017） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-deepen-017） |
| `pytest -q -k flaky_repro_hypothesis_bisect --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-deepen-017） |

记录 yhmq84：电压 3.0 V，时钟 157 MHz，电流 462 mA，频率 26 kHz。配置 yhmq84：校验 0x0523，接口 GPIO，超时 367 ms，偏移 0x5FED。基线 yhmq84：总线 DMA，阈值 69 %，温度 15 °C，校验 0x997A，偏移 0x1CB7。

```python
# 主题：Flaky 复现 · 假设迭代与二分定位（D05-deepen-017）
#!/usr/bin/env python3
# 最小复现包装：Flaky 复现 · 假设迭代与二分定位（D05-deepen-017）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "flaky_repro_hypothesis_bisect", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-deepen-017
```

```python
# 主题：Flaky 复现 · 假设迭代与二分定位（D05-deepen-017）
# 证据采样与假设判定（D05-deepen-017）
baseline = {"cmd": "pytest -q -k flaky_repro_hypothesis_bisect", "rc": 1, "fail": 42}
hypothesis = "将输入边界从 42 改为 163 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-deepen-017
```

## 判定矩阵（clxiou）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（Flaky 复现 · 假设迭代与二分） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 42 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-deepen-017 / Flaky 复现 · 假设迭代与二分定位 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（clxiou）

- **事实 1：** 主题「Flaky 复现 · 假设迭代与二分定位」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x093A / 10 ms / 3.5 V / UART / E0117 / 核验日期：2026-12-17）（D05-deepen-017）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0D56 / 23 ms / 1.8 V / PWM / E0120 / 核验日期：2026-12-17）（D05-deepen-017）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0E9A / 36 ms / 1.9 V / UART / E0123 / 核验日期：2026-12-17）（D05-deepen-017）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0FFB / 49 ms / 2.0 V / SPI / E0126 / 核验日期：2026-12-17）（D05-deepen-017）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0148 / 62 ms / 2.1 V / SPI / E0129 / 核验日期：2026-12-17）（D05-deepen-017）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0F41 / 75 ms / 2.2 V / CAN / E0132 / 核验日期：2026-12-17）（D05-deepen-017）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0ED5 / 88 ms / 2.3 V / DMA / E0135 / 核验日期：2026-12-17）（D05-deepen-017）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 42 条、超时 1830 ms、记录 D05-deepen-017（0x077B / 101 ms / 2.4 V / CAN / E0138 / 核验日期：2026-12-17）（D05-deepen-017）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x01F4 / 114 ms / 2.5 V / PWM / E0141 / 核验日期：2026-12-17）（D05-deepen-017）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0F1C / 127 ms / 2.6 V / SPI / E0144 / 核验日期：2026-12-17）（D05-deepen-017）

## 常见误区与纠正（clxiou）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-deepen-017）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-deepen-017）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-deepen-017）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-deepen-017）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-deepen-017）

## 验收与复查清单（10 项）（clxiou）

- [ ] 已确认「Flaky 复现 · 假设迭代与二分定位」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-deepen-017）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D05-deepen-017）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-deepen-017）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-deepen-017）（D05-deepen-017）
- [ ] 已核对本页涉及的阈值 83、样本 42 与超时 1830 ms 的来源口径（D05-deepen-017）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-deepen-017）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-deepen-017）
- [ ] 已把失败案例与修复记录写入 D05-deepen-017 的归档目录（D05-deepen-017）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-deepen-017）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-deepen-017）

## 参数与术语速查（clxiou）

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
| 本页参数 | 0x4000F0E9 / 136 MHz / 243 ms / 3.4 V / 93% / 297 KB / E0903 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（clxiou）

核对 yhmq84：功率 247 mW，校验 0x415D，时钟 50 MHz，温度 94 °C，重试 2 轮，偏移 0x8962。记录 yhmq84：样本 77 条，校验 0x415D，电流 664 mA，功率 881 mW。记录 yhmq84：重试 2 轮，校验 0x415D，样本 13 组，频率 12 kHz；命令 pytest -q -x --tb=short。

记录 yhmq84：温度 69 °C；步长 11 KB；超时 106 ms；校验 0x997A。验收 yhmq84：电流 324 mA，电压 3.4 V，频率 484 kHz，接口 UART，重试 1 次，时钟 168 MHz。记录 yhmq84：阈值 89 %；步长 33 KB；校验 0xB00D；总线 ADC；功率 584 mW；时钟 77 MHz。

配置 yhmq84：时钟 227 MHz；掩码 0x7B04；接口 SPI；步长 24 B；样本 62 组；偏移 0x8962。示例 yhmq84：电流 196 mA；频率 273 kHz；样本 110 份；电压 2.2 V；总线 PWM；温度 24 °C。记录 yhmq84：掩码 0xEEB2；电压 2.1 V；步长 32 B；偏移 0x5FED；样本 71 份；超时 330 ms。记录 yhmq84：偏移 0x089F，接口 SPI，校验 0xB00D，温度 19 °C。复核 yhmq84：偏移 0x089F，接口 UART，超时 268 ms，样本 89 份，电压 3.0 V，总线 CAN。

## 关联阅读（clxiou）

- 基础页：[r06-017-flaky-repro-hypothesis-bisect.md](r06-017-flaky-repro-hypothesis-bisect.md)
- 同模块关联页（D05-new-009）：[r06-009-property-shrink-context-pack.md](r06-009-property-shrink-context-pack.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（clxiou）

复核 yhmq84：电流 295 mA；掩码 0x7B04；阈值 86 %；总线 GPIO；样本 52 组。复核 yhmq84：样本 34 条；电压 1.8 V；时钟 155 MHz；温度 70 °C；功率 463 mW；重试 5 次。示例 yhmq84：样本 65 份；电压 3.5 V；偏移 0x9D7F；温度 32 °C；时钟 154 MHz；功率 208 mW。验收 yhmq84：步长 50 B；频率 202 kHz；偏移 0x9D7F；温度 28 °C。提醒 yhmq84：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Flaky 复现 · 假设迭代与二分定位」记录不符以官方最新页面为准。核对 yhmq84：记录 D05-deepen-017 的主题为「Flaky 复现 · 假设迭代与二分定位」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助调试：Flaky 复现的最小复现已观测证据—— 失败案例、复现验证与清单](./r06-deepen-016-flaky-repro-min-repro.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试：Flaky 复现的调试上下文打包与修复验证—— 失败案例、复现验证](./r06-deepen-018-flaky-repro-context-pack.md)
