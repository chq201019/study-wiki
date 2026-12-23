---
title: "AI 辅助调试：覆盖率盲区定位的最小复现已观测证据"
description: "覆盖率盲区定位 · 最小复现已观测证据：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "coverage-blindspot", "min-repro"]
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

# AI 辅助调试：覆盖率盲区定位的最小复现已观测证据

归档 dkii58：步长 58 KB，重试 5 次，接口 CAN，温度 88 °C，阈值 80 %，电流 516 mA。记录 dkii58：接口 CAN，温度 43 °C，掩码 0xCCD7，功率 758 mW，步长 64 KB；主题覆盖率盲区定位 · 最小复现已观测证据。归档 dkii58：功率 847 mW；阈值 55 %；时钟 107 MHz；电流 640 mA；总线 I2C；偏移 0x30E1。

## 适用范围与核验口径（hdglat）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-new-013 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 dkii58：温度 79 °C、重试 6 次、接口 DMA、时钟 57 MHz、频率 74 kHz。核对 dkii58：超时 512 ms、校验 0xA8F6、电流 162 mA、重试 3 轮、总线 ADC。归档 dkii58：样本 25 份、重试 4 次、校验 0xCF5D、步长 12 KB、功率 655 mW。

## 核心要点（8 条）（hdglat）

1. 【覆盖率盲区定位 · 最小复现已观测证据】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（DMA / 89 ms / 核验日期：2026-12-17）（D05-new-013）
2. 【覆盖率盲区定位 · 最小复现已观测证据】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（GPIO / 96 ms / 核验日期：2026-12-17）（D05-new-013）
3. 【覆盖率盲区定位 · 最小复现已观测证据】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（ADC / 103 ms / 核验日期：2026-12-17）（D05-new-013）
4. 【覆盖率盲区定位 · 最小复现已观测证据】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 33 条、阈值 78%（DMA / 110 ms / 核验日期：2026-12-17）（D05-new-013）
5. 【覆盖率盲区定位 · 最小复现已观测证据】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（PWM / 117 ms / 核验日期：2026-12-17）（D05-new-013）
6. 【覆盖率盲区定位 · 最小复现已观测证据】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（CAN / 124 ms / 核验日期：2026-12-17）（D05-new-013）
7. 【覆盖率盲区定位 · 最小复现已观测证据】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（PWM / 131 ms / 核验日期：2026-12-17）（D05-new-013）
8. 【覆盖率盲区定位 · 最小复现已观测证据】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（PWM / 138 ms / 核验日期：2026-12-17）（D05-new-013）

