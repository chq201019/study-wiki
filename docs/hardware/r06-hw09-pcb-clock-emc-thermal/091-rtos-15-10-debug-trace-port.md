---
category: hardware
description: 热像仪与温升测量的调试跟踪接口与 SWO/ETM：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-125）。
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
- topic/trace
- trace
- platform/bench
- new
title: 热像仪与温升测量：调试跟踪接口与 SWO/ETM（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 热像仪与温升测量：调试跟踪接口与 SWO/ETM（压测）

> 工程提醒：R06-HW-09-125 要求同时留存固件/SDK 版本、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 设置与 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 的测量证据。

## 知识点 1：R06-HW-09-125：热像仪与温升测量与调试跟踪接口与 SWO/ETM的边界

对 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM，R06-HW-09-125 先把 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 写进测试配置，再让日志与仪器共用同一时间基准。若只保留一条 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 结论，R06-HW-09-125 认为是先量 CH2/WAKE 与 tb_log_interval 复位值，再谈调度参数调整。

- 记录号：R06-HW-09-125；对象：热像仪与温升测量（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算。
- 目标模式：压测；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/WAKE 波形、tb_log_interval 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-HW-09-125）。

- R06-HW-09-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 热像仪与温升测量（HW-09）：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | tb_log_interval 与 tb_sample_interval；接口调用 measure_sleep_current / profile_energy |
| F4 引脚/通道 | CH2/WAKE；中断/事件 RTC_IRQ |
| F5 异常与边界 | probe_saturation；trigger_missed |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-09-125 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：调试跟踪接口与 SWO/ETM选型：热像仪与温升测量的替代与边界

在 R06-HW-09-125 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-HW-09-125 的对照表中，热像仪与温升测量 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-09-125 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_sleep_current + CH2/WAKE | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_log_interval、RTC_IRQ 与 profile_energy 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-125 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 回归 measure_sleep_current 与 probe_saturation。

- 兼容提醒（R06-HW-09-125）：核对 CH2/WAKE 复用、tb_log_interval/tb_sample_interval 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：热像仪与温升测量原理与调试跟踪接口与 SWO/ETM机制

若把 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 写成初始化序列，R06-HW-09-125 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-HW-09-125 用公式把 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 落到数值：看门狗余量=200−50=150 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B。

- 平台事实（R06-HW-09-125）：看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。
- 对象与接口（R06-HW-09-125）：热像仪与温升测量 须同时核对 CH2/WAKE、tb_log_interval 与 tb_sample_interval 的读回条件。
- 公式展开（R06-HW-09-125）：看门狗余量=200−50=150 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B。

- R06-HW-09-125 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-125 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-125） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 5/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×32 B、负载 78 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-09-125 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-09-125） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：验收与来源：热像仪与温升测量的调试跟踪接口与 SWO/ETM

维护建议（R06-HW-09-125）：为 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 建立月度回归，覆盖 probe_saturation、trigger_missed 与 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 三类回归项。如果 热像仪与温升测量 涉及低功耗或故障安全，R06-HW-09-125 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-09-125 交付前逐项勾选：
- [ ] 确认 热像仪与温升测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-09-125 已归档。
- [ ] 核对 R06-HW-09-125 的 CH2/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_log_interval 与 tb_sample_interval，确认 measure_sleep_current 调用成功且无 probe_saturation。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-125 的 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 78% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-HW-09-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-125 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-125）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；寄存器、引脚、RTOS 参数均为面向 热像仪与温升测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：调试跟踪接口与 SWO/ETM与tb_sample_interval

在 R06-HW-09-125 的故障树中，热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 热像仪与温升测量 出现 probe_saturation，R06-HW-09-125 先保存 tb_sample_interval 状态与 CH2/WAKE 波形或日志，再用最小配置隔离外围。

- R06-HW-09-125 的故障与错误索引：

| 症状/错误线索（R06-HW-09-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/WAKE 复用、时钟未起、tb_log_interval 未使能 | 读回 tb_log_interval 与 tb_sample_interval，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_saturation | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、CH2/WAKE 波形与 measure_sleep_current 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-125 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 与 probe_saturation / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-125）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 probe_saturation 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：代码路径：热像仪与温升测量的调试跟踪接口与 SWO/ETM

R06-HW-09-125 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本、目标型号与接线图，避免地址误用。对 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM，R06-HW-09-125 建议先单步运行到 profile_energy 前后，确认 RTC_IRQ 计数与 tb_log_interval 读回一致。

- 可复现步骤（R06-HW-09-125）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-09-125 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_log_interval、tb_sample_interval，调用 measure_sleep_current 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 CH2/WAKE 波形或日志与 profile_energy 输出，按 R06-HW-09-125 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 probe_saturation 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-125）。

- 主代码示例（R06-HW-09-125，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-09-125 | 热像仪与温升测量 | 调试跟踪接口与 SWO/ETM | 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_log_interval reg2=tb_sample_interval pin=CH2/WAKE irq=RTC_IRQ；measure_sleep_current / profile_energy
echo "case=R06-HW-09-125 bench topic=rtos tick_ms=1 isr_us=5.2 jitter_us=12.5"
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz；失败判据 probe_saturation / trigger_missed
python3 - <<'PY'
print("R06-HW-09-125", "pin", "CH2/WAKE", "metric", "看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-09-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-125 台架/跟踪检查：热像仪与温升测量 / 调试跟踪接口与 SWO/ETM
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz；tb_log_interval 读回与写入一致，CH2/WAKE 波形/电平正常
# 若失败：先查 tb_sample_interval 状态位、probe_saturation 与 trigger_missed，再记录 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-HW-09-125 batch=HW-09 topic=rtos pin=CH2/WAKE irq=RTC_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-HW-09-125：压测 验证中 热像仪与温升测量 触发“probe_saturation”；现场先量 3.3 V 与 CH2/WAKE，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 RTC_IRQ 与日志，读回 tb_log_interval 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz。

## 知识点 7：热像仪与温升测量的调试跟踪接口与 SWO/ETM实测与复核（R06-HW-09-125）

在 R06-HW-09-125 中，热像仪与温升测量 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-HW-09-125 的测量顺序是：静态电压与共地，再 CH2/WAKE 波形与 RTC_IRQ 计数，然后带载测 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA，最后做异常与恢复。

- R06-HW-09-125 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 30.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | probe_saturation | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-125 的数值口径为 datasheet，在 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/WAKE 与 tb_sample_interval。

## 交叉链接（R06-HW-09-125）

> 以下链接把 R06-HW-09-125 中的 热像仪与温升测量 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：C++ std::thread 与 mutex：就绪队列与调度器钩子（压测）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-043)（软件编程 · SW-01）
- [并发同步面试题集：学习计划与面试复盘（缓存）](/docs/course/r06-cr10-rtos-interview-map/043-concurrency-02-20-study-plan-interview)（课程路线 · CR-10）
- [深化：STM32G4 实时控制中断：实测基线与验收（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-001)（芯片专栏 · CH-01）
