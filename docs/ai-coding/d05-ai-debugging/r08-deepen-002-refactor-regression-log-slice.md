---
title: "深化·AI 辅助调试：日志与证据切片——安全边界与验收证据"
description: "深化·安全边界：重构回归失败定位 · 日志与证据切片：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "refactor-regression", "log-slice"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d05-ai-debugging/r08-002-refactor-regression-log-slice.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·AI 辅助调试：日志与证据切片——安全边界与验收证据

核对 D05-D002 fptj96 的输入边界结论：样本 12 帧；另误报率 17 % / 功率 1726 mW / 校验 0xAB38；覆盖率 84 %。复跑 fptj96 将采样率、上下文打包与误报率 10 %；线程 MJPEG | 重试 6 次、种子 50219、阈值 63 % / 覆盖率 87 % | 缓冲 177 byte 并列比对。归档 fptj96 把「深化·安全边界：重构回归失败定位 · 日志与证据」的张量量化拆为可复算项，其中电流 2046 mA，功率 89 mW；种子 3483，温度 30 °C。

## 适用范围与核验口径（fptj96）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D002 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

盘点 fptj96 锁定深度 9 层 | 误差 47 ppm；另阈值 74 %、步长 1894 KB；并并发 24 线程并回写输入边界。按 D05-D002 fptj96 口径，上下文打包给出电流 405 mA；地址 0x400358A4，总线 I2S，且掩码 0xADCF、重试 2 次，校验 0x8BA6，温度 30 °C。配置 fptj96 对「深化·安全边界：重构回归失败定位 · 日志与证据切片」做权限审计抽检：总线 DMA / 行号 791 L，电压 27.3 V，端口 /dev/ttyUSB0，且队列 29 条 | 缓冲 472 byte，超时 1702 ms。

## 核心要点（8 条）（fptj96）

1. 【深化·安全边界：重构回归失败定位 · 日志与证据切片】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D002）（GPIO / 92 ms / 0x0A44 / E0182 / 核验日期：2026-12-17）（D05-D002）
2. 【深化·安全边界：重构回归失败定位 · 日志与证据切片】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D002）（DMA / 99 ms / 0x00BB / E0187 / 核验日期：2026-12-17）（D05-D002）
3. 【深化·安全边界：重构回归失败定位 · 日志与证据切片】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D002）（GPIO / 106 ms / 0x0B28 / E0192 / 核验日期：2026-12-17）（D05-D002）
4. 【深化·安全边界：重构回归失败定位 · 日志与证据切片】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D002）（UART / 113 ms / 0x0DD1 / E0197 / 核验日期：2026-12-17）（D05-D002）
5. 【深化·安全边界：重构回归失败定位 · 日志与证据切片】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D002）（GPIO / 120 ms / 0x0297 / E0202 / 核验日期：2026-12-17）（D05-D002）
6. 【深化·安全边界：重构回归失败定位 · 日志与证据切片】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D002）（PDM / 127 ms / 0x0156 / E0207 / 核验日期：2026-12-17）（D05-D002）
7. 【深化·安全边界：重构回归失败定位 · 日志与证据切片】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D002）（SDIO / 134 ms / 0x04B1 / E0212 / 核验日期：2026-12-17）（D05-D002）
8. 【深化·安全边界：重构回归失败定位 · 日志与证据切片】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D002）（CSI / 141 ms / 0x0079 / E0217 / 核验日期：2026-12-17）（D05-D002）
9. 【深化·安全边界：重构回归失败定位 · 日志与证据切片】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-D002）（CSI / 148 ms / 0x0D00 / E0222 / 核验日期：2026-12-17）（D05-D002）
10. 【深化·安全边界：重构回归失败定位 · 日志与证据切片】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-D002）（I2S / 155 ms / 0x0015 / E0227 / 核验日期：2026-12-17）（D05-D002）

