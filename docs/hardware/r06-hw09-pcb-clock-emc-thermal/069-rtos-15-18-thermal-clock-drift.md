---
category: hardware
description: 热像仪与温升测量的热设计对时钟与实时性：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- hardware
- hw-09
- RTOS并发调度
- topic/rtos
- rtos
- platform/bench
- new
title: 热像仪与温升测量：热设计对时钟与实时性（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 热像仪与温升测量：热设计对时钟与实时性（负载）

> 工程提醒：要求同时留存固件/SDK 版本、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 设置与示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 的测量证据。

## 知识点 1：热设计对时钟与实时性落点：热像仪与温升测量判定口径

面向热像仪与温升测量的热设计对时钟与实时性，不用“应该能跑”判断，而要求 CH1/WDI 波形、tb_log_interval 读回与日志三类证据。对热像仪与温升测量做热设计对时钟与实时性时，要求记录对象型号、tb_log_interval 复位值、CH1/WDI 外围电路与负载条件。

- 记录号：；对象：热像仪与温升测量（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算。
- 目标模式：负载；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/WDI 波形、tb_log_interval 读回与看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 热像仪与温升测量（HW-09）：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算 |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | tb_log_interval 与 tb_sample_interval；接口调用 profile_energy / log_average_current |
| F4 引脚/通道 | CH1/WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | baseline_drift；trigger_missed |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tb_log_interval到profile_energy：热像仪与温升测量配置

在负载实现中，把热像仪与温升测量的关键参数写成配置常量，禁止把看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 散落在多个文件。为复现，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tb_sample_interval 状态变化。

- 可复现步骤：
1. 确认实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_log_interval、tb_sample_interval，调用 profile_energy 并立即读回。
4. 以看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 CH1/WDI 波形或日志与 log_average_current 输出，按记录看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 baseline_drift 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
#  | 热像仪与温升测量 | 热设计对时钟与实时性 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_log_interval reg2=tb_sample_interval pin=CH1/WDI irq=WDT_IRQ；profile_energy / log_average_current
echo "case= bench topic=rtos tick_ms=2 isr_us=0.8 jitter_us=3.5"
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz；失败判据 baseline_drift / trigger_missed
python3 - <<'PY'
print("", "pin", "CH1/WDI", "metric", "看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA")
PY
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：热像仪与温升测量 / 热设计对时钟与实时性
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz；tb_log_interval 读回与写入一致，CH1/WDI 波形/电平正常
# 若失败：先查 tb_sample_interval 状态位、baseline_drift 与 trigger_missed，再记录 6 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words
echo "case= batch=HW-09 topic=rtos pin=CH1/WDI irq=WDT_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场：热像仪与温升测量的负载版本首次运行报 baseline_drift；检查发现 CH1/WDI 复用与默认配置冲突、tb_log_interval 写入顺序错误，按 log_average_current→profile_energy 修正并复测。

## 知识点 3：机制拆解：热设计对时钟与实时性如何作用于热像仪与温升测量

 给出的热像仪与温升测量关键条件是看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz，公式口径见本页 F6 行与下方基线表。状态机视角：热像仪与温升测量的热设计对时钟与实时性要覆盖创建、就绪、阻塞、恢复四类事件，baseline_drift 只是可观测表象之一。

- 平台事实：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口：热像仪与温升测量须同时核对 CH1/WDI、tb_log_interval 与 tb_sample_interval 的读回条件。
- 公式展开：看门狗余量=2000−500=1500 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B。

- 的公式口径按看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。|
| 关键数值 | 1.8 V、24 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×8 B、负载 57 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：热像仪与温升测量的负载版本差异与兼容

对照实验显示，热像仪与温升测量在看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 与相邻平台之间移植热像仪与温升测量时，先对齐时钟/优先级与接口电平，再迁移 profile_energy 调用。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + profile_energy + CH1/WDI | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_log_interval、WDT_IRQ 与 log_average_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 回归 profile_energy 与 baseline_drift。

- 兼容提醒：核对 CH1/WDI 复用、tb_log_interval/tb_sample_interval 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的热像仪与温升测量

对热像仪与温升测量做拉偏，把供电调到 1.8 V 的 ±10%、负载按看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 扩展 1.5 倍观察容差。复核热像仪与温升测量的热设计对时钟与实时性时，对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记核对版本与测试条件，确认数值适用于 2026-12-17。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | baseline_drift | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 条件下用示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/WDI 与 tb_sample_interval。

## 知识点 6：热像仪与温升测量验收清单与归档

在的 sign-off 清单里，任何未解释的 trigger_missed 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成热像仪与温升测量的热设计对时钟与实时性后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- 交付前逐项勾选：
- [ ] 确认热像仪与温升测量型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号已归档。
- [ ] 核对的 CH1/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_log_interval 与 tb_sample_interval，确认 profile_energy 调用成功且无 baseline_drift。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 与看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成负载边界测试：1.8 V 拉偏、负载 57% 与异常注入、trigger_missed 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；寄存器、引脚、RTOS 参数均为面向热像仪与温升测量的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：热像仪与温升测量的热设计对时钟与实时性边界与恢复

当热像仪与温升测量读数跳动或任务异常，优先检查去耦与地回流，再核对看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 是否越界。面对热像仪与温升测量的异常，按“供电 1.8 V→共地→CH1/WDI→tb_log_interval→WDT_IRQ→任务状态”六层排查。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/WDI 复用、时钟未起、tb_log_interval 未使能 | 读回 tb_log_interval 与 tb_sample_interval，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| baseline_drift | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CH1/WDI 波形与 profile_energy 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 与 baseline_drift / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 baseline_drift 与 trigger_missed；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的热像仪与温升测量与热设计对时钟与实时性放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [UART DMA 环形缓冲：上下文切换与 CPU 负载（对照）](/docs/software/r06-sw08-protocol-concurrency/045-concurrency-07-16-ctxswitch-cpuload)（软件编程 · SW-08）
- [课程实验规范与安全操作：工具链与跟踪环境（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-084)（课程路线 · CR-01）
- [STM32L4 低功耗 Tickless：多核/协核与 IPC（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/049-rtos-03-07-multicore-ipc-map)（芯片专栏 · CH-01）

---

**上一篇**：[晶振布局与地保护：硬件故障与复位根因定位（低功耗）](./068-isr-priority-02-20-fault-reset-rootcause.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[结温与 MCU 降频：内核供电域与实时响应（低功耗）](./070-scheduling-11-01-core-power-domain.md)
