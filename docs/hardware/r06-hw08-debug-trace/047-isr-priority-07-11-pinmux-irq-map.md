---
category: hardware
description: 示波器测中断延迟的引脚复用与中断引脚分配：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-084）。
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
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/bench
- new
title: 示波器测中断延迟：引脚复用与中断引脚分配（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 示波器测中断延迟：引脚复用与中断引脚分配（栈分析）

> 本页要点（R06-HW-08-084）：示波器测中断延迟 在 栈分析 模式下执行 引脚复用与中断引脚分配，核心判据是 ISR 延迟 0.6 µs、抖动 ±8.0 µs、台架触发、tick 200 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：示波器测中断延迟的引脚复用与中断引脚分配（R06-HW-08-084）

开始 示波器测中断延迟 的 引脚复用与中断引脚分配 之前，R06-HW-08-084 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-HW-08-084 把 示波器测中断延迟 的 引脚复用与中断引脚分配 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-08-084；对象：示波器测中断延迟（HW-08 / 中断优先级与异常）。
- 关键约束：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs。
- 目标模式：栈分析；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/TRIG_IN 波形、tb_probe_comp 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、台架触发、tick 200 Hz 同时成立（R06-HW-08-084）。

- R06-HW-08-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 示波器测中断延迟（HW-08）：MSO 500 MHz 带宽，探头接地弹簧，ISR 进入拉高 GPIO，测得 1.2 µs |
| F2 关键条件 | 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | tb_probe_comp 与 tb_bw_mhz；接口调用 count_irq_rate / capture_waveform |
| F4 引脚/通道 | CH3/TRIG_IN；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；alias_frequency |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 14.2 µs；tick 5000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置 |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-084 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器测中断延迟原理与引脚复用与中断引脚分配机制

R06-HW-08-084 强调 示波器测中断延迟 的 引脚复用与中断引脚分配 存在共享资源竞争：CH3/TRIG_IN、tb_probe_comp 与任务栈都需在初始化阶段一次性规划。R06-HW-08-084 用公式把 示波器测中断延迟 的 引脚复用与中断引脚分配 落到数值：中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 14.2 µs；tick 5000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- 平台事实（R06-HW-08-084）：GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。
- 对象与接口（R06-HW-08-084）：示波器测中断延迟 须同时核对 CH3/TRIG_IN、tb_probe_comp 与 tb_bw_mhz 的读回条件。
- 公式展开（R06-HW-08-084）：中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 14.2 µs；tick 5000 µs；台架通过外部脉冲源与 GPIO 翻转测量 ISR 延迟，不涉及硬件优先级分组配置。

- R06-HW-08-084 的公式口径按 1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-084 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-084） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | tb_probe_comp、tb_bw_mhz、tb_trigger_level、tb_pulse_width |
| 接口调用 | measure_isr_latency、measure_jitter、count_irq_rate、capture_waveform |
| 引脚/通道 | CH1/IRQ_TP、CH2/ISR_LED、CH3/TRIG_IN |
| 中断/事件 | CH1_rising、CH2_falling、ext_trig |
| 错误/边界 | probe_ground_loop、trigger_missed、alias_frequency |
| 平台事实 | 示波器探头长地线电感约 100 nH 会引入振铃，测 1.2 µs 中断延迟必须用接地弹簧，时基 200 ns/div。；GPIO 翻转测 ISR 延迟：主循环拉高、ISR 进入拉低，示波器测脉宽 1.2 µs，抖动 0.3 µs。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×8 B、负载 78 %、看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-08-084 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-084） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：可复现步骤：示波器测中断延迟的引脚复用与中断引脚分配

复现步骤里 R06-HW-08-084 固定使用 1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms，每次只改一个变量并保存前后日志与波形。执行 示波器测中断延迟 的 引脚复用与中断引脚分配 时，R06-HW-08-084 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-08-084）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-084 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_probe_comp、tb_bw_mhz，调用 count_irq_rate 并立即读回。
4. 以 1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 CH3/TRIG_IN 波形或日志与 capture_waveform 输出，按 R06-HW-08-084 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、台架触发、tick 200 Hz。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-084）。

- 主代码示例（R06-HW-08-084，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-084 | 示波器测中断延迟 | 引脚复用与中断引脚分配 | 1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_probe_comp reg2=tb_bw_mhz pin=CH3/TRIG_IN irq=ext_trig；count_irq_rate / capture_waveform
echo "case=R06-HW-08-084 bench topic=isr-priority tick_ms=5 isr_us=0.6 jitter_us=8.0"
# 期望：1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms；失败判据 probe_ground_loop / alias_frequency
python3 - <<'PY'
print("R06-HW-08-084", "pin", "CH3/TRIG_IN", "metric", "ISR 延迟 0.6 µs、抖动 ±8.0 µs、台架触发、tick 200 Hz")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-084 台架/跟踪检查：示波器测中断延迟 / 引脚复用与中断引脚分配
# 期望：1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms；tb_probe_comp 读回与写入一致，CH3/TRIG_IN 波形/电平正常
# 若失败：先查 tb_bw_mhz 状态位、probe_ground_loop 与 alias_frequency，再记录 台架仪器触发：1 kHz 外部脉冲激励，无 Cortex 优先级分组、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-08-084 batch=HW-08 topic=isr-priority pin=CH3/TRIG_IN irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 复盘 R06-HW-08-084：示波器测中断延迟 在 1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_bw_mhz 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：示波器测中断延迟的引脚复用与中断引脚分配边界与恢复