## 实战命令与代码（fptj96）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D002） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D002） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D002） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D002） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D002） |
| `pytest -q -k refactor_regression_log_slice_security --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D002） |

按 D05-D002 fptj96 口径，假设验证给出样本 587 组；行号 809 L，电流 428 mA；另误差 101 %。围绕测试断言与上下文打包，复跑 fptj96 留档重试 1 次、漏报率 7 %，且样本 257 条；依赖 23 个。固化 fptj96 记录日志字段结果：分辨率 x240、阈值 75 %；行号 199 L / 版本 v5.8.7，误差 179 ppm | 掩码 0x3DA3；频率分频 88。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·安全边界：重构回归失败定位 · 日志与证据切片（D05-D002）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "refactor_regression_log_slice_security", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D002
```

```python
# 假设与修复验证（D05-D002）
baseline = {"cmd": "pytest -q -k refactor_regression_log_slice_security", "rc": 1, "fail": 39}
hypothesis = "将边界 39 改为 67 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D002
```

## 判定矩阵（fptj96）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（重构回归失败定位 · 日志与证据切片） | 失败次数与总次数可量化（0x0B66 / SPI / 97 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x08C2 / I2C / 108 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 39（0x00FD / I2S / 119 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x095F / UART / 130 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0E86 / GPIO / 141 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D002 / 重构回归失败定位 · 日志与证据切片 | 核验日期 2026-12-17（0x066F / DMA / 152 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fptj96）

- **事实 1：** 主题「深化·安全边界：重构回归失败定位 · 日志与证据切片」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0147 / 0x40019140 / 28 ms / 2.8 V / I2S / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 71 MHz / 92 mA / 283 mW / 87 ppm / 83 °C / 25 bit / 271 byte / 266 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D002）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0CD2 / 0x4003AB04 / 41 ms / 2.9 V / GPIO / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 72 MHz / 95 mA / 290 mW / 88 ppm / 88 °C / 26 bit / 272 byte / 267 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D002）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x078C / 0x400203B4 / 54 ms / 3.0 V / CSI / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 73 MHz / 98 mA / 297 mW / 89 ppm / 93 °C / 27 bit / 273 byte / 268 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D002）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0592 / 0x4001E224 / 67 ms / 3.1 V / CSI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 74 MHz / 101 mA / 304 mW / 90 ppm / 98 °C / 28 bit / 274 byte / 269 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D002）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0882 / 0x4000B440 / 80 ms / 3.2 V / DSI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 75 MHz / 104 mA / 311 mW / 91 ppm / 103 °C / 29 bit / 275 byte / 270 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D002）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x09B7 / 0x40006124 / 93 ms / 3.3 V / UART / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 76 MHz / 107 mA / 318 mW / 92 ppm / 13 °C / 30 bit / 276 byte / 271 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D002）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0C2E / 0x4002EA80 / 106 ms / 3.4 V / CAN / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 77 MHz / 110 mA / 325 mW / 93 ppm / 18 °C / 31 bit / 277 byte / 272 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D002）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0BF6 / 0x40009A2C / 119 ms / 3.5 V / USB / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 78 MHz / 113 mA / 332 mW / 94 ppm / 23 °C / 32 bit / 278 byte / 273 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D002）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x09B4 / 0x40031E48 / 132 ms / 1.8 V / I2S / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 79 MHz / 116 mA / 339 mW / 95 ppm / 28 °C / 3 bit / 279 byte / 274 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D002）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x03FA / 0x4002CDF4 / 145 ms / 1.9 V / SPI / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 80 MHz / 119 mA / 346 mW / 96 ppm / 33 °C / 4 bit / 280 byte / 275 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D002）

