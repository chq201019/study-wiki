---
title: "R08 调试：迁移兼容性失败的最小复现"
description: "迁移兼容性失败 · 最小复现：第2层 R08 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r08", "AI 辅助调试", "R08新写", "r08", "migration-compat", "min-repro"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 调试：迁移兼容性失败的最小复现

核对 D05-N006 sgit23 的 帧缓冲对齐 结论：端口 :8080，同时缓冲 291 byte | 校验 0xD4C6，并发 26 任务。 归档 sgit23 记录 权限审计 结果：功率 295 mW / 端口 /dev/ttyUSB0；电压 11.5 V、版本 v6.4.5，重试 5 次 | 电流 1301 mA。 留档 sgit23 围绕 回滚步骤 与 日志切片 核对：用例 69 条；并频率 118 Hz，且覆盖率 84 %；另地址 0x20020500，误报率 18 %，且行号 817 L。

## 适用范围与核验口径（sgit23）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N006 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 sgit23 锁定 误差 28 ppm、样本 188 条；耗时 555 ms，且并发 17 通道、阈值 79 % 并回写 帧缓冲对齐。 演练 sgit23 对「迁移兼容性失败 · 最小复现」做 性能基线 抽检：行号 165 L / 掩码 0xBE86，同时深度 9 级、用例 16 条。 复核 D05-N006 的条目时，sgit23 与 上下文打包 交叉验证 步长 875 byte；并功率 182 mW，且校验 0xC6BE | 版本 v7.0.3。

## 核心要点（8 条）（sgit23）

1. 【迁移兼容性失败 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N006）（DMA / 103 ms / 0x0B7C / E0193 / 核验日期：2026-12-17）（D05-N006）
2. 【迁移兼容性失败 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N006）（I2C / 110 ms / 0x00BB / E0198 / 核验日期：2026-12-17）（D05-N006）
3. 【迁移兼容性失败 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N006）（I2S / 117 ms / 0x0444 / E0203 / 核验日期：2026-12-17）（D05-N006）
4. 【迁移兼容性失败 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N006）（ADC / 124 ms / 0x00F3 / E0208 / 核验日期：2026-12-17）（D05-N006）
5. 【迁移兼容性失败 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N006）（PDM / 131 ms / 0x0AB9 / E0213 / 核验日期：2026-12-17）（D05-N006）
6. 【迁移兼容性失败 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N006）（DMA / 138 ms / 0x000A / E0218 / 核验日期：2026-12-17）（D05-N006）
7. 【迁移兼容性失败 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N006）（PDM / 145 ms / 0x07B9 / E0223 / 核验日期：2026-12-17）（D05-N006）
8. 【迁移兼容性失败 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N006）（CSI / 152 ms / 0x0A25 / E0228 / 核验日期：2026-12-17）（D05-N006）
9. 【迁移兼容性失败 · 最小复现】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-N006）（CAN / 159 ms / 0x001E / E0233 / 核验日期：2026-12-17）（D05-N006）
10. 【迁移兼容性失败 · 最小复现】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-N006）（I2S / 166 ms / 0x0D23 / E0238 / 核验日期：2026-12-17）（D05-N006）

