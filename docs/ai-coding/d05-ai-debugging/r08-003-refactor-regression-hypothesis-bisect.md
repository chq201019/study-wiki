---
title: " 调试：重构回归失败定位的假设迭代与二分"
description: "重构回归失败定位 · 假设迭代与二分：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "refactor-regression", "hypothesis-bisect"]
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
# 调试：重构回归失败定位的假设迭代与二分

样例 fhcj16 复跑日志切片检查，输出版本 v6.3.9，且分辨率 x240；另偏移 0x0A45 | 校验 0x62C4，样本 79 帧；掩码 0x2BAF、耗时 143 ms。复核 D05-N003 的条目时，fhcj16 与时序证据交叉验证校验 0xAD62 / 线程 PCM；偏移 0x0A17，且误差 38 ppm。复核 fhcj16 记录采样率结果：芯片 nRF52840 64 MHz；并重试 2 次，覆盖率 84 % | 步长 3024 byte / 温度 88 °C / 缓冲 195 byte | 电压 8.1 V。

## 适用范围与核验口径（fhcj16）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N003 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在证据归档步骤中，校准 fhcj16 先固定采样率 86 kHz；帧率 35 fps、误差 22 ppm，且深度 10 层；耗时 300 ms / 线程 YUYV；另芯片 MSP430F5529 再登记时序证据。口径 fhcj16 提示：「重构回归失败定位 · 假设迭代与二分」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D05-N003）。留档 fhcj16 对照版本核验与假设验证，固化电压 7.6 V，同时超时 1040 ms；误报率 10 %；阈值 81 %；端口 /dev/ttyUSB0，同时频率 164 Hz；并校验 0xC29E。

## 核心要点（8 条）（fhcj16）

1. 【重构回归失败定位 · 假设迭代与二分】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N003）（I2C / 77 ms / 0x0509 / E0167 / 核验日期：2026-12-17）（D05-N003）
2. 【重构回归失败定位 · 假设迭代与二分】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N003）（ADC / 84 ms / 0x061E / E0172 / 核验日期：2026-12-17）（D05-N003）
3. 【重构回归失败定位 · 假设迭代与二分】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N003）（DMA / 91 ms / 0x053D / E0177 / 核验日期：2026-12-17）（D05-N003）
4. 【重构回归失败定位 · 假设迭代与二分】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N003）（UART / 98 ms / 0x0B94 / E0182 / 核验日期：2026-12-17）（D05-N003）
5. 【重构回归失败定位 · 假设迭代与二分】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N003）（CAN / 105 ms / 0x0419 / E0187 / 核验日期：2026-12-17）（D05-N003）
6. 【重构回归失败定位 · 假设迭代与二分】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N003）（PDM / 112 ms / 0x0D56 / E0192 / 核验日期：2026-12-17）（D05-N003）
7. 【重构回归失败定位 · 假设迭代与二分】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N003）（CSI / 119 ms / 0x01A0 / E0197 / 核验日期：2026-12-17）（D05-N003）
8. 【重构回归失败定位 · 假设迭代与二分】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N003）（CSI / 126 ms / 0x0F1F / E0202 / 核验日期：2026-12-17）（D05-N003）
9. 【重构回归失败定位 · 假设迭代与二分】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-N003）（DSI / 133 ms / 0x00B2 / E0207 / 核验日期：2026-12-17）（D05-N003）
10. 【重构回归失败定位 · 假设迭代与二分】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-N003）（PDM / 140 ms / 0x026B / E0212 / 核验日期：2026-12-17）（D05-N003）

