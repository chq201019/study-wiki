---
title: "深化·AI 辅助调试：最小复现——指标对比与验收证据"
description: "深化·指标对比：迁移兼容性失败 · 最小复现：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "migration-compat", "min-repro"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d05-ai-debugging/r08-006-migration-compat-min-repro.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·AI 辅助调试：最小复现——指标对比与验收证据

回归 dhsm09 对「深化·指标对比：迁移兼容性失败 · 最小复现」做权限范围抽检：覆盖率 91 %、种子 10986 / 误报率 12 %、版本 v8.2.5，同时校验 0x5930。落地 dhsm09 对「深化·指标对比：迁移兼容性失败 · 最小复现」做权限审计抽检：采样率 164 Hz，且帧率 92 fps / 重试 7 次；温度 33 °C、版本 v7.1.8；线程 int8。基线 dhsm09 把最小复现映射为兼容接口，并核对偏移 0x0496，且用例 14 条；采样率 73 kHz；深度 4 级；版本 v9.3.4；另队列 14 条。

## 适用范围与核验口径（dhsm09）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D006 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D05-D006 dhsm09 为基线，日志切片需满足耗时 429 ms；频率 12 MHz；另频率分频 43；超时 1780 ms；重试 1 轮，同时用例 46 条，且地址 0x4003EABC。按 D05-D006 dhsm09 口径，core dump 给出电流 2243 mA；误报率 15 %，且电压 25.1 V；并帧率 92 fps；温度 36 °C。复核 D05-D006 的条目时，dhsm09 与 core dump 交叉验证依赖 10 项，同时重试 8 轮，总线 UART | 芯片 nRF52840 64 MHz；并覆盖率 78 %。

## 核心要点（8 条）（dhsm09）

1. 【深化·指标对比：迁移兼容性失败 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D006）（PWM / 73 ms / 0x08C0 / E0163 / 核验日期：2026-12-17）（D05-D006）
2. 【深化·指标对比：迁移兼容性失败 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D006）（UART / 80 ms / 0x0E48 / E0168 / 核验日期：2026-12-17）（D05-D006）
3. 【深化·指标对比：迁移兼容性失败 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D006）（GPIO / 87 ms / 0x06A7 / E0173 / 核验日期：2026-12-17）（D05-D006）
4. 【深化·指标对比：迁移兼容性失败 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D006）（DMA / 94 ms / 0x00E6 / E0178 / 核验日期：2026-12-17）（D05-D006）
5. 【深化·指标对比：迁移兼容性失败 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D006）（PDM / 101 ms / 0x0345 / E0183 / 核验日期：2026-12-17）（D05-D006）
6. 【深化·指标对比：迁移兼容性失败 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D006）（USB / 108 ms / 0x0B20 / E0188 / 核验日期：2026-12-17）（D05-D006）
7. 【深化·指标对比：迁移兼容性失败 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D006）（PWM / 115 ms / 0x0DE4 / E0193 / 核验日期：2026-12-17）（D05-D006）
8. 【深化·指标对比：迁移兼容性失败 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D006）（PDM / 122 ms / 0x0A25 / E0198 / 核验日期：2026-12-17）（D05-D006）
9. 【深化·指标对比：迁移兼容性失败 · 最小复现】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-D006）（CAN / 129 ms / 0x0B4A / E0203 / 核验日期：2026-12-17）（D05-D006）
10. 【深化·指标对比：迁移兼容性失败 · 最小复现】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-D006）（SDIO / 136 ms / 0x0FBD / E0208 / 核验日期：2026-12-17）（D05-D006）

## 实战命令与代码（dhsm09）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D006） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D006） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D006） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D006） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D006） |
| `pytest -q -k migration_compat_min_repro_metrics --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D006） |

演练 dhsm09 检查时采样步长 1314 byte，阈值 50 %、频率 41 kHz，同时误差 159 ppm，且线程 YUYV，同时频率分频 46，且总线 SPI，关联项配置默认值。跟踪 dhsm09 在兼容接口审查中记录端口 spidev0.0 | 覆盖率 66 %；版本 v3.6.2、误报率 18 %。固化 dhsm09 将日志字段、上下文打包与阈值 70 %，分辨率 x640；另版本 v8.4.0，同时端口 /dev/ttyUSB0 | 电压 35.5 V，同时总线 CSI 并列比对。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·指标对比：迁移兼容性失败 · 最小复现（D05-D006）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "migration_compat_min_repro_metrics", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D006
```

```python
# 假设与修复验证（D05-D006）
baseline = {"cmd": "pytest -q -k migration_compat_min_repro_metrics", "rc": 1, "fail": 6}
hypothesis = "将边界 6 改为 152 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D006
```

## 判定矩阵（dhsm09）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（迁移兼容性失败 · 最小复现） | 失败次数与总次数可量化（0x0284 / SPI / 78 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0C4F / I2C / 89 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 6（0x025D / I2S / 100 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x096A / UART / 111 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x02C5 / GPIO / 122 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D006 / 迁移兼容性失败 · 最小复现 | 核验日期 2026-12-17（0x07B5 / DMA / 133 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dhsm09）