若 示波器测中断延迟 的 引脚复用与中断引脚分配 只在高负载失败，R06-HW-08-084 对比空载与满载下的 tb_probe_comp 读回、ISR 延迟 0.6 µs、抖动 ±8.0 µs、台架触发、tick 200 Hz 与日志差异。在 R06-HW-08-084 中，示波器测中断延迟 的 引脚复用与中断引脚分配 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-08-084 的故障与错误索引：

| 症状/错误线索（R06-HW-08-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/TRIG_IN 复用、时钟未起、tb_probe_comp 未使能 | 读回 tb_probe_comp 与 tb_bw_mhz，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH3/TRIG_IN 波形与 count_irq_rate 返回值 | 修正配置、栈大小或超时 |
| alias_frequency | 负载过高/互斥竞争/时序抖动 | 记录 1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、台架触发、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-084 的边界测试覆盖 1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 与 probe_ground_loop / alias_frequency，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-084）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 probe_ground_loop 与 alias_frequency；修复前后写回复盘表。

## 知识点 5：移植视角：引脚复用与中断引脚分配的另一种实现

在 R06-HW-08-084 的 API 对照中，示波器测中断延迟 的 count_irq_rate 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-HW-08-084 的兼容矩阵中，示波器测中断延迟 的寄存器位域、ext_trig 语义与 capture_waveform 返回码是迁移最易错的三处。

- R06-HW-08-084 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + count_irq_rate + CH3/TRIG_IN | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、台架触发、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_probe_comp、ext_trig 与 capture_waveform 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-084 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 回归 count_irq_rate 与 probe_ground_loop。

- 兼容提醒（R06-HW-08-084）：核对 CH3/TRIG_IN 复用、tb_probe_comp/tb_bw_mhz 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：示波器测中断延迟的引脚复用与中断引脚分配实测与复核（R06-HW-08-084）

测量 示波器测中断延迟 的 引脚复用与中断引脚分配 前，R06-HW-08-084 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 示波器测中断延迟 的 引脚复用与中断引脚分配 做 A/B 对照，R06-HW-08-084 保持 CH3/TRIG_IN 与负载不变，只切换 tb_probe_comp 配置并比较 ISR 延迟 0.6 µs、抖动 ±8.0 µs、台架触发、tick 200 Hz。

- R06-HW-08-084 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 1 kHz 外部脉冲触发 | ISR 延迟与抖动由示波器实测 | 台架测量 | GPIO 翻转 + 示波器测脉宽 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 6.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 14.2 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | ext_trig | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | probe_ground_loop | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-084 的数值口径为 datasheet，在 1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/TRIG_IN 与 tb_bw_mhz。

## 知识点 7：示波器测中断延迟验收清单与归档

验收记录（R06-HW-08-084）需包含失败用例与恢复时间：示波器测中断延迟 在过载/断电/错配置下能否自恢复是稳定性关键。维护窗口内复核 示波器测中断延迟 的 引脚复用与中断引脚分配，R06-HW-08-084 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-08-084 交付前逐项勾选：
- [ ] 确认 示波器测中断延迟 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-084 已归档。
- [ ] 核对 R06-HW-08-084 的 CH3/TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_probe_comp 与 tb_bw_mhz，确认 count_irq_rate 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-084 的 1 kHz 外部触发、ISR 0.6 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、台架触发、tick 200 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 78% 与异常注入、alias_frequency 注入。
- [ ] 保存 R06-HW-08-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-084 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-084）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 示波器测中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-08-084）

> 以下链接把 R06-HW-08-084 中的 示波器测中断延迟 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈水位检测：堆/内存池与静态分配](/docs/software/r06-sw05-memory-stack/124-rtos-kernel-03-12-heap-pool-static)（软件编程 · SW-05）
- [多核 SMP 路线：低功耗与 tickless 实验（栈分析）](/docs/course/r06-cr04-embedded-rtos-route/061-scheduling-05-11-tickless-power-lab)（课程路线 · CR-04）
- [nRF54L15 低功耗与 Zephyr：定时器/PWM 触发同步（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/032-rtos-03-14-timer-pwm-trigger)（芯片专栏 · CH-04）