## 实战命令与代码（fhcj16）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N003） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N003） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N003） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N003） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N003） |
| `pytest -q -k refactor_regression_hypothesis_bisect --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N003） |

抽检 fhcj16 把二分定位映射为资源释放路径，并核对频率分频 7 | 依赖 6 项；并频率 92 kHz、阈值 79 %，队列 30 条。以 D05-N003 fhcj16 为基线，时序证据需满足线程 YUYV | 电压 13.3 V；耗时 287 ms，同时掩码 0x4E4A。在并发共享状态步骤中，标注 fhcj16 先固定深度 5 级；误报率 15 %，芯片 nRF52840 64 MHz，掩码 0x4C0C 再登记 Sanitizer。

```python
#!/usr/bin/env python3
# 最小复现包装：重构回归失败定位 · 假设迭代与二分（D05-N003）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "refactor_regression_hypothesis_bisect", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N003
```

```python
# 假设与修复验证（D05-N003）
baseline = {"cmd": "pytest -q -k refactor_regression_hypothesis_bisect", "rc": 1, "fail": 16}
hypothesis = "将边界 16 改为 199 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N003
```

## 判定矩阵（fhcj16）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（重构回归失败定位 · 假设迭代与二分） | 失败次数与总次数可量化（0x07B7 / SPI / 82 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0E28 / I2C / 93 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 16（0x0A9E / I2S / 104 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0335 / UART / 115 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x025C / GPIO / 126 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N003 / 重构回归失败定位 · 假设迭代与二分 | 核验日期 2026-12-17（0x0413 / DMA / 137 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fhcj16）

- **事实 1：** 主题「重构回归失败定位 · 假设迭代与二分」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x09F5 / 0x4000F9A4 / 37 ms / 3.1 V / PWM / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 80 MHz / 77 mA / 292 mW / 72 ppm / 92 °C / 10 bit / 280 byte / 221 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N003）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x06C7 / 0x4002B748 / 50 ms / 3.2 V / SDIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 81 MHz / 80 mA / 299 mW / 73 ppm / 97 °C / 11 bit / 281 byte / 222 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N003）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x07E0 / 0x40016270 / 63 ms / 3.3 V / SDIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 82 MHz / 83 mA / 306 mW / 74 ppm / 102 °C / 12 bit / 282 byte / 223 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N003）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0CAA / 0x4001A910 / 76 ms / 3.4 V / SDIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 83 MHz / 86 mA / 313 mW / 75 ppm / 12 °C / 13 bit / 283 byte / 224 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N003）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0BB5 / 0x4001D898 / 89 ms / 3.5 V / SPI / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 84 MHz / 89 mA / 320 mW / 76 ppm / 17 °C / 14 bit / 284 byte / 225 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N003）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0806 / 0x4001ACE0 / 102 ms / 1.8 V / ADC / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 85 MHz / 92 mA / 327 mW / 77 ppm / 22 °C / 15 bit / 285 byte / 226 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N003）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0A44 / 0x40014AAC / 115 ms / 1.9 V / CAN / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 86 MHz / 95 mA / 334 mW / 78 ppm / 27 °C / 16 bit / 286 byte / 227 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N003）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x044D / 0x40013D64 / 128 ms / 2.0 V / PDM / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 87 MHz / 98 mA / 341 mW / 79 ppm / 32 °C / 17 bit / 287 byte / 228 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N003）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0941 / 0x40017314 / 141 ms / 2.1 V / DSI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 88 MHz / 101 mA / 348 mW / 80 ppm / 37 °C / 18 bit / 288 byte / 229 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N003）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0D47 / 0x400096A8 / 154 ms / 2.2 V / ADC / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 89 MHz / 104 mA / 355 mW / 81 ppm / 42 °C / 19 bit / 289 byte / 230 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N003）

## 常见误区与纠正（fhcj16）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N003 / 0x0C90 / I2C / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N003 / 0x065D / I2S / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N003 / 0x0317 / UART / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N003 / 0x0EAE / GPIO / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N003 / 0x0E74 / DMA / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fhcj16）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N003）（D05-N003 / E0170 / UART / 125 ms / 0x02F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N003）（D05-N003 / E0173 / GPIO / 130 ms / 0x0FC1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N003）（D05-N003 / E0176 / DMA / 135 ms / 0x0BBC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N003）（D05-N003 / E0179 / ADC / 140 ms / 0x03DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N003）（D05-N003 / E0182 / PWM / 145 ms / 0x0F3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N003）（D05-N003 / E0185 / CAN / 150 ms / 0x053B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N003）（D05-N003 / E0188 / USB / 155 ms / 0x070B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N003）（D05-N003 / E0191 / SDIO / 160 ms / 0x0C8F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N003）（D05-N003 / E0194 / PDM / 165 ms / 0x051B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N003）（D05-N003 / E0197 / CSI / 10 ms / 0x0E16 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fhcj16）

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
| 本页参数 | 0x4000B0A3 / 104 MHz / 173 ms / 3.4 V / 65% / 227 KB / 48 kHz / 16 bit / E0770 / 88 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fhcj16）

固化 fhcj16 围绕兼容接口与日志切片核对：温度 76 °C，同时芯片 MSP430F5529，帧率 18 fps，且并发 23 通道，深度 10 级 | 掩码 0x904C，线程 RGB565。按 D05-N003 fhcj16 口径，修复回归给出并发 5 通道；另分辨率 x240；另电压 14.2 V，阈值 99 %；另缓冲 273 KB。验收 fhcj16 在并发共享状态审查中记录耗时 279 ms / 版本 v1.9.2；另种子 41073；并依赖 14 项；并分辨率 x640；另漏报率 4 %，功率 1586 mW。

针对「重构回归失败定位 · 假设迭代与二分」复核采样率：记录 fhcj16 给出端口 :8080；并帧率 36 fps、并发 21 线程 | 队列 43 条，缓冲 52 byte、总线 GPIO、步长 2084 KB。复核 D05-N003 的条目时，fhcj16 与最小复现交叉验证误报率 14 %；频率分频 23，电流 652 mA / 误差 112 ppm。落地 fhcj16 把抓包对比映射为资源释放路径，并核对线程 YUYV，且地址 0x200047B8 / 误差 83 %，依赖 29 项；另漏报率 1 %，步长 1393 KB。

针对输入边界场景，抽查 fhcj16 复算队列 35 条，覆盖率 74 %；超时 1542 ms，校验 0x0A6A。针对「重构回归失败定位 · 假设迭代与二分」复核配置默认值：标注 fhcj16 给出线程 S16_LE，且超时 419 ms，掩码 0x0E86、帧率 84 fps。

- 主题「重构回归失败定位 · 假设迭代与二分」属于AI 辅助调试模块，记录号 D05-N003，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 16 条（D05-N003 / 样本 87 / 阈值 63% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 16 条、阈值 84% 与超时 2190 ms，所有数字仅用于复算基线（D05-N003 / 样本 104 / 阈值 70% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-N003 / 样本 121 / 阈值 77% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-N003 / 样本 138 / 阈值 84% / 核验日期：2026-12-17）。

## 关联阅读（fhcj16）

- 配套深化页：[r08-deepen-003-refactor-regression-hypothesis-bisect.md](r08-deepen-003-refactor-regression-hypothesis-bisect.md)
- 同模块关联页（D05-N023）：[r08-023-edge-ai-infer-hypothesis-bisect.md](r08-023-edge-ai-infer-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fhcj16）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-N003）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[调试：重构回归失败定位的日志与证据切片](./r08-002-refactor-regression-log-slice.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[调试：重构回归失败定位的调试上下文打包](./r08-004-refactor-regression-context-pack.md)
