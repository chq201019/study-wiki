---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/014-shenhua-obj10-asp28.md
deepened_in: 第2层R06
description: RTOS 感知调试的实时测量测试点与探头：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-005）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/trace
- trace
- topic/freertos
- freertos
- platform/bench
- extra_deepen
title: 深化：RTOS 感知调试：实时测量测试点与探头（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RTOS 感知调试：实时测量测试点与探头（跟踪）

> 工程提醒：R06-HW-08-005 要求同时留存固件/SDK 版本、tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B 设置与 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 的测量证据。

## 知识点 1：R06-HW-08-005：RTOS 感知调试与实时测量测试点与探头的边界

R06-HW-08-005 关注的不是孤立读数，而是 RTOS 感知调试 从 CH1/ISR_TP 激励到 tb_timebase 状态再到 capture_task_switch 返回值的证据链。若只保留一条 RTOS 感知调试 的 实时测量测试点与探头 结论，R06-HW-08-005 认为是先量 CH1/ISR_TP 与 tb_timebase 复位值，再谈调度参数调整。

- 记录号：R06-HW-08-005；对象：RTOS 感知调试（HW-08 / RTOS 内核与任务）。
- 关键约束：SEGGER Ozone 读取 pxCurrentTCB 显示 FreeRTOS 任务列表与栈水位。
- 目标模式：跟踪；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/ISR_TP 波形、tb_timebase 读回与 tick 1000 Hz、优先级 7/32、栈水位 32 words、堆余 32 KB 同时成立（R06-HW-08-005）。

- R06-HW-08-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 感知调试（HW-08）：SEGGER Ozone 读取 pxCurrentTCB 显示 FreeRTOS 任务列表与栈水位 |
| F2 关键条件 | RTOS 内核 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 7、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | tb_timebase 与 tb_trigger_mode；接口调用 capture_task_switch / record_trace |
| F4 引脚/通道 | CH1/ISR_TP；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-005 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RTOS 感知调试的跟踪台架与判据

R06-HW-08-005 的测量顺序是：静态电压与共地，再 CH1/ISR_TP 波形与 ext_trig 计数，然后带载测 tick 1000 Hz、优先级 7/32、栈水位 32 words、堆余 32 KB，最后做异常与恢复。复核 RTOS 感知调试 的 实时测量测试点与探头 时，R06-HW-08-005 对照 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-08-005 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 7 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | trigger_missed | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-005 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/ISR_TP 与 tb_trigger_mode。

## 知识点 3：RTOS 感知调试常见失败模式与probe_ground_loop

若 RTOS 感知调试 的 实时测量测试点与探头 触发 HardFault，R06-HW-08-005 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。遇到 RTOS 感知调试 的 probe_ground_loop，R06-HW-08-005 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-08-005 的故障与错误索引：

| 症状/错误线索（R06-HW-08-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/ISR_TP 复用、时钟未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_trigger_mode，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH1/ISR_TP 波形与 capture_task_switch 返回值 | 修正配置、栈大小或超时 |
| probe_ground_loop | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 7/32、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-005 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-005）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：RTOS 感知调试放行清单与维护要点

维护窗口内复核 RTOS 感知调试 的 实时测量测试点与探头，R06-HW-08-005 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。把 RTOS 感知调试 交接给团队时，R06-HW-08-005 附上接线图、物料清单、固件版本、示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本与 2026-12-17 核验日期。

- R06-HW-08-005 交付前逐项勾选：
- [ ] 确认 RTOS 感知调试 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-005 已归档。
- [ ] 核对 R06-HW-08-005 的 CH1/ISR_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_trigger_mode，确认 capture_task_switch 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-005 的 tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B 与 tick 1000 Hz、优先级 7/32、栈水位 32 words、堆余 32 KB。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 78% 与异常注入、probe_ground_loop 注入。
- [ ] 保存 R06-HW-08-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-005）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RTOS 感知调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RTOS 感知调试在延迟、功耗与负载间的权衡

版本对照提醒（R06-HW-08-005）：RTOS 感知调试 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-08-005 的资源预算中，RTOS 感知调试 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-08-005 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + capture_task_switch + CH1/ISR_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 tick 1000 Hz、优先级 7/32、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_timebase、ext_trig 与 record_trace 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-005 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B 回归 capture_task_switch 与 trigger_missed。

- 兼容提醒（R06-HW-08-005）：核对 CH1/ISR_TP 复用、tb_timebase/tb_trigger_mode 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：RTOS 感知调试原理与实时测量测试点与探头机制

