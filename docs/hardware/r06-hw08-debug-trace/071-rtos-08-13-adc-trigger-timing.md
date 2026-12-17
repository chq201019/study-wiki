---
category: hardware
description: 电流探头与功耗测量的ADC/比较器触发与时序：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-108）。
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
- platform/bench
- new
title: 电流探头与功耗测量：ADC/比较器触发与时序（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 电流探头与功耗测量：ADC/比较器触发与时序（缓存）

> 本页要点（R06-HW-08-108）：电流探头与功耗测量 在 缓存 模式下执行 ADC/比较器触发与时序，核心判据是 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：电流探头与功耗测量的ADC/比较器触发与时序：缓存适用条件

R06-HW-08-108 关注的不是孤立读数，而是 电流探头与功耗测量 从 CH2/WAKE 激励到 tb_energy_s 状态再到 measure_sleep_current 返回值的证据链。R06-HW-08-108 将 电流探头与功耗测量 的 ADC/比较器触发与时序 视为实时性问题：任何超时、抖动或阻塞都要落到 tb_log_interval 与 WDT_IRQ 的具体证据。

- 记录号：R06-HW-08-108；对象：电流探头与功耗测量（HW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲。
- 目标模式：缓存；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/WAKE 波形、tb_energy_s 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-HW-08-108）。

- R06-HW-08-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与功耗测量（HW-08）：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | tb_energy_s 与 tb_log_interval；接口调用 measure_sleep_current / measure_wakeup_latency |
| F4 引脚/通道 | CH2/WAKE；中断/事件 WDT_IRQ |
| F5 异常与边界 | trigger_missed；baseline_drift |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 384 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-108 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：电流探头与功耗测量与相邻方案对照

在 R06-HW-08-108 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从维护角度，R06-HW-08-108 建议把 电流探头与功耗测量 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-08-108 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_sleep_current + CH2/WAKE | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_energy_s、WDT_IRQ 与 measure_wakeup_latency 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-108 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 回归 measure_sleep_current 与 trigger_missed。

- 兼容提醒（R06-HW-08-108）：核对 CH2/WAKE 复用、tb_energy_s/tb_log_interval 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：电流探头与功耗测量的ADC/比较器触发与时序

测 电流探头与功耗测量 的 ADC/比较器触发与时序 时，R06-HW-08-108 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-HW-08-108 中，电流探头与功耗测量 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-08-108 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-08-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | trigger_missed | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-08-108 的数值口径为 datasheet，在 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/WAKE 与 tb_log_interval。

## 知识点 4：电流探头与功耗测量验收清单与归档

对 电流探头与功耗测量 的 ADC/比较器触发与时序 签署验收时，R06-HW-08-108 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 电流探头与功耗测量 的跨栏目链接与资料来源，R06-HW-08-108 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-08-108 交付前逐项勾选：
- [ ] 确认 电流探头与功耗测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-108 已归档。
- [ ] 核对 R06-HW-08-108 的 CH2/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_energy_s 与 tb_log_interval，确认 measure_sleep_current 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-108 的 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 63% 与异常注入、baseline_drift 注入。
- [ ] 保存 R06-HW-08-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-108 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-108）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与功耗测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从WDT_IRQ查电流探头与功耗测量的ADC/比较器触发与时序异常

如果 电流探头与功耗测量 在低功耗唤醒后失效，R06-HW-08-108 检查 tb_energy_s 是否掉电复位、时钟是否稳定与 CH2/WAKE 电平。在 R06-HW-08-108 中，电流探头与功耗测量 的 trigger_missed 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-08-108 的故障与错误索引：

| 症状/错误线索（R06-HW-08-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/WAKE 复用、时钟未起、tb_energy_s 未使能 | 读回 tb_energy_s 与 tb_log_interval，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CH2/WAKE 波形与 measure_sleep_current 返回值 | 修正配置、栈大小或超时 |
| baseline_drift | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-108 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与 trigger_missed / baseline_drift，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-108）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 trigger_missed 与 baseline_drift；修复前后写回复盘表。

## 知识点 6：公式与事实：电流探头与功耗测量的ADC/比较器触发与时序

在 R06-HW-08-108 中，电流探头与功耗测量 的 ADC/比较器触发与时序 依赖 measure_sleep_current 与 measure_wakeup_latency 的协作，任一返回错误都会让 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 偏离预期。从手册视角，电流探头与功耗测量 的 ADC/比较器触发与时序 对应 tb_energy_s、tb_log_interval 与 WDT_IRQ 三组资源，R06-HW-08-108 逐项核对位域与复位值。

- 平台事实（R06-HW-08-108）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-HW-08-108）：电流探头与功耗测量 须同时核对 CH2/WAKE、tb_energy_s 与 tb_log_interval 的读回条件。
- 公式展开（R06-HW-08-108）：看门狗余量=100−25=75 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 384 B。

- R06-HW-08-108 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-108 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-108） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 192 words（768 B）、堆 24 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×8 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-08-108 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-108） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：ADC/比较器触发与时序实操：电流探头与功耗测量接线与初始化

下方主代码给出 电流探头与功耗测量 在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上的最小实现骨架，R06-HW-08-108 的寄存器与 API 均按该平台命名。面向 电流探头与功耗测量 的 ADC/比较器触发与时序，R06-HW-08-108 按下面 缓存 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-08-108）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-108 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH2/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_energy_s、tb_log_interval，调用 measure_sleep_current 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 CH2/WAKE 波形或日志与 measure_wakeup_latency 输出，按 R06-HW-08-108 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 trigger_missed 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-108）。

- 主代码示例（R06-HW-08-108，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-108 | 电流探头与功耗测量 | ADC/比较器触发与时序 | 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_energy_s reg2=tb_log_interval pin=CH2/WAKE irq=WDT_IRQ；measure_sleep_current / measure_wakeup_latency
echo "case=R06-HW-08-108 bench topic=rtos tick_ms=1 isr_us=4.6 jitter_us=5.0"
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz；失败判据 trigger_missed / baseline_drift
python3 - <<'PY'
print("R06-HW-08-108", "pin", "CH2/WAKE", "metric", "看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-108 台架/跟踪检查：电流探头与功耗测量 / ADC/比较器触发与时序
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz；tb_energy_s 读回与写入一致，CH2/WAKE 波形/电平正常
# 若失败：先查 tb_log_interval 状态位、trigger_missed 与 baseline_drift，再记录 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-HW-08-108 batch=HW-08 topic=rtos pin=CH2/WAKE irq=WDT_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-HW-08-108：缓存 验证中 电流探头与功耗测量 触发“trigger_missed”；现场先量 3.3 V 与 CH2/WAKE，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 WDT_IRQ 与日志，读回 tb_energy_s 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz。

## 交叉链接（R06-HW-08-108）

> 以下链接把 R06-HW-08-108 中的 电流探头与功耗测量 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [状态机与任务划分：就绪队列与调度器钩子（量产）](/docs/software/r06-sw06-multitask-realtime/021-rtos-kernel-07-04-readyq-hooks)（软件编程 · SW-06）
- [Linux 调度与实时性路线：多核/双核实验（验收）](/docs/course/r06-cr07-linux-rt-kernel-route/008-scheduling-04-14-multicore-lab)（课程路线 · CR-07）
- [CH32V307 PLIC 与 RTOS：DMA 与中断并发（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/002-isr-priority-02-15-dma-irq-concurrency)（芯片专栏 · CH-06）
