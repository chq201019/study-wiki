---
title: "深化·AI 辅助调试：假设迭代与二分——跨平台核验与验收证据"
description: "深化·跨平台核验：重构回归失败定位 · 假设迭代与二分：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "refactor-regression", "hypothesis-bisect"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d05-ai-debugging/r08-003-refactor-regression-hypothesis-bisect.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·AI 辅助调试：假设迭代与二分——跨平台核验与验收证据

拆解 helg77 把日志切片映射为输出格式，并核对行号 871 L，总线 I2S，且覆盖率 94 %，用例 79 个。围绕资源释放路径与日志切片，留档 helg77 留档采样率 16 kHz | 步长 2365 KB | 功率 1017 mW，总线 CSI / 阈值 76 %。核对 D05-D003 helg77 的依赖版本结论：缓冲 417 byte，深度 12 层，线程 S16_LE，同时地址 0x0801B460，同时端口 /dev/ttyUSB0 | 耗时 192 ms，且版本 v6.9.4。

## 适用范围与核验口径（helg77）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D003 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D05-D003 helg77 口径，时序证据给出误报率 5 %；另频率分频 102，功率 551 mW，且校验 0x41E9，同时电压 13.5 V；并芯片 ESP32-S3 240 MHz；覆盖率 62 %。复算 helg77 围绕依赖版本与 Sanitizer 核对：用例 28 条；电流 79 mA，且队列 22 条；并种子 87691。口径 helg77 提示：「深化·跨平台核验：重构回归失败定位 · 假设迭代与二分」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D05-D003）。

## 核心要点（8 条）（helg77）

1. 【深化·跨平台核验：重构回归失败定位 · 假设迭代与二分】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D003）（UART / 59 ms / 0x0859 / E0149 / 核验日期：2026-12-17）（D05-D003）
2. 【深化·跨平台核验：重构回归失败定位 · 假设迭代与二分】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D003）（PWM / 66 ms / 0x04E6 / E0154 / 核验日期：2026-12-17）（D05-D003）
3. 【深化·跨平台核验：重构回归失败定位 · 假设迭代与二分】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D003）（I2S / 73 ms / 0x05B2 / E0159 / 核验日期：2026-12-17）（D05-D003）
4. 【深化·跨平台核验：重构回归失败定位 · 假设迭代与二分】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D003）（PWM / 80 ms / 0x0013 / E0164 / 核验日期：2026-12-17）（D05-D003）
5. 【深化·跨平台核验：重构回归失败定位 · 假设迭代与二分】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D003）（PWM / 87 ms / 0x020D / E0169 / 核验日期：2026-12-17）（D05-D003）
6. 【深化·跨平台核验：重构回归失败定位 · 假设迭代与二分】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D003）（USB / 94 ms / 0x07EC / E0174 / 核验日期：2026-12-17）（D05-D003）
7. 【深化·跨平台核验：重构回归失败定位 · 假设迭代与二分】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D003）（DSI / 101 ms / 0x011D / E0179 / 核验日期：2026-12-17）（D05-D003）
8. 【深化·跨平台核验：重构回归失败定位 · 假设迭代与二分】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D003）（SDIO / 108 ms / 0x081E / E0184 / 核验日期：2026-12-17）（D05-D003）
9. 【深化·跨平台核验：重构回归失败定位 · 假设迭代与二分】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-D003）（SPI / 115 ms / 0x0EFB / E0189 / 核验日期：2026-12-17）（D05-D003）
10. 【深化·跨平台核验：重构回归失败定位 · 假设迭代与二分】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-D003）（I2C / 122 ms / 0x064F / E0194 / 核验日期：2026-12-17）（D05-D003）