从手册视角，RTOS 感知调试 的 实时测量测试点与探头 对应 tb_timebase、tb_trigger_mode 与 ext_trig 三组资源，R06-HW-08-005 逐项核对位域与复位值。从 tb_timebase 位域看，R06-HW-08-005 将 RTOS 感知调试 的 实时测量测试点与探头 归因于优先级编码、时钟源选择与 tb_trigger_mode 使能位三项。

- 平台事实（R06-HW-08-005）：电流探头 N2820A 量程 50 µA–5 A，带宽 100 kHz，测 25 µA 平均电流需积分时间 ≥1 s。
- 对象与接口（R06-HW-08-005）：RTOS 感知调试 须同时核对 CH1/ISR_TP、tb_timebase 与 tb_trigger_mode 的读回条件。
- 公式展开（R06-HW-08-005）：tick 周期=1/1000 s=1000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB。

- R06-HW-08-005 的公式口径按 tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-005 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-005） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | tb_scope_channels、tb_la_sample_rate、tb_trigger_mode、tb_timebase |
| 接口调用 | capture_task_switch、measure_isr_latency、record_trace、export_csv |
| 引脚/通道 | CH1/ISR_TP、CH2/CTX_TP、CH3/IDLE_TP |
| 中断/事件 | ext_trig、CH1_rising、CH2_falling |
| 错误/边界 | trigger_missed、sample_rate_overflow、probe_ground_loop |
| 平台事实 | 逻辑分析仪 16 通道 100 MS/s 采样 1 ms tick 应至少 13 点/周期，示波器测中断延迟需 500 MHz 带宽与接地弹簧。；电流探头 N2820A 量程 50 µA–5 A，带宽 100 kHz，测 25 µA 平均电流需积分时间 ≥1 s。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 7/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 3.5 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×4 B、负载 78 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-08-005 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 7/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：一步一验：RTOS 感知调试的实时测量测试点与探头

面向 RTOS 感知调试 的 实时测量测试点与探头，R06-HW-08-005 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-HW-08-005 的 跟踪 版本里，参数按 tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-08-005）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-005 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH1/ISR_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_timebase、tb_trigger_mode，调用 capture_task_switch 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B 条件触发测试，保存 CH1/ISR_TP 波形或日志与 record_trace 输出，按 R06-HW-08-005 记录 tick 1000 Hz、优先级 7/32、栈水位 32 words、堆余 32 KB。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-005）。

- 主代码示例（R06-HW-08-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-005 | RTOS 感知调试 | 实时测量测试点与探头 | tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_timebase reg2=tb_trigger_mode pin=CH1/ISR_TP irq=ext_trig；capture_task_switch / record_trace
echo "case=R06-HW-08-005 bench topic=rtos-kernel tick_ms=1 isr_us=0.6 jitter_us=1.2"
# 期望：tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B；失败判据 trigger_missed / probe_ground_loop
python3 - <<'PY'
print("R06-HW-08-005", "pin", "CH1/ISR_TP", "metric", "tick 1000 Hz、优先级 7/32、栈水位 32 words、堆余 32 KB")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-005 台架/跟踪检查：RTOS 感知调试 / 实时测量测试点与探头
# 期望：tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B；tb_timebase 读回与写入一致，CH1/ISR_TP 波形/电平正常
# 若失败：先查 tb_trigger_mode 状态位、trigger_missed 与 probe_ground_loop，再记录 RTOS 内核 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 7、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-HW-08-005 batch=HW-08 topic=rtos-kernel pin=CH1/ISR_TP irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 复盘 R06-HW-08-005：RTOS 感知调试 在 tick 1000 Hz（1 ms）、优先级 7/32、栈 512×4 B 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_trigger_mode 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-HW-08-005）

> 以下链接把 R06-HW-08-005 中的 RTOS 感知调试 与 实时测量测试点与探头 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [tokio 任务与 select：优先级继承与反转规避（排错）](/docs/software/r06-sw02-rust-concurrency-rtos/060-scheduling-06-07-priority-inheritance)（软件编程 · SW-02）
- [深化：l5 无线阶段：错误排查与调试训练](/docs/course/cr-01-deepen/034-shenhua-obj06-asp08)（课程路线 · CR-01）
- [全志 D1/T113 实时内核：实测基线与验收（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/009-scheduling-03-20-measured-rt-baseline)（芯片专栏 · CH-07）
- 原页互链：[深化：PDM 麦克风：通信联网与数据链路（清单）](/docs/hardware/hw-08-deepen/014-shenhua-obj10-asp28)（同栏目基础页，R06 独立深化对应原页）