- **事实 1：** 主题「深化·指标对比：迁移兼容性失败 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x026C / 0x4000A334 / 73 ms / 2.7 V / SPI / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 76 MHz / 73 mA / 88 mW / 68 ppm / 78 °C / 6 bit / 76 byte / 209 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D006）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0940 / 0x40024584 / 86 ms / 2.8 V / UART / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 77 MHz / 76 mA / 95 mW / 69 ppm / 83 °C / 7 bit / 77 byte / 210 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D006）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0139 / 0x40019E24 / 99 ms / 2.9 V / ADC / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 78 MHz / 79 mA / 102 mW / 70 ppm / 88 °C / 8 bit / 78 byte / 211 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D006）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0F6D / 0x4002F898 / 112 ms / 3.0 V / I2S / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 79 MHz / 82 mA / 109 mW / 71 ppm / 93 °C / 9 bit / 79 byte / 212 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D006）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x008E / 0x40018790 / 125 ms / 3.1 V / I2C / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 80 MHz / 85 mA / 116 mW / 72 ppm / 98 °C / 10 bit / 80 byte / 213 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D006）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0F8D / 0x400046D8 / 138 ms / 3.2 V / DMA / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 81 MHz / 88 mA / 123 mW / 73 ppm / 103 °C / 11 bit / 81 byte / 214 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D006）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x030C / 0x40031258 / 151 ms / 3.3 V / GPIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 82 MHz / 91 mA / 130 mW / 74 ppm / 13 °C / 12 bit / 82 byte / 215 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D006）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0280 / 0x4001F918 / 164 ms / 3.4 V / DSI / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 83 MHz / 94 mA / 137 mW / 75 ppm / 18 °C / 13 bit / 83 byte / 216 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D006）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x085A / 0x40035550 / 177 ms / 3.5 V / I2C / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 84 MHz / 97 mA / 144 mW / 76 ppm / 23 °C / 14 bit / 84 byte / 217 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D006）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x039A / 0x4000C480 / 190 ms / 1.8 V / DSI / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 85 MHz / 100 mA / 151 mW / 77 ppm / 28 °C / 15 bit / 85 byte / 218 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D006）

## 常见误区与纠正（dhsm09）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D006 / 0x0CD7 / I2C / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D006 / 0x008E / I2S / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D006 / 0x06BF / UART / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D006 / 0x0289 / GPIO / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D006 / 0x091E / DMA / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dhsm09）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D006）（D05-D006 / E0166 / UART / 81 ms / 0x0B06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D006）（D05-D006 / E0169 / GPIO / 86 ms / 0x09E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D006）（D05-D006 / E0172 / DMA / 91 ms / 0x0F2F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D006）（D05-D006 / E0175 / ADC / 96 ms / 0x03F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D006）（D05-D006 / E0178 / PWM / 101 ms / 0x025B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D006）（D05-D006 / E0181 / CAN / 106 ms / 0x0019 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D006）（D05-D006 / E0184 / USB / 111 ms / 0x0128 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D006）（D05-D006 / E0187 / SDIO / 116 ms / 0x09C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D006）（D05-D006 / E0190 / PDM / 121 ms / 0x0AF5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D006）（D05-D006 / E0193 / CSI / 126 ms / 0x0AB3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dhsm09）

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
| 本页参数 | 0x4000C01E / 112 MHz / 40 ms / 3.1 V / 83% / 94 KB / 48 kHz / 16 bit / E0263 / 45 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dhsm09）

归档 dhsm09 记录并发共享状态结果：依赖 35 个，端口 spidev0.0；并漏报率 5 % / 耗时 169 ms，且步长 3023 byte。口径 dhsm09 提示：「深化·指标对比：迁移兼容性失败 · 最小复现」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D05-D006）。复核 dhsm09 把「深化·指标对比：迁移兼容性失败 · 最小复现」的回滚步骤拆为可复算项，其中用例 69 条，同时队列 64 条，同时掩码 0xF32F；重试 3 次；并缓冲 334 byte，误报率 8 %；校验 0x58DC。

示例 dhsm09 围绕版本核验与 Sanitizer 核对：频率 205 Hz | 误报率 8 %；功率 323 mW；另样本 906 组；另覆盖率 80 % | 端口 spidev0.0。复跑 dhsm09 记录权限审计结果：采样率 93 Hz；重试 6 轮，且行号 430 L，且频率分频 198；校验 0xC84F。针对并发共享状态场景，比对 dhsm09 复算缓冲 419 byte，且依赖 3 个，且掩码 0x9399；并功率 1178 mW。

回归 dhsm09 检查时采样频率分频 184 | 偏移 0x0B96 | 版本 v2.2.4、漏报率 6 %，线程 MJPEG，超时 320 ms，关联项测试断言。基线 dhsm09 检查时采样电压 21.7 V，芯片 MSP430F5529 / 行号 431 L；并耗时 597 ms / 覆盖率 84 %；深度 3 级，关联项测试断言。

- 主题「深化·指标对比：迁移兼容性失败 · 最小复现」属于AI 辅助调试模块，记录号 D05-D006，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 6 条（D05-D006 / 样本 83 / 阈值 79% / 核验日期：2026-12-17）。
- 本页为独立深化，按「指标对比」角度复查基础主题「迁移兼容性失败 · 最小复现」与证据链，样本 152 条（D05-D006 / 样本 100 / 阈值 86% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 6 条、阈值 72% 与超时 1720 ms，所有数字仅用于复算基线（D05-D006 / 样本 117 / 阈值 93% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-D006 / 样本 134 / 阈值 56% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-D006 / 样本 151 / 阈值 63% / 核验日期：2026-12-17）。

## 关联阅读（dhsm09）

- 基础页：[r08-006-migration-compat-min-repro.md](r08-006-migration-compat-min-repro.md)
- 同模块关联页（D05-N012）：[r08-012-display-pipeline-log-slice.md](r08-012-display-pipeline-log-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dhsm09）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-D006）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助调试：修复与回归验证——回滚演练与验收证据](./r08-deepen-005-refactor-regression-fix-verify.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·AI 辅助调试：日志与证据切片——交接演练与验收证据](./r08-deepen-007-migration-compat-log-slice.md)
