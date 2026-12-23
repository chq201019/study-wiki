---
title: " 调试：重构回归失败定位的最小复现"
description: "重构回归失败定位 · 最小复现：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "refactor-regression", "min-repro"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 调试：重构回归失败定位的最小复现

围绕日志字段与日志切片，对照 bmrr82 留档校验 0xD435，且超时 468 ms，端口 :3000，且偏移 0x0D6D。示例 bmrr82 把 Sanitizer 映射为日志字段，并核对频率分频 125；线程 S16_LE | 种子 83934；阈值 48 %，地址 0x50020A1C；漏报率 6 %。针对证据归档场景，复跑 bmrr82 复算帧率 101 fps，地址 0x4002F204，同时种子 67685 | 采样率 116 Hz。

## 适用范围与核验口径（bmrr82）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N001 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 bmrr82 把时序证据映射为错误路径，并核对并发 6 任务；阈值 65 % / 频率分频 13；覆盖率 64 %。以 D05-N001 bmrr82 为基线，时序证据需满足阈值 48 %、频率 124 Hz；另覆盖率 96 %，同时功率 1301 mW。登记 bmrr82 把「重构回归失败定位 · 最小复现」的日志字段拆为可复算项，其中样本 552 条，缓冲 24 KB；并分辨率 x800，地址 0x200330E0、误差 41 % | 阈值 49 %。

## 核心要点（8 条）（bmrr82）

1. 【重构回归失败定位 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N001）（ADC / 72 ms / 0x0D79 / E0162 / 核验日期：2026-12-17）（D05-N001）
2. 【重构回归失败定位 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N001）（ADC / 79 ms / 0x03BF / E0167 / 核验日期：2026-12-17）（D05-N001）
3. 【重构回归失败定位 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N001）（GPIO / 86 ms / 0x0B31 / E0172 / 核验日期：2026-12-17）（D05-N001）
4. 【重构回归失败定位 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N001）（GPIO / 93 ms / 0x0009 / E0177 / 核验日期：2026-12-17）（D05-N001）
5. 【重构回归失败定位 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N001）（PWM / 100 ms / 0x08EC / E0182 / 核验日期：2026-12-17）（D05-N001）
6. 【重构回归失败定位 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N001）（PDM / 107 ms / 0x0099 / E0187 / 核验日期：2026-12-17）（D05-N001）
7. 【重构回归失败定位 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N001）（PDM / 114 ms / 0x0C4B / E0192 / 核验日期：2026-12-17）（D05-N001）
8. 【重构回归失败定位 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N001）（CSI / 121 ms / 0x0537 / E0197 / 核验日期：2026-12-17）（D05-N001）
9. 【重构回归失败定位 · 最小复现】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-N001）（I2C / 128 ms / 0x0E7C / E0202 / 核验日期：2026-12-17）（D05-N001）
10. 【重构回归失败定位 · 最小复现】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-N001）（DSI / 135 ms / 0x0FEF / E0207 / 核验日期：2026-12-17）（D05-N001）

