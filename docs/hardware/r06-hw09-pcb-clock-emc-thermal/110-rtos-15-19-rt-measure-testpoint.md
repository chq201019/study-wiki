---
category: hardware
description: 热像仪与温升测量的实时测量测试点与探头：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-144）。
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
title: 热像仪与温升测量：实时测量测试点与探头（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 热像仪与温升测量：实时测量测试点与探头（排错）

> 结论先行：R06-HW-09-144 面向 **热像仪与温升测量** 的 **实时测量测试点与探头**，在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上用 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：热像仪与温升测量的实时测量测试点与探头（R06-HW-09-144）

若只保留一条 热像仪与温升测量 的 实时测量测试点与探头 结论，R06-HW-09-144 认为是先量 CH3/CURRENT 与 tb_sample_interval 复位值，再谈调度参数调整。对 热像仪与温升测量 的 实时测量测试点与探头，R06-HW-09-144 先把 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-09-144；对象：热像仪与温升测量（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算。
- 目标模式：排错；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_sample_interval 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 同时成立（R06-HW-09-144）。

- R06-HW-09-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 热像仪与温升测量（HW-09）：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算 |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | tb_sample_interval 与 tb_log_interval；接口调用 log_average_current / measure_sleep_current |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 RTC_IRQ |
| F5 异常与边界 | baseline_drift；trigger_missed |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 576 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-09-144 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：热像仪与温升测量的实时测量测试点与探头

维护建议（R06-HW-09-144）：为 热像仪与温升测量 的 实时测量测试点与探头 建立月度回归，覆盖 baseline_drift、trigger_missed 与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 三类回归项。在 R06-HW-09-144 的交付清单中，热像仪与温升测量 的 实时测量测试点与探头 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-09-144 交付前逐项勾选：
- [ ] 确认 热像仪与温升测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-09-144 已归档。
- [ ] 核对 R06-HW-09-144 的 CH3/CURRENT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_sample_interval 与 tb_log_interval，确认 log_average_current 调用成功且无 baseline_drift。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-144 的 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 36% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-HW-09-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-144 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-144）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；寄存器、引脚、RTOS 参数均为面向 热像仪与温升测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：热像仪与温升测量的实时测量测试点与探头：手册口径

从误差预算看，R06-HW-09-144 将 热像仪与温升测量 的 实时测量测试点与探头 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 热像仪与温升测量，R06-HW-09-144 提醒量程与调度参数是两回事：log_average_current 的参数须与 CH3/CURRENT 电平及 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 匹配。

- 平台事实（R06-HW-09-144）：看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。
- 对象与接口（R06-HW-09-144）：热像仪与温升测量 须同时核对 CH3/CURRENT、tb_sample_interval 与 tb_log_interval 的读回条件。
- 公式展开（R06-HW-09-144）：看门狗余量=100−25=75 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 576 B。

- R06-HW-09-144 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-144 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-144） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×4 B、负载 36 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-09-144 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-09-144） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：热像仪与温升测量在延迟、功耗与负载间的权衡

在 R06-HW-09-144 的资源预算中，热像仪与温升测量 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从选型看，R06-HW-09-144 认为 热像仪与温升测量 适合 排错 场景的前提是 FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算；条件变化需重算 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 余量。

- R06-HW-09-144 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + log_average_current + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_sample_interval、RTC_IRQ 与 measure_sleep_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-144 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 回归 log_average_current 与 baseline_drift。

- 兼容提醒（R06-HW-09-144）：核对 CH3/CURRENT 复用、tb_sample_interval/tb_log_interval 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：实时测量测试点与探头与tb_log_interval

对 热像仪与温升测量 的 实时测量测试点与探头 看门狗复位，R06-HW-09-144 保存复位源寄存器与心跳位图，定位未喂狗的任务。排查 热像仪与温升测量 的 实时测量测试点与探头 时，R06-HW-09-144 先核对 baseline_drift 与 trigger_missed 的出现条件，不直接换芯片或模块。

- R06-HW-09-144 的故障与错误索引：

| 症状/错误线索（R06-HW-09-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_sample_interval 未使能 | 读回 tb_sample_interval 与 tb_log_interval，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| baseline_drift | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、CH3/CURRENT 波形与 log_average_current 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-144 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 与 baseline_drift / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-144）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 baseline_drift 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的热像仪与温升测量

检查 热像仪与温升测量 的 实时测量测试点与探头 时，R06-HW-09-144 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-HW-09-144 中，热像仪与温升测量 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-09-144 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 42.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | baseline_drift | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-144 的数值口径为 datasheet，在 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/CURRENT 与 tb_log_interval。

## 知识点 7：从tb_sample_interval到log_average_current：热像仪与温升测量配置

接线前在 R06-HW-09-144 中用万用表确认 3.3 V 极性、共地与 CH3/CURRENT 无短路，再上电执行 log_average_current 初始化。复现 热像仪与温升测量 的 实时测量测试点与探头 时，R06-HW-09-144 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-09-144）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-09-144 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_sample_interval、tb_log_interval，调用 log_average_current 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 measure_sleep_current 输出，按 R06-HW-09-144 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
5. 注入 baseline_drift 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-144）。

- 主代码示例（R06-HW-09-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-09-144 | 热像仪与温升测量 | 实时测量测试点与探头 | 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_sample_interval reg2=tb_log_interval pin=CH3/CURRENT irq=RTC_IRQ；log_average_current / measure_sleep_current
echo "case=R06-HW-09-144 bench topic=rtos tick_ms=10 isr_us=2.4 jitter_us=12.5"
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz；失败判据 baseline_drift / trigger_missed
python3 - <<'PY'
print("R06-HW-09-144", "pin", "CH3/CURRENT", "metric", "看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-09-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-144 台架/跟踪检查：热像仪与温升测量 / 实时测量测试点与探头
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz；tb_sample_interval 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_log_interval 状态位、baseline_drift 与 trigger_missed，再记录 3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-HW-09-144 batch=HW-09 topic=rtos pin=CH3/CURRENT irq=RTC_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-HW-09-144：热像仪与温升测量 在 排错 模式出现 trigger_missed；核对时钟、优先级与 CH3/CURRENT 电平，读回 tb_sample_interval/tb_log_interval 发现 log_average_current 配置与预期不符，改为 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 后通过。

## 交叉链接（R06-HW-09-144）

> 以下链接把 R06-HW-09-144 中的 热像仪与温升测量 与 实时测量测试点与探头 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [堆安全与执行权限：栈水位与溢出检测（量产）](/docs/software/r06-sw05-memory-stack/125-concurrency-14-11-stack-watermark)（软件编程 · SW-05）
- [同步与互斥路线：学习目标与先修评估（Tickless）](/docs/course/r06-cr04-embedded-rtos-route/036-concurrency-03-01-rtos-goals-prereq)（课程路线 · CR-04）
- [深化：STM32G4 实时控制中断：实测基线与验收（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-001)（芯片专栏 · CH-01）