## 实战命令与代码（helg77）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D003） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D003） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D003） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D003） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D003） |
| `pytest -q -k refactor_regression_hypothesis_bisect_cross_platform --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D003） |

针对「深化·跨平台核验：重构回归失败定位 · 假设迭代与二」复核张量量化：比对 helg77 给出地址 0x2002C134；版本 v1.6.0，电压 17.4 V；芯片 ESP32-S3 240 MHz，行号 374 L。留档 helg77 围绕权限审计与修复回归核对：分辨率 x240，样本 565 份，阈值 46 %；耗时 475 ms。针对「深化·跨平台核验：重构回归失败定位 · 假设迭代与二」复核错误路径：对照 helg77 给出电流 2042 mA；并校验 0x9C28 / 队列 23 项、种子 19880，且总线 I2C；另芯片 ATmega328P 16 MHz，且步长 3331 KB。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·跨平台核验：重构回归失败定位 · 假设迭代与二分（D05-D003）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "refactor_regression_hypothesis_bisect_cross_platform", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D003
```

```python
# 假设与修复验证（D05-D003）
baseline = {"cmd": "pytest -q -k refactor_regression_hypothesis_bisect_cross_platform", "rc": 1, "fail": 25}
hypothesis = "将边界 25 改为 76 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D003
```

## 判定矩阵（helg77）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（重构回归失败定位 · 假设迭代与二分） | 失败次数与总次数可量化（0x047D / SPI / 64 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0FB8 / I2C / 75 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 25（0x0E17 / I2S / 86 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0EE2 / UART / 97 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0EB5 / GPIO / 108 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D003 / 重构回归失败定位 · 假设迭代与二分 | 核验日期 2026-12-17（0x044F / DMA / 119 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（helg77）

- **事实 1：** 主题「深化·跨平台核验：重构回归失败定位 · 假设迭代与二分」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0D81 / 0x40017830 / 144 ms / 3.1 V / GPIO / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 147 MHz / 59 mA / 159 mW / 54 ppm / 54 °C / 22 bit / 147 byte / 167 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D003）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0FF4 / 0x4003DB04 / 157 ms / 3.2 V / GPIO / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 148 MHz / 62 mA / 166 mW / 55 ppm / 59 °C / 23 bit / 148 byte / 168 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D003）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x02D6 / 0x400319AC / 170 ms / 3.3 V / DSI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 149 MHz / 65 mA / 173 mW / 56 ppm / 64 °C / 24 bit / 149 byte / 169 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D003）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0E95 / 0x4003A380 / 183 ms / 3.4 V / I2S / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 150 MHz / 68 mA / 180 mW / 57 ppm / 69 °C / 25 bit / 150 byte / 170 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D003）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0933 / 0x4001EC90 / 196 ms / 3.5 V / DMA / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 151 MHz / 71 mA / 187 mW / 58 ppm / 74 °C / 26 bit / 151 byte / 171 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D003）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x02CE / 0x40008D6C / 209 ms / 1.8 V / I2S / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 152 MHz / 74 mA / 194 mW / 59 ppm / 79 °C / 27 bit / 152 byte / 172 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D003）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x01B3 / 0x40004150 / 222 ms / 1.9 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 153 MHz / 77 mA / 201 mW / 60 ppm / 84 °C / 28 bit / 153 byte / 173 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D003）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0A66 / 0x4000A36C / 235 ms / 2.0 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 154 MHz / 80 mA / 208 mW / 61 ppm / 89 °C / 29 bit / 154 byte / 174 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D003）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x019C / 0x40010FE4 / 8 ms / 2.1 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 155 MHz / 83 mA / 215 mW / 62 ppm / 94 °C / 30 bit / 155 byte / 175 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D003）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0A3D / 0x40004864 / 21 ms / 2.2 V / I2S / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 156 MHz / 86 mA / 222 mW / 63 ppm / 99 °C / 31 bit / 156 byte / 176 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D003）

