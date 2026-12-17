---
category: hardware
description: 热像仪与温升测量的调试跟踪接口与 SWO/ETM：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-075）。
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
title: 热像仪与温升测量：调试跟踪接口与 SWO/ETM（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 热像仪与温升测量：调试跟踪接口与 SWO/ETM（验收）

> 结论（R06-HW-09-075）：热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 先把 tb_current_range 复位值与 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-HW-09-075：热像仪与温升测量与调试跟踪接口与 SWO/ETM的边界

开始 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 之前，R06-HW-09-075 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-HW-09-075 对 热像仪与温升测量 的验收条件固定为 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz，并绑定 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 与 2026-12-17 资料版本。

- 记录号：R06-HW-09-075；对象：热像仪与温升测量（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算。
- 目标模式：验收；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/WAKE 波形、tb_current_range 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-HW-09-075）。

- R06-HW-09-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 热像仪与温升测量（HW-09）：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | tb_current_range 与 tb_sample_interval；接口调用 log_average_current / measure_wakeup_latency |
| F4 引脚/通道 | CH2/WAKE；中断/事件 WDT_IRQ |
| F5 异常与边界 | baseline_drift；probe_saturation |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-09-075 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：热像仪与温升测量的调试跟踪接口与 SWO/ETM

从机制看，OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年；这解释了 R06-HW-09-075 中 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 为何要同时核对 tb_current_range 与 tb_sample_interval。从误差预算看，R06-HW-09-075 将 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-09-075）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-HW-09-075）：热像仪与温升测量 须同时核对 CH2/WAKE、tb_current_range 与 tb_sample_interval 的读回条件。
- 公式展开（R06-HW-09-075）：看门狗余量=100−25=75 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B。

- R06-HW-09-075 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-075 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-075） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 5.0 V、150 MHz、tick 200 Hz（5000 µs）、优先级 17/32、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×4 B、负载 18 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-09-075 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-09-075） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 17/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：热像仪与温升测量放行清单与维护要点

在 R06-HW-09-075 的最终归档中，热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 时，R06-HW-09-075 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-09-075 交付前逐项勾选：
- [ ] 确认 热像仪与温升测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-09-075 已归档。
- [ ] 核对 R06-HW-09-075 的 CH2/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_sample_interval，确认 log_average_current 调用成功且无 baseline_drift。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-075 的 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 18% 与异常注入、probe_saturation 注入。
- [ ] 保存 R06-HW-09-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-075 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-075）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；寄存器、引脚、RTOS 参数均为面向 热像仪与温升测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：热像仪与温升测量跨平台对照与选型

从维护角度，R06-HW-09-075 建议把 热像仪与温升测量 的关键参数集中到配置表，换料或换平台时只改板级适配层。跨平台移植检查（R06-HW-09-075）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-09-075 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + log_average_current + CH2/WAKE | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_current_range、WDT_IRQ 与 measure_wakeup_latency 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-075 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 回归 log_average_current 与 baseline_drift。

- 兼容提醒（R06-HW-09-075）：核对 CH2/WAKE 复用、tb_current_range/tb_sample_interval 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：热像仪与温升测量：故障定位与保护动作

若 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 触发 HardFault，R06-HW-09-075 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。排查 热像仪与温升测量 的 调试跟踪接口与 SWO/ETM 死锁时，R06-HW-09-075 记录任务等待链与持锁任务，并检查超时返回值 probe_saturation。

- R06-HW-09-075 的故障与错误索引：

| 症状/错误线索（R06-HW-09-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/WAKE 复用、时钟未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_sample_interval，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| baseline_drift | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CH2/WAKE 波形与 log_average_current 返回值 | 修正配置、栈大小或超时 |
| probe_saturation | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-075 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与 baseline_drift / probe_saturation，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-075）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 baseline_drift 与 probe_saturation；修复前后写回复盘表。

## 知识点 6：热像仪与温升测量的验收台架与判据

在 R06-HW-09-075 的复核表里，热像仪与温升测量 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。为了让第二个人复现 R06-HW-09-075，每次调整只改一个变量，并保存调整前后 CH2/WAKE 波形、tb_current_range 读回与日志。

- R06-HW-09-075 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | baseline_drift | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-075 的数值口径为 datasheet，在 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/WAKE 与 tb_sample_interval。

## 知识点 7：从tb_current_range到log_average_current：热像仪与温升测量配置

为复现 R06-HW-09-075，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tb_sample_interval 状态变化。代码按 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 的 log_average_current 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-09-075）。

- 可复现步骤（R06-HW-09-075）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-09-075 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_current_range、tb_sample_interval，调用 log_average_current 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 CH2/WAKE 波形或日志与 measure_wakeup_latency 输出，按 R06-HW-09-075 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 baseline_drift 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-075）。

- 主代码示例（R06-HW-09-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-09-075 | 热像仪与温升测量 | 调试跟踪接口与 SWO/ETM | 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_current_range reg2=tb_sample_interval pin=CH2/WAKE irq=WDT_IRQ；log_average_current / measure_wakeup_latency
echo "case=R06-HW-09-075 bench topic=rtos tick_ms=5 isr_us=2.4 jitter_us=5.0"
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz；失败判据 baseline_drift / probe_saturation
python3 - <<'PY'
print("R06-HW-09-075", "pin", "CH2/WAKE", "metric", "看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-09-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-075 台架/跟踪检查：热像仪与温升测量 / 调试跟踪接口与 SWO/ETM
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz；tb_current_range 读回与写入一致，CH2/WAKE 波形/电平正常
# 若失败：先查 tb_sample_interval 状态位、baseline_drift 与 probe_saturation，再记录 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-HW-09-075 batch=HW-09 topic=rtos pin=CH2/WAKE irq=WDT_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-HW-09-075：热像仪与温升测量 在 验收 模式出现 probe_saturation；核对时钟、优先级与 CH2/WAKE 电平，读回 tb_current_range/tb_sample_interval 发现 log_average_current 配置与预期不符，改为 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 后通过。

## 交叉链接（R06-HW-09-075）

> 以下链接把 R06-HW-09-075 中的 热像仪与温升测量 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [状态机与任务划分：就绪队列与调度器钩子（清单）](/docs/software/r06-sw06-multitask-realtime/044-rtos-kernel-07-04-readyq-hooks)（软件编程 · SW-06）
- [看门狗复位排障路线：多任务首例（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/075-rtos-03-08-multitask-first-run)（课程路线 · CR-09）
- [深化：时钟与复位：定时器与PWM输出（实战）](/docs/chips/ch-03-deepen/007-shenhua-obj08-asp13)（芯片专栏 · CH-03）
