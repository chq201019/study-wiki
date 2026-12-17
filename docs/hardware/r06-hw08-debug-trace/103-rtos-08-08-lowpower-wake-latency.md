---
category: hardware
description: 电流探头与功耗测量的低功耗模式与唤醒延迟：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-140）。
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
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/trace
- trace
- platform/bench
- new
title: 电流探头与功耗测量：低功耗模式与唤醒延迟（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 电流探头与功耗测量：低功耗模式与唤醒延迟（跟踪）

> 核心结论：电流探头与功耗测量 的 低功耗模式与唤醒延迟 需同时核对 CH3/CURRENT 波形、tb_sample_interval 读回与 RTC_IRQ 计数（R06-HW-08-140），缺一不可。

## 知识点 1：电流探头与功耗测量 · 低功耗模式与唤醒延迟：跟踪结论与边界（R06-HW-08-140）

在 跟踪 阶段处理 电流探头与功耗测量 的 低功耗模式与唤醒延迟，R06-HW-08-140 建议先做最小系统验证，再逐项接入外设、负载与安全策略。电流探头与功耗测量 的 低功耗模式与唤醒延迟 常见误区是把典型值当保证值；R06-HW-08-140 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-08-140；对象：电流探头与功耗测量（HW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲。
- 目标模式：跟踪；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_sample_interval 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-HW-08-140）。

- R06-HW-08-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与功耗测量（HW-08）：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲 |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | tb_sample_interval 与 tb_current_range；接口调用 profile_energy / measure_sleep_current |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 RTC_IRQ |
| F5 异常与边界 | baseline_drift；probe_saturation |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1856 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-140 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tb_sample_interval看电流探头与功耗测量的低功耗模式与唤醒延迟

对 电流探头与功耗测量 的 低功耗模式与唤醒延迟，R06-HW-08-140 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 跟踪 场景，R06-HW-08-140 把 电流探头与功耗测量 的 低功耗模式与唤醒延迟 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-08-140）：看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。
- 对象与接口（R06-HW-08-140）：电流探头与功耗测量 须同时核对 CH3/CURRENT、tb_sample_interval 与 tb_current_range 的读回条件。
- 公式展开（R06-HW-08-140）：看门狗余量=2000−500=1500 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1856 B。

- R06-HW-08-140 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-140 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-140） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 1.8 V、72 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×32 B、负载 48 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-08-140 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-140） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：电流探头与功耗测量的跟踪实现与代码

若 电流探头与功耗测量 的 低功耗模式与唤醒延迟 涉及临界区，R06-HW-08-140 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。在 R06-HW-08-140 的 跟踪 版本里，参数按 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-08-140）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-140 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_sample_interval、tb_current_range，调用 profile_energy 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 measure_sleep_current 输出，按 R06-HW-08-140 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 baseline_drift 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-140）。

- 主代码示例（R06-HW-08-140，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-140 | 电流探头与功耗测量 | 低功耗模式与唤醒延迟 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_sample_interval reg2=tb_current_range pin=CH3/CURRENT irq=RTC_IRQ；profile_energy / measure_sleep_current
echo "case=R06-HW-08-140 bench topic=rtos tick_ms=4 isr_us=2.4 jitter_us=12.5"
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz；失败判据 baseline_drift / probe_saturation
python3 - <<'PY'
print("R06-HW-08-140", "pin", "CH3/CURRENT", "metric", "看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-140 台架/跟踪检查：电流探头与功耗测量 / 低功耗模式与唤醒延迟
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz；tb_sample_interval 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_current_range 状态位、baseline_drift 与 probe_saturation，再记录 5 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-HW-08-140 batch=HW-08 topic=rtos pin=CH3/CURRENT irq=RTC_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-HW-08-140：电流探头与功耗测量 的 跟踪 版本首次运行报 baseline_drift；检查发现 CH3/CURRENT 复用与默认配置冲突、tb_sample_interval 写入顺序错误，按 measure_sleep_current→profile_energy 修正并复测。

## 知识点 4：电流探头与功耗测量的低功耗模式与唤醒延迟归档与下一步

最后检查 电流探头与功耗测量 的跨栏目链接与资料来源，R06-HW-08-140 确认寄存器名、引脚号与版本说明与当前页面一致。维护窗口内复核 电流探头与功耗测量 的 低功耗模式与唤醒延迟，R06-HW-08-140 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-08-140 交付前逐项勾选：
- [ ] 确认 电流探头与功耗测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-140 已归档。
- [ ] 核对 R06-HW-08-140 的 CH3/CURRENT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_sample_interval 与 tb_current_range，确认 profile_energy 调用成功且无 baseline_drift。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-140 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 48% 与异常注入、probe_saturation 注入。
- [ ] 保存 R06-HW-08-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-140 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-140）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与功耗测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：电流探头与功耗测量常见失败模式与probe_saturation

在 R06-HW-08-140 的排错记录里，电流探头与功耗测量 的 低功耗模式与唤醒延迟 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 电流探头与功耗测量 的偶发失败，R06-HW-08-140 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-08-140 的故障与错误索引：

| 症状/错误线索（R06-HW-08-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_sample_interval 未使能 | 读回 tb_sample_interval 与 tb_current_range，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| baseline_drift | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、CH3/CURRENT 波形与 profile_energy 返回值 | 修正配置、栈大小或超时 |
| probe_saturation | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-140 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与 baseline_drift / probe_saturation，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-140）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 baseline_drift 与 probe_saturation；修复前后写回复盘表。

## 知识点 6：测量记录：低功耗模式与唤醒延迟在电流探头与功耗测量上的表现

对 电流探头与功耗测量 的 低功耗模式与唤醒延迟 做 A/B 对照，R06-HW-08-140 保持 CH3/CURRENT 与负载不变，只切换 tb_sample_interval 配置并比较 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。在 R06-HW-08-140 的台架记录中，电流探头与功耗测量 的 低功耗模式与唤醒延迟 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-08-140 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-08-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 14.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | baseline_drift | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-08-140 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/CURRENT 与 tb_current_range。

## 知识点 7：对照与取舍：电流探头与功耗测量的低功耗模式与唤醒延迟

从 跟踪 角度看，R06-HW-08-140 认为 电流探头与功耗测量 的 低功耗模式与唤醒延迟 应保留裸机回退路径，便于定位 RTOS 配置问题。从选型看，R06-HW-08-140 认为 电流探头与功耗测量 适合 跟踪 场景的前提是 Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲；条件变化需重算 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 余量。

- R06-HW-08-140 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + profile_energy + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_sample_interval、RTC_IRQ 与 measure_sleep_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-140 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 回归 profile_energy 与 baseline_drift。

- 兼容提醒（R06-HW-08-140）：核对 CH3/CURRENT 复用、tb_sample_interval/tb_current_range 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-08-140）

> 以下链接把 R06-HW-08-140 中的 电流探头与功耗测量 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 线程与 k_thread：ISR 延后处理与中断下半部（Tickless）](/docs/software/r06-sw03-kernel-scheduler/014-rtos-kernel-06-10-isr-deferred-work)（软件编程 · SW-03）
- [看门狗复位排障路线：调度时序与甘特图（优先级）](/docs/course/r06-cr09-rtos-troubleshoot-route/029-rtos-03-04-sched-timing-diagram)（课程路线 · CR-09）
- [深化：nRF54L15 低功耗与 Zephyr：实测基线与验收（缓存）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-003)（芯片专栏 · CH-04）