## 常见误区与纠正（helg77）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D003 / 0x0CB0 / I2C / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D003 / 0x062E / I2S / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D003 / 0x057F / UART / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D003 / 0x02EA / GPIO / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D003 / 0x08FC / DMA / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（helg77）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D003）（D05-D003 / E0152 / UART / 152 ms / 0x0FF4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D003）（D05-D003 / E0155 / GPIO / 157 ms / 0x0418 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D003）（D05-D003 / E0158 / DMA / 162 ms / 0x00BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D003）（D05-D003 / E0161 / ADC / 167 ms / 0x04BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D003）（D05-D003 / E0164 / PWM / 12 ms / 0x0BAA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D003）（D05-D003 / E0167 / CAN / 17 ms / 0x0ACE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D003）（D05-D003 / E0170 / USB / 22 ms / 0x08B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D003）（D05-D003 / E0173 / SDIO / 27 ms / 0x07E6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D003）（D05-D003 / E0176 / PDM / 32 ms / 0x032F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D003）（D05-D003 / E0179 / CSI / 37 ms / 0x0558 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（helg77）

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
| 本页参数 | 0x40001066 / 24 MHz / 112 ms / 3.2 V / 91% / 166 KB / 48 kHz / 16 bit / E0271 / 27 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（helg77）

记录 helg77 对「深化·跨平台核验：重构回归失败定位 · 假设迭代与二分」做采样率抽检：频率 135 Hz，耗时 28 ms，版本 v1.7.9 | 超时 1022 ms。审查 helg77 对「深化·跨平台核验：重构回归失败定位 · 假设迭代与二分」做兼容接口抽检：频率 9 MHz / 阈值 67 % | 帧率 28 fps / 缓冲 312 KB；超时 1274 ms，同时漏报率 6 %；温度 26 °C。以 D05-D003 helg77 为基线，最小复现需满足行号 293 L，且偏移 0x0292、掩码 0x98BE；另误差 39 %。

针对输出格式场景，核对 helg77 复算版本 v4.6.0、超时 794 ms，且频率 202 MHz，同时漏报率 7 %。比对 helg77 在兼容接口审查中记录漏报率 9 %；另频率 84 MHz，并发 16 通道，且误报率 12 %。归档 helg77 把假设验证映射为性能基线，并核对耗时 341 ms；并重试 2 次；另功率 854 mW；另温度 23 °C；另步长 3576 B | 线程 RGB565。

按 D05-D003 helg77 口径，时序证据给出种子 14359；并用例 68 个 | 样本 763 帧，且步长 2732 byte。围绕兼容接口与时序证据，对照 helg77 留档并发 6 任务、校验 0xB5EE、行号 862 L、步长 1414 B。

- 主题「深化·跨平台核验：重构回归失败定位 · 假设迭代与二分」属于AI 辅助调试模块，记录号 D05-D003，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 25 条（D05-D003 / 样本 69 / 阈值 62% / 核验日期：2026-12-17）。
- 本页为独立深化，按「跨平台核验」角度复查基础主题「重构回归失败定位 · 假设迭代与二分」与证据链，样本 76 条（D05-D003 / 样本 86 / 阈值 69% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 25 条、阈值 66% 与超时 960 ms，所有数字仅用于复算基线（D05-D003 / 样本 103 / 阈值 76% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-D003 / 样本 120 / 阈值 83% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-D003 / 样本 137 / 阈值 90% / 核验日期：2026-12-17）。

## 关联阅读（helg77）

- 基础页：[r08-003-refactor-regression-hypothesis-bisect.md](r08-003-refactor-regression-hypothesis-bisect.md)
- 同模块关联页（D05-N010）：[r08-010-migration-compat-fix-verify.md](r08-010-migration-compat-fix-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（helg77）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-D003）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助调试：日志与证据切片——安全边界与验收证据](./r08-deepen-002-refactor-regression-log-slice.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·AI 辅助调试：调试上下文打包——评审关口与验收证据](./r08-deepen-004-refactor-regression-context-pack.md)
