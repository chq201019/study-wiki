---
category: hardware
description: 热像仪与温升测量的热设计对时钟与实时性：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-099）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/rtos
- rtos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/bench
- new
title: 热像仪与温升测量：热设计对时钟与实时性（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 热像仪与温升测量：热设计对时钟与实时性（优先级）

> 阅读提示：R06-HW-09-099 属于 硬件开发 · HW-09「实时系统 PCB/EMC/时钟/热设计：晶振、复位、抖动与信号完整性」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：热设计对时钟与实时性落点：热像仪与温升测量判定口径

R06-HW-09-099 把 热像仪与温升测量 的 热设计对时钟与实时性 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-HW-09-099 将 热像仪与温升测量 的 热设计对时钟与实时性 视为实时性问题：任何超时、抖动或阻塞都要落到 tb_sample_interval 与 RTC_IRQ 的具体证据。

- 记录号：R06-HW-09-099；对象：热像仪与温升测量（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算。
- 目标模式：优先级；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_log_interval 读回与 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-HW-09-099）。

- R06-HW-09-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 热像仪与温升测量（HW-09）：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | tb_log_interval 与 tb_sample_interval；接口调用 profile_energy / measure_sleep_current |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 RTC_IRQ |
| F5 异常与边界 | probe_saturation；trigger_missed |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-09-099 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：热像仪与温升测量验收清单与归档

验收 热像仪与温升测量 时，R06-HW-09-099 至少检查 CH3/CURRENT 波形、tb_log_interval 读回、RTC_IRQ 计数、任务状态与日志五类证据。量产前复核 热像仪与温升测量，R06-HW-09-099 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-09-099 交付前逐项勾选：
- [ ] 确认 热像仪与温升测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-09-099 已归档。
- [ ] 核对 R06-HW-09-099 的 CH3/CURRENT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_log_interval 与 tb_sample_interval，确认 profile_energy 调用成功且无 probe_saturation。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-099 的 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 57% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-HW-09-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-099 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-099）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；寄存器、引脚、RTOS 参数均为面向 热像仪与温升测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：热像仪与温升测量常见失败模式与trigger_missed

若 热像仪与温升测量 的 热设计对时钟与实时性 触发 HardFault，R06-HW-09-099 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。排查 热像仪与温升测量 的 热设计对时钟与实时性 死锁时，R06-HW-09-099 记录任务等待链与持锁任务，并检查超时返回值 trigger_missed。

- R06-HW-09-099 的故障与错误索引：

| 症状/错误线索（R06-HW-09-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_log_interval 未使能 | 读回 tb_log_interval 与 tb_sample_interval，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_saturation | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、CH3/CURRENT 波形与 profile_energy 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-099 的边界测试覆盖 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 与 probe_saturation / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-099）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 probe_saturation 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：热设计对时钟与实时性选型：热像仪与温升测量的替代与边界

跨平台移植检查（R06-HW-09-099）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-HW-09-099 的 API 对照中，热像仪与温升测量 的 profile_energy 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-09-099 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + profile_energy + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_log_interval、RTC_IRQ 与 measure_sleep_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-099 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 回归 profile_energy 与 probe_saturation。

- 兼容提醒（R06-HW-09-099）：核对 CH3/CURRENT 复用、tb_log_interval/tb_sample_interval 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：热设计对时钟与实时性背后的时钟/调度与tb_log_interval

时钟与任务共享时间基准时，R06-HW-09-099 要求先算预算：WDT 余量 150 ms、唤醒 70.2 µs、续航 367 天。若把 热像仪与温升测量 的 热设计对时钟与实时性 写成初始化序列，R06-HW-09-099 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-09-099）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-HW-09-099）：热像仪与温升测量 须同时核对 CH3/CURRENT、tb_log_interval 与 tb_sample_interval 的读回条件。
- 公式展开（R06-HW-09-099）：看门狗余量=200−50=150 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B。

- R06-HW-09-099 的公式口径按 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-09-099 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-099） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 15/31、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×16 B、负载 57 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-09-099 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-09-099） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 15/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：台架复核：热像仪与温升测量的热设计对时钟与实时性

对 热像仪与温升测量 的延迟测试，R06-HW-09-099 以 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。复核 热像仪与温升测量 的 热设计对时钟与实时性 时，R06-HW-09-099 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-09-099 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | probe_saturation | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-099 的数值口径为 calculated，在 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/CURRENT 与 tb_sample_interval。

## 知识点 7：代码路径：热像仪与温升测量的热设计对时钟与实时性

复现步骤里 R06-HW-09-099 固定使用 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。为避免把配置错误误判为硬件故障，R06-HW-09-099 先用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 检查时钟、复位与引脚复用，再看 CH3/CURRENT 波形。

- 可复现步骤（R06-HW-09-099）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-09-099 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_log_interval、tb_sample_interval，调用 profile_energy 并立即读回。
4. 以 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 measure_sleep_current 输出，按 R06-HW-09-099 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 probe_saturation 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-099）。

- 主代码示例（R06-HW-09-099，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-09-099 | 热像仪与温升测量 | 热设计对时钟与实时性 | 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_log_interval reg2=tb_sample_interval pin=CH3/CURRENT irq=RTC_IRQ；profile_energy / measure_sleep_current
echo "case=R06-HW-09-099 bench topic=rtos tick_ms=10 isr_us=5.2 jitter_us=12.5"
# 期望：看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz；失败判据 probe_saturation / trigger_missed
python3 - <<'PY'
print("R06-HW-09-099", "pin", "CH3/CURRENT", "metric", "看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-09-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-099 台架/跟踪检查：热像仪与温升测量 / 热设计对时钟与实时性
# 期望：看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz；tb_log_interval 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_sample_interval 状态位、probe_saturation 与 trigger_missed，再记录 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 24 words
echo "case=R06-HW-09-099 batch=HW-09 topic=rtos pin=CH3/CURRENT irq=RTC_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-HW-09-099：热像仪与温升测量 的 优先级 版本首次运行报 probe_saturation；检查发现 CH3/CURRENT 复用与默认配置冲突、tb_log_interval 写入顺序错误，按 measure_sleep_current→profile_energy 修正并复测。

## 交叉链接（R06-HW-09-099）

> 以下链接把 R06-HW-09-099 中的 热像仪与温升测量 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CI 与静态分析：就绪队列与调度器钩子（优先级）](/docs/software/r06-sw07-rtos-test-debug/081-rtos-07-04-readyq-hooks)（软件编程 · SW-07）
- [Rust RTIC 与 FreeRTOS-rust 路线：中英术语与文档阅读（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/052-rtos-kernel-04-19-bilingual-datasheet-terms)（课程路线 · CR-06）
- [STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（清单）](/docs/chips/r06-ch01-stm32-rtos/032-isr-priority-08-12-critical-atomic-support)（芯片专栏 · CH-01）
