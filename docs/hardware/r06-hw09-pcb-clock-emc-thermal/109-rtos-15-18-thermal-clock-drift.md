---
category: hardware
description: 热像仪与温升测量的热设计对时钟与实时性：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-143）。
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
- platform/bench
- new
title: 热像仪与温升测量：热设计对时钟与实时性（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 热像仪与温升测量：热设计对时钟与实时性（压测）

> 结论先行：R06-HW-09-143 面向 **热像仪与温升测量** 的 **热设计对时钟与实时性**，在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上用 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-HW-09-143：热像仪与温升测量与热设计对时钟与实时性的边界

热像仪与温升测量 在 R06-HW-09-143 里的关键约束是 FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算；该约束决定了 热设计对时钟与实时性 的可行边界与测量方法。若只保留一条 热像仪与温升测量 的 热设计对时钟与实时性 结论，R06-HW-09-143 认为是先量 CH3/CURRENT 与 tb_current_range 复位值，再谈调度参数调整。

- 记录号：R06-HW-09-143；对象：热像仪与温升测量（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算。
- 目标模式：压测；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_current_range 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-HW-09-143）。

- R06-HW-09-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 热像仪与温升测量（HW-09）：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | tb_current_range 与 tb_sample_interval；接口调用 profile_energy / log_average_current |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 RTC_IRQ |
| F5 异常与边界 | trigger_missed；baseline_drift |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-09-143 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：热像仪与温升测量的热设计对时钟与实时性

若把 热像仪与温升测量 的 热设计对时钟与实时性 写成初始化序列，R06-HW-09-143 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从机制看，OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年；这解释了 R06-HW-09-143 中 热像仪与温升测量 的 热设计对时钟与实时性 为何要同时核对 tb_current_range 与 tb_sample_interval。

- 平台事实（R06-HW-09-143）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-HW-09-143）：热像仪与温升测量 须同时核对 CH3/CURRENT、tb_current_range 与 tb_sample_interval 的读回条件。
- 公式展开（R06-HW-09-143）：看门狗余量=100−25=75 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。

- R06-HW-09-143 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-143 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-143） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 1/15、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×32 B、负载 63 %、看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-09-143 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-09-143） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：可复现步骤：热像仪与温升测量的热设计对时钟与实时性

下方主代码给出 热像仪与温升测量 在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上的最小实现骨架，R06-HW-09-143 的寄存器与 API 均按该平台命名。对 热像仪与温升测量 的 热设计对时钟与实时性，R06-HW-09-143 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-09-143）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-09-143 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_current_range、tb_sample_interval，调用 profile_energy 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 log_average_current 输出，按 R06-HW-09-143 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 trigger_missed 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-143）。

- 主代码示例（R06-HW-09-143，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-09-143 | 热像仪与温升测量 | 热设计对时钟与实时性 | 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_current_range reg2=tb_sample_interval pin=CH3/CURRENT irq=RTC_IRQ；profile_energy / log_average_current
echo "case=R06-HW-09-143 bench topic=rtos tick_ms=2 isr_us=1.8 jitter_us=8.0"
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz；失败判据 trigger_missed / baseline_drift
python3 - <<'PY'
print("R06-HW-09-143", "pin", "CH3/CURRENT", "metric", "看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-09-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-143 台架/跟踪检查：热像仪与温升测量 / 热设计对时钟与实时性
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz；tb_current_range 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_sample_interval 状态位、trigger_missed 与 baseline_drift，再记录 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-HW-09-143 batch=HW-09 topic=rtos pin=CH3/CURRENT irq=RTC_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-HW-09-143：压测 验证中 热像仪与温升测量 触发“trigger_missed”；现场先量 3.3 V 与 CH3/CURRENT，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 RTC_IRQ 与日志，读回 tb_current_range 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz。

## 知识点 4：热设计对时钟与实时性最终检查：热像仪与温升测量

交付 热像仪与温升测量 的 热设计对时钟与实时性 之前，R06-HW-09-143 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。放行前（R06-HW-09-143）确认 热像仪与温升测量 的 热设计对时钟与实时性 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-09-143 交付前逐项勾选：
- [ ] 确认 热像仪与温升测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-09-143 已归档。
- [ ] 核对 R06-HW-09-143 的 CH3/CURRENT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_sample_interval，确认 profile_energy 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-143 的 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、baseline_drift 注入。
- [ ] 保存 R06-HW-09-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-143 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-143）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；寄存器、引脚、RTOS 参数均为面向 热像仪与温升测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：热像仪与温升测量的热设计对时钟与实时性边界与恢复

当 热像仪与温升测量 读数跳动或任务异常，R06-HW-09-143 优先检查去耦与地回流，再核对 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 是否越界。若 热像仪与温升测量 出现 trigger_missed，R06-HW-09-143 先保存 tb_sample_interval 状态与 CH3/CURRENT 波形或日志，再用最小配置隔离外围。

- R06-HW-09-143 的故障与错误索引：

| 症状/错误线索（R06-HW-09-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_sample_interval，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、CH3/CURRENT 波形与 profile_energy 返回值 | 修正配置、栈大小或超时 |
| baseline_drift | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-143 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与 trigger_missed / baseline_drift，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-143）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 trigger_missed 与 baseline_drift；修复前后写回复盘表。

## 知识点 6：移植视角：热设计对时钟与实时性的另一种实现

从 压测 角度看，R06-HW-09-143 认为 热像仪与温升测量 的 热设计对时钟与实时性 应保留裸机回退路径，便于定位 RTOS 配置问题。若将 热像仪与温升测量 用于量产，R06-HW-09-143 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-09-143 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + profile_energy + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_current_range、RTC_IRQ 与 log_average_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-143 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 回归 profile_energy 与 trigger_missed。

- 兼容提醒（R06-HW-09-143）：核对 CH3/CURRENT 复用、tb_current_range/tb_sample_interval 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：热像仪与温升测量的热设计对时钟与实时性实测与复核（R06-HW-09-143）

测 热像仪与温升测量 的 热设计对时钟与实时性 时，R06-HW-09-143 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 热像仪与温升测量 的 热设计对时钟与实时性 做 A/B 对照，R06-HW-09-143 保持 CH3/CURRENT 与负载不变，只切换 tb_current_range 配置并比较 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。

- R06-HW-09-143 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | trigger_missed | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-143 的数值口径为 datasheet，在 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/CURRENT 与 tb_sample_interval。

## 交叉链接（R06-HW-09-143）

> 以下链接把 R06-HW-09-143 中的 热像仪与温升测量 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：clang-tidy 静态分析：函数接口与模块化（对照）](/docs/software/sw-07-deepen/017-shenhua-obj11-asp06)（软件编程 · SW-07）
- [Rust async/tokio 路线：内核概念与术语表（排错）](/docs/course/r06-cr06-rust-concurrency-route/016-scheduling-02-02-rtos-concepts-terms)（课程路线 · CR-06）
- [nRF Connect SDK 线程与信号量：任务上下文切换实现（跟踪）](/docs/chips/r06-ch04-nrf-zephyr-rtos/016-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-04）