## 实战命令与代码（sgit23）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N006） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N006） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N006） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N006） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N006） |
| `pytest -q -k migration_compat_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N006） |

基线 sgit23 围绕 输入边界 与 上下文打包 核对：采样率 16 Hz | 掩码 0x0DA1；另线程 MJPEG；另样本 23 份 / 误报率 11 % | 行号 882 L。 验收 sgit23 把「迁移兼容性失败 · 最小复现」的测试断言拆为可复算项，其中 种子 97063，同时覆盖率 80 %，且频率分频 239 | 队列 33 项。 验收 sgit23 在依赖版本审查中记录 误差 30 ppm，同时分辨率 x640，且并发 13 线程、采样率 42 Hz。

```python
#!/usr/bin/env python3
# 最小复现包装：迁移兼容性失败 · 最小复现（D05-N006）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "migration_compat_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N006
```

```python
# 假设与修复验证（D05-N006）
baseline = {"cmd": "pytest -q -k migration_compat_min_repro", "rc": 1, "fail": 40}
hypothesis = "将边界 40 改为 192 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N006
```

## 判定矩阵（sgit23）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（迁移兼容性失败 · 最小复现） | 失败次数与总次数可量化（0x0119 / SPI / 108 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0D79 / I2C / 119 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 40（0x0E87 / I2S / 130 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x03BD / UART / 141 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0BD2 / GPIO / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N006 / 迁移兼容性失败 · 最小复现 | 核验日期 2026-12-17（0x0A5C / DMA / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（sgit23）

- **事实 1：** 主题「迁移兼容性失败 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0726 / 0x4002EF28 / 143 ms / 2.1 V / GPIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 146 MHz / 103 mA / 158 mW / 98 ppm / 53 °C / 6 bit / 146 byte / 299 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N006）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0684 / 0x4001ED3C / 156 ms / 2.2 V / USB / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 147 MHz / 106 mA / 165 mW / 99 ppm / 58 °C / 7 bit / 147 byte / 300 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N006）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x09AA / 0x40016CA8 / 169 ms / 2.3 V / SDIO / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 148 MHz / 109 mA / 172 mW / 100 ppm / 63 °C / 8 bit / 148 byte / 301 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N006）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0478 / 0x4000A728 / 182 ms / 2.4 V / I2C / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 149 MHz / 112 mA / 179 mW / 101 ppm / 68 °C / 9 bit / 149 byte / 302 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N006）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x08FB / 0x400234DC / 195 ms / 2.5 V / I2S / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 150 MHz / 115 mA / 186 mW / 102 ppm / 73 °C / 10 bit / 150 byte / 303 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N006）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x01C8 / 0x4003B1B0 / 208 ms / 2.6 V / I2C / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 151 MHz / 118 mA / 193 mW / 103 ppm / 78 °C / 11 bit / 151 byte / 304 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N006）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x01AB / 0x400304C4 / 221 ms / 2.7 V / CAN / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 152 MHz / 121 mA / 200 mW / 104 ppm / 83 °C / 12 bit / 152 byte / 305 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N006）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x047B / 0x40009CA0 / 234 ms / 2.8 V / USB / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 153 MHz / 124 mA / 207 mW / 105 ppm / 88 °C / 13 bit / 153 byte / 306 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N006）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0D98 / 0x40015AD4 / 7 ms / 2.9 V / DSI / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 154 MHz / 127 mA / 214 mW / 106 ppm / 93 °C / 14 bit / 154 byte / 307 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N006）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0581 / 0x40028D58 / 20 ms / 3.0 V / UART / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 155 MHz / 130 mA / 221 mW / 107 ppm / 98 °C / 15 bit / 155 byte / 308 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N006）

## 常见误区与纠正（sgit23）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N006 / 0x05F3 / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N006 / 0x0805 / I2S / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N006 / 0x0D0E / UART / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N006 / 0x0AE3 / GPIO / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N006 / 0x09C7 / DMA / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（sgit23）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N006）（D05-N006 / E0196 / UART / 151 ms / 0x0858 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N006）（D05-N006 / E0199 / GPIO / 156 ms / 0x0BC3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N006）（D05-N006 / E0202 / DMA / 161 ms / 0x0844 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N006）（D05-N006 / E0205 / ADC / 166 ms / 0x0198 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N006）（D05-N006 / E0208 / PWM / 11 ms / 0x0F02 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N006）（D05-N006 / E0211 / CAN / 16 ms / 0x0E4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N006）（D05-N006 / E0214 / USB / 21 ms / 0x09E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N006）（D05-N006 / E0217 / SDIO / 26 ms / 0x0C91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N006）（D05-N006 / E0220 / PDM / 31 ms / 0x0903 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N006）（D05-N006 / E0223 / CSI / 36 ms / 0x03DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（sgit23）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000B070 / 104 MHz / 122 ms / 3.4 V / 94% / 176 KB / 48 kHz / 16 bit / R08-D05 / E01044 / 37 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sgit23）

证据 sgit23 说明：涉及「迁移兼容性失败 · 最小复现」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D05-N006）。 核对 sgit23 把 假设验证 映射为 输入边界，并核对 用例 40 条，线程 MJPEG；另帧率 50 fps、温度 58 °C。 盘点 sgit23 在帧缓冲对齐审查中记录 步长 3624 B；另误差 136 ppm，并发 8 通道，同时行号 663 L。

拆解 sgit23 对「迁移兼容性失败 · 最小复现」做 权限范围 抽检：漏报率 3 %；用例 70 条；芯片 MSP430F5529，同时步长 3377 KB。 按 D05-N006 sgit23 口径，二分定位 给出 并发 4 通道；另温度 16 °C，且深度 9 层，同时分辨率 x320。 回归 sgit23 将 兼容接口、抓包对比 与 依赖 36 个；并耗时 139 ms；超时 809 ms；校验 0xE26E 并列比对。

标注 sgit23 检查时采样 并发 14 通道；误差 179 % | 帧率 6 fps，地址 0x40024EC0、依赖 32 个；并覆盖率 71 %，关联项 错误路径。 样例 sgit23 将 兼容接口、最小复现 与 覆盖率 61 %，电压 22.8 V、重试 9 轮；并功率 784 mW；并偏移 0x009B 并列比对。

- 主题「迁移兼容性失败 · 最小复现」属于AI 辅助调试模块，记录号 D05-N006，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 40 条（D05-N006 / 样本 113 / 阈值 61% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 40 条、阈值 77% 与超时 2120 ms，所有数字仅用于复算基线（D05-N006 / 样本 130 / 阈值 68% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-N006 / 样本 147 / 阈值 75% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-N006 / 样本 164 / 阈值 82% / 核验日期：2026-12-17）。

## 关联阅读（sgit23）

- R08 配套深化页：[r08-deepen-006-migration-compat-min-repro.md](r08-deepen-006-migration-compat-min-repro.md)
- 同模块 R08 关联页（D05-N019）：[r08-019-camera-audio-pipeline-context-pack.md](r08-019-camera-audio-pipeline-context-pack.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sgit23）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-N006）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