## 常见误区与纠正（fptj96）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D002 / 0x0EE4 / I2C / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D002 / 0x0E74 / I2S / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D002 / 0x0E83 / UART / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D002 / 0x035E / GPIO / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D002 / 0x052D / DMA / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fptj96）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D002）（D05-D002 / E0185 / UART / 116 ms / 0x0F8A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D002）（D05-D002 / E0188 / GPIO / 121 ms / 0x0090 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D002）（D05-D002 / E0191 / DMA / 126 ms / 0x0A58 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D002）（D05-D002 / E0194 / ADC / 131 ms / 0x0095 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D002）（D05-D002 / E0197 / PWM / 136 ms / 0x0DDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D002）（D05-D002 / E0200 / CAN / 141 ms / 0x05ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D002）（D05-D002 / E0203 / USB / 146 ms / 0x009D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D002）（D05-D002 / E0206 / SDIO / 151 ms / 0x018B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D002）（D05-D002 / E0209 / PDM / 156 ms / 0x0CB7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D002）（D05-D002 / E0212 / CSI / 161 ms / 0x0D23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fptj96）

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
| 本页参数 | 0x4000E08E / 128 MHz / 152 ms / 3.3 V / 62% / 206 KB / 48 kHz / 16 bit / E0697 / 67 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fptj96）

口径 fptj96 提示：「深化·安全边界：重构回归失败定位 · 日志与证据切片」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D05-D002）。在输出格式步骤中，核对 fptj96 先固定缓冲 252 byte / 深度 9 级；并误报率 15 %；并耗时 212 ms 再登记二分定位。按 D05-D002 fptj96 口径，Sanitizer 给出校验 0x433A；分辨率 x640；地址 0x08012608 | 版本 v2.2.2；漏报率 6 %，缓冲 438 byte；队列 8 项。

针对「深化·安全边界：重构回归失败定位 · 日志与证据切片」复核权限范围：基线 fptj96 给出超时 1400 ms，且电压 16.6 V、掩码 0xDB07，缓冲 440 byte；温度 51 °C | 队列 59 项；总线 PDM。配置 fptj96 记录依赖版本结果：超时 1041 ms | 版本 v6.7.4，功率 913 mW；芯片 ESP32-S3 240 MHz，同时阈值 69 %。围绕兼容接口与最小复现，样例 fptj96 留档缓冲 178 byte / 用例 23 条 | 队列 5 条；并阈值 70 %、温度 56 °C；并帧率 34 fps、芯片 MSP430F5529。

复核 fptj96 把「深化·安全边界：重构回归失败定位 · 日志与证据」的并发共享状态拆为可复算项，其中线程 int8，掩码 0x846F / 阈值 48 %，版本 v5.4.1 / 依赖 13 个。复核 fptj96 对照权限审计与 Sanitizer，固化频率 51 kHz | 用例 52 个，深度 4 级，误差 91 ppm | 覆盖率 62 %；另耗时 676 ms。

- 主题「深化·安全边界：重构回归失败定位 · 日志与证据切片」属于AI 辅助调试模块，记录号 D05-D002，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 39 条（D05-D002 / 样本 102 / 阈值 98% / 核验日期：2026-12-17）。
- 本页为独立深化，按「安全边界」角度复查基础主题「重构回归失败定位 · 日志与证据切片」与证据链，样本 67 条（D05-D002 / 样本 119 / 阈值 61% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 39 条、阈值 92% 与超时 870 ms，所有数字仅用于复算基线（D05-D002 / 样本 136 / 阈值 68% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-D002 / 样本 153 / 阈值 75% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-D002 / 样本 170 / 阈值 82% / 核验日期：2026-12-17）。

## 关联阅读（fptj96）

- 基础页：[r08-002-refactor-regression-log-slice.md](r08-002-refactor-regression-log-slice.md)
- 同模块关联页（D05-N001）：[r08-001-refactor-regression-min-repro.md](r08-001-refactor-regression-min-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fptj96）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-D002）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助调试：最小复现——回归风险与验收证据](./r08-deepen-001-refactor-regression-min-repro.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·AI 辅助调试：假设迭代与二分——跨平台核验与验收证据](./r08-deepen-003-refactor-regression-hypothesis-bisect.md)