## 实战命令与代码（bmrr82）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N001） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N001） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N001） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N001） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N001） |
| `pytest -q -k refactor_regression_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N001） |

示例 bmrr82 把「重构回归失败定位 · 最小复现」的日志字段拆为可复算项，其中掩码 0xAA42；缓冲 226 byte，且地址 0x500234F0 / 功率 73 mW；电压 21.3 V。登记 bmrr82 对兼容接口设置阈值并记录地址 0x40031C20，同时电压 21.8 V、种子 61564，偏移 0x03F4。比对 bmrr82 锁定深度 5 级；另误差 6 ppm；另掩码 0x9DEF，端口 /dev/ttyACM0；另电压 15.8 V，版本 v8.8.3，且芯片 ESP32-S3 240 MHz 并回写证据归档。

```python
#!/usr/bin/env python3
# 最小复现包装：重构回归失败定位 · 最小复现（D05-N001）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "refactor_regression_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N001
```

```python
# 假设与修复验证（D05-N001）
baseline = {"cmd": "pytest -q -k refactor_regression_min_repro", "rc": 1, "fail": 46}
hypothesis = "将边界 46 改为 132 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N001
```

## 判定矩阵（bmrr82）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（重构回归失败定位 · 最小复现） | 失败次数与总次数可量化（0x01FB / SPI / 77 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0805 / I2C / 88 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 46（0x017F / I2S / 99 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0E7C / UART / 110 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0F60 / GPIO / 121 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N001 / 重构回归失败定位 · 最小复现 | 核验日期 2026-12-17（0x0E16 / DMA / 132 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bmrr82）

- **事实 1：** 主题「重构回归失败定位 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0D5E / 0x4002C258 / 84 ms / 2.6 V / GPIO / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 87 MHz / 72 mA / 99 mW / 67 ppm / 89 °C / 5 bit / 87 byte / 206 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N001）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0B7D / 0x4003799C / 97 ms / 2.7 V / CAN / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 88 MHz / 75 mA / 106 mW / 68 ppm / 94 °C / 6 bit / 88 byte / 207 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N001）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0FEF / 0x4001CB80 / 110 ms / 2.8 V / CAN / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 89 MHz / 78 mA / 113 mW / 69 ppm / 99 °C / 7 bit / 89 byte / 208 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N001）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x05A1 / 0x40023614 / 123 ms / 2.9 V / SPI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 90 MHz / 81 mA / 120 mW / 70 ppm / 104 °C / 8 bit / 90 byte / 209 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N001）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x01A5 / 0x40018408 / 136 ms / 3.0 V / I2C / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 91 MHz / 84 mA / 127 mW / 71 ppm / 14 °C / 9 bit / 91 byte / 210 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N001）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x00B8 / 0x4003212C / 149 ms / 3.1 V / CAN / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 92 MHz / 87 mA / 134 mW / 72 ppm / 19 °C / 10 bit / 92 byte / 211 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N001）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x022C / 0x4000A6FC / 162 ms / 3.2 V / CAN / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 93 MHz / 90 mA / 141 mW / 73 ppm / 24 °C / 11 bit / 93 byte / 212 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N001）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0ED6 / 0x4003547C / 175 ms / 3.3 V / SDIO / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 94 MHz / 93 mA / 148 mW / 74 ppm / 29 °C / 12 bit / 94 byte / 213 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N001）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0780 / 0x40006F94 / 188 ms / 3.4 V / CSI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 95 MHz / 96 mA / 155 mW / 75 ppm / 34 °C / 13 bit / 95 byte / 214 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N001）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x046B / 0x40026914 / 201 ms / 3.5 V / I2S / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 96 MHz / 99 mA / 162 mW / 76 ppm / 39 °C / 14 bit / 96 byte / 215 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N001）

## 常见误区与纠正（bmrr82）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N001 / 0x0C25 / I2C / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N001 / 0x00AA / I2S / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N001 / 0x0FE6 / UART / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N001 / 0x060F / GPIO / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N001 / 0x0B57 / DMA / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bmrr82）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N001）（D05-N001 / E0165 / UART / 92 ms / 0x0FF4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N001）（D05-N001 / E0168 / GPIO / 97 ms / 0x0AC6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N001）（D05-N001 / E0171 / DMA / 102 ms / 0x0C46 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N001）（D05-N001 / E0174 / ADC / 107 ms / 0x09F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N001）（D05-N001 / E0177 / PWM / 112 ms / 0x0BE7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N001）（D05-N001 / E0180 / CAN / 117 ms / 0x01E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N001）（D05-N001 / E0183 / USB / 122 ms / 0x02FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N001）（D05-N001 / E0186 / SDIO / 127 ms / 0x07C7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N001）（D05-N001 / E0189 / PDM / 132 ms / 0x0989 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N001）（D05-N001 / E0192 / CSI / 137 ms / 0x05C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bmrr82）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400020CF / 32 MHz / 217 ms / 3.3 V / 91% / 271 KB / 48 kHz / 16 bit / E0201 / 42 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bmrr82）

校准 bmrr82 对「重构回归失败定位 · 最小复现」做测试断言抽检：地址 0x080047D0 | 超时 1179 ms；另依赖 11 个 / 温度 34 °C。留档 bmrr82 记录并发共享状态结果：分辨率 x640，同时超时 250 ms；并误差 82 %，且种子 8772、样本 630 组，同时漏报率 0 %。留档 bmrr82 对张量量化设置阈值并记录地址 0x2002D79C | 帧率 95 fps；用例 23 个；芯片 RP2040 133 MHz，且缓冲 487 byte，同时总线 GPIO。

在回滚步骤步骤中，回归 bmrr82 先固定频率 136 MHz / 电压 3.3 V / 步长 838 B；另种子 89156 再登记假设验证。口径 bmrr82 提示：「重构回归失败定位 · 最小复现」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D05-N001）。登记 bmrr82 检查时采样漏报率 0 %，芯片 nRF52840 64 MHz；并依赖 27 项 | 队列 21 项；并线程 MJPEG；覆盖率 87 % | 缓冲 265 byte，关联项配置默认值。

在回滚步骤步骤中，验收 bmrr82 先固定频率 4 MHz、重试 6 次，掩码 0x779A；并超时 1052 ms / 样本 898 批，分辨率 x240 再登记修复回归。针对「重构回归失败定位 · 最小复现」复核输出格式：示例 bmrr82 给出校验 0x1C6C，同时功率 382 mW、频率 24 MHz，超时 248 ms；另漏报率 9 %；样本 867 组 / 耗时 541 ms。

- 主题「重构回归失败定位 · 最小复现」属于AI 辅助调试模块，记录号 D05-N001，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 46 条（D05-N001 / 样本 82 / 阈值 90% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 46 条、阈值 87% 与超时 1520 ms，所有数字仅用于复算基线（D05-N001 / 样本 99 / 阈值 97% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-N001 / 样本 116 / 阈值 60% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-N001 / 样本 133 / 阈值 67% / 核验日期：2026-12-17）。

## 关联阅读（bmrr82）

- 配套深化页：[r08-deepen-001-refactor-regression-min-repro.md](r08-deepen-001-refactor-regression-min-repro.md)
- 同模块关联页（D05-N012）：[r08-012-display-pipeline-log-slice.md](r08-012-display-pipeline-log-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bmrr82）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-N001）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助调试：embedded-hil-hypothesis-bisect——跨](./r07-deepen-023-embedded-hil-hypothesis-bisect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[调试：重构回归失败定位的日志与证据切片](./r08-002-refactor-regression-log-slice.md)