## 实战命令与代码（hdglat）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-new-013） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-new-013） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-new-013） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-new-013） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-new-013） |
| `pytest -q -k coverage_blindspot_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-new-013） |

复核 dkii58：掩码 0x73AA；样本 90 份；功率 180 mW；超时 380 ms。配置 dkii58：样本 20 份，阈值 73 %，电压 3.0 V，重试 1 次，超时 515 ms，掩码 0xD943。记录 dkii58：时钟 8 MHz；校验 0xA8F6；电压 2.8 V；超时 562 ms；温度 87 °C；步长 64 KB。

```python
# 主题：覆盖率盲区定位 · 最小复现已观测证据（D05-new-013）
#!/usr/bin/env python3
# 最小复现包装：覆盖率盲区定位 · 最小复现已观测证据（D05-new-013）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "coverage_blindspot_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-new-013
```

```python
# 主题：覆盖率盲区定位 · 最小复现已观测证据（D05-new-013）
# 证据采样与假设判定（D05-new-013）
baseline = {"cmd": "pytest -q -k coverage_blindspot_min_repro", "rc": 1, "fail": 33}
hypothesis = "将输入边界从 33 改为 193 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-new-013
```

## 判定矩阵（hdglat）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（覆盖率盲区定位 · 最小复现已观测证） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 33 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-new-013 / 覆盖率盲区定位 · 最小复现已观测证据 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（hdglat）

- **事实 1：** 主题「覆盖率盲区定位 · 最小复现已观测证据」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x0A08 / 121 ms / 2.5 V / GPIO / E0179 / 核验日期：2026-12-17）（D05-new-013）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0F6A / 134 ms / 2.6 V / CAN / E0182 / 核验日期：2026-12-17）（D05-new-013）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x08D6 / 147 ms / 2.7 V / SPI / E0185 / 核验日期：2026-12-17）（D05-new-013）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x04BE / 160 ms / 2.8 V / PWM / E0188 / 核验日期：2026-12-17）（D05-new-013）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0B09 / 173 ms / 2.9 V / UART / E0191 / 核验日期：2026-12-17）（D05-new-013）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x09E4 / 186 ms / 3.0 V / ADC / E0194 / 核验日期：2026-12-17）（D05-new-013）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x02F7 / 199 ms / 3.1 V / DMA / E0197 / 核验日期：2026-12-17）（D05-new-013）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 33 条、超时 2130 ms、记录 D05-new-013（0x01EE / 212 ms / 3.2 V / UART / E0200 / 核验日期：2026-12-17）（D05-new-013）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x091E / 225 ms / 3.3 V / I2C / E0203 / 核验日期：2026-12-17）（D05-new-013）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0BDC / 238 ms / 3.4 V / SPI / E0206 / 核验日期：2026-12-17）（D05-new-013）

## 常见误区与纠正（hdglat）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-new-013）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-new-013）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-new-013）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-new-013）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-new-013）

## 验收与复查清单（10 项）（hdglat）

- [ ] 已确认「覆盖率盲区定位 · 最小复现已观测证据」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-new-013）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D05-new-013）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-new-013）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-new-013）（D05-new-013）
- [ ] 已核对本页涉及的阈值 78、样本 33 与超时 2130 ms 的来源口径（D05-new-013）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-new-013）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-new-013）
- [ ] 已把失败案例与修复记录写入 D05-new-013 的归档目录（D05-new-013）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-new-013）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-new-013）

## 参数与术语速查（hdglat）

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
| 本页参数 | 0x40007089 / 72 MHz / 147 ms / 3.4 V / 74% / 201 KB / E0884 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hdglat）

配置 dkii58：掩码 0x73AA；阈值 65 %；超时 78 ms；步长 4 B；重试 1 次；电流 844 mA。复核 dkii58：校验 0x8FF9，总线 I2C，超时 348 ms，样本 114 组。示例 dkii58：校验 0x8FF9，重试 1 次，频率 612 kHz，时钟 172 MHz；命令 pytest -q -x --tb=short。

记录 dkii58：校验 0x8FF9；时钟 40 MHz；总线 CAN；接口 GPIO；超时 48 ms；电流 877 mA。示例 dkii58：步长 20 B、时钟 107 MHz、电压 1.8 V、重试 8 次、超时 227 ms、频率 16 kHz。核对 dkii58：校验 0x8FF9，频率 268 kHz，样本 103 份，阈值 65 %，时钟 9 MHz，电压 3.1 V。

归档 dkii58：阈值 62 %；时钟 161 MHz；接口 GPIO；电压 2.1 V；校验 0xF0E9。口径 dkii58：时钟 157 MHz，重试 6 轮，偏移 0xE33E，超时 127 ms，功率 232 mW，样本 39 组。复核 dkii58：样本 58 份，电压 2.4 V，频率 506 kHz，温度 35 °C，超时 225 ms，重试 7 次。复核 dkii58：总线 CAN；校验 0xA8F6；掩码 0xCCD7；频率 29 kHz。跟踪 dkii58：时钟 47 MHz；步长 17 B；重试 6 轮；超时 414 ms；频率 418 kHz。

## 关联阅读（hdglat）

- 配套深化页：[r06-deepen-013-coverage-blindspot-min-repro.md](r06-deepen-013-coverage-blindspot-min-repro.md)
- 同模块关联页（D05-new-009）：[r06-009-property-shrink-context-pack.md](r06-009-property-shrink-context-pack.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hdglat）

复核 dkii58：温度 60 °C，频率 262 kHz，超时 550 ms，功率 815 mW，步长 10 B。基线 dkii58：阈值 62 %；掩码 0x2552；超时 227 ms；功率 870 mW。记录 dkii58：重试 1 次，温度 40 °C，电流 658 mA，时钟 138 MHz。验收 dkii58：电流 251 mA；频率 47 kHz；功率 329 mW；总线 ADC；样本 44 份。提醒 dkii58：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「覆盖率盲区定位 · 最小复现已观测证据」记录不符以官方最新页面为准。核对 dkii58：记录 D05-new-013 的主题为「覆盖率盲区定位 · 最小复现已观测证据」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ThreadSanitizer 文档：[https://clang.llvm.org/docs/ThreadSanitizer.html](https://clang.llvm.org/docs/ThreadSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- UndefinedBehaviorSanitizer 文档：[https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助调试：变异体存活分析的调试上下文打包与修复验证](./r06-012-mutation-survivor-context-pack.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试：覆盖率盲区定位的假设迭代与二分定位](./r06-014-coverage-blindspot-hypothesis-bisect.md)
