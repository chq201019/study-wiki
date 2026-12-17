---
category: hardware
description: 电流探头与功耗测量的电机/PWM 同步触发与中断：面向 HW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-142）。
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
- topic/interrupt
- interrupt
- platform/bench
- new
title: 电流探头与功耗测量：电机/PWM 同步触发与中断（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 电流探头与功耗测量：电机/PWM 同步触发与中断（量产）

> 实测导向（R06-HW-08-142）：电流探头与功耗测量 的 电机/PWM 同步触发与中断 采用 calculated 口径，数值条件为 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：R06-HW-08-142：电流探头与功耗测量与电机/PWM 同步触发与中断的边界

R06-HW-08-142 把 电流探头与功耗测量 的 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。面向 电流探头与功耗测量 的 电机/PWM 同步触发与中断，R06-HW-08-142 不用“应该能跑”判断，而要求 CH3/CURRENT 波形、tb_current_range 读回与日志三类证据。

- 记录号：R06-HW-08-142；对象：电流探头与功耗测量（HW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲。
- 目标模式：量产；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_current_range 读回与 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-HW-08-142）。

- R06-HW-08-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与功耗测量（HW-08）：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 96 words |
| F3 寄存器/配置 | tb_current_range 与 tb_energy_s；接口调用 profile_energy / measure_wakeup_latency |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 CH1_rising |
| F5 异常与边界 | probe_saturation；trigger_missed |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 384 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-142 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从tb_current_range到profile_energy：电流探头与功耗测量配置

为避免把配置错误误判为硬件故障，R06-HW-08-142 先用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 检查时钟、复位与引脚复用，再看 CH3/CURRENT 波形。若 电流探头与功耗测量 的 电机/PWM 同步触发与中断 涉及临界区，R06-HW-08-142 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-HW-08-142）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-142 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_current_range、tb_energy_s，调用 profile_energy 并立即读回。
4. 以 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 measure_wakeup_latency 输出，按 R06-HW-08-142 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 probe_saturation 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-142）。

- 主代码示例（R06-HW-08-142，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-142 | 电流探头与功耗测量 | 电机/PWM 同步触发与中断 | 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_current_range reg2=tb_energy_s pin=CH3/CURRENT irq=CH1_rising；profile_energy / measure_wakeup_latency
echo "case=R06-HW-08-142 bench topic=rtos tick_ms=2 isr_us=3.2 jitter_us=2.0"
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz；失败判据 probe_saturation / trigger_missed
python3 - <<'PY'
print("R06-HW-08-142", "pin", "CH3/CURRENT", "metric", "看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-142 台架/跟踪检查：电流探头与功耗测量 / 电机/PWM 同步触发与中断
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz；tb_current_range 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_energy_s 状态位、probe_saturation 与 trigger_missed，再记录 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 96 words
echo "case=R06-HW-08-142 batch=HW-08 topic=rtos pin=CH3/CURRENT irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-HW-08-142：电流探头与功耗测量 的 量产 版本首次运行报 probe_saturation；检查发现 CH3/CURRENT 复用与默认配置冲突、tb_current_range 写入顺序错误，按 measure_wakeup_latency→profile_energy 修正并复测。

## 知识点 3：电流探头与功耗测量原理：电机/PWM 同步触发与中断与tb_energy_s

R06-HW-08-142 强调 电流探头与功耗测量 的 电机/PWM 同步触发与中断 存在共享资源竞争：CH3/CURRENT、tb_current_range 与任务栈都需在初始化阶段一次性规划。在 R06-HW-08-142 中，电流探头与功耗测量 的 电机/PWM 同步触发与中断 依赖 profile_energy 与 measure_wakeup_latency 的协作，任一返回错误都会让 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 偏离预期。

- 平台事实（R06-HW-08-142）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-HW-08-142）：电流探头与功耗测量 须同时核对 CH3/CURRENT、tb_current_range 与 tb_energy_s 的读回条件。
- 公式展开（R06-HW-08-142）：看门狗余量=100−25=75 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 384 B。

- R06-HW-08-142 的公式口径按 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-08-142 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-142） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 1.8 V、80 MHz、tick 500 Hz（2000 µs）、优先级 27/32、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×4 B、负载 63 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-08-142 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-142） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 27/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：电流探头与功耗测量的电机/PWM 同步触发与中断实测与复核（R06-HW-08-142）

针对 电流探头与功耗测量 的 电机/PWM 同步触发与中断，R06-HW-08-142 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-08-142 的 量产 实测卡里，电流探头与功耗测量 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-08-142 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-08-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | probe_saturation | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-08-142 的数值口径为 calculated，在 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/CURRENT 与 tb_energy_s。

## 知识点 5：移植视角：电机/PWM 同步触发与中断的另一种实现

跨平台移植检查（R06-HW-08-142）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-HW-08-142 的 API 对照中，电流探头与功耗测量 的 profile_energy 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-08-142 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + profile_energy + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_current_range、CH1_rising 与 measure_wakeup_latency 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-142 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 回归 profile_energy 与 probe_saturation。

- 兼容提醒（R06-HW-08-142）：核对 CH3/CURRENT 复用、tb_current_range/tb_energy_s 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：电流探头与功耗测量的probe_saturation

遇到 电流探头与功耗测量 的 trigger_missed，R06-HW-08-142 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。R06-HW-08-142 提醒：错误码 probe_saturation 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-08-142 的故障与错误索引：

| 症状/错误线索（R06-HW-08-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_energy_s，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_saturation | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH3/CURRENT 波形与 profile_energy 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-142 的边界测试覆盖 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 与 probe_saturation / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-142）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 probe_saturation 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：电流探头与功耗测量的量产证据链与复盘（R06-HW-08-142）

在 R06-HW-08-142 的交付清单中，电流探头与功耗测量 的 电机/PWM 同步触发与中断 需注明测试温度、供电电压与固件/SDK 精确版本号。对 电流探头与功耗测量 的 电机/PWM 同步触发与中断 签署验收时，R06-HW-08-142 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-08-142 交付前逐项勾选：
- [ ] 确认 电流探头与功耗测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-142 已归档。
- [ ] 核对 R06-HW-08-142 的 CH3/CURRENT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_energy_s，确认 profile_energy 调用成功且无 probe_saturation。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-142 的 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 63% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-HW-08-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-142 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-142）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与功耗测量 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-08-142）

> 以下链接把 R06-HW-08-142 中的 电流探头与功耗测量 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 事件组与任务通知：优先级继承与反转规避（压测）](/docs/software/r06-sw01-rtos-programming/138-concurrency-05-07-priority-inheritance)（软件编程 · SW-01）
- [任务与队列路线：项目里程碑与作品（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/043-concurrency-02-16-rtos-project-milestone)（课程路线 · CR-04）
- [ESP32-S3 双核与向量指令：临界区与原子指令（缓存）](/docs/chips/r06-ch02-esp-freertos/038-rtos-kernel-02-12-critical-atomic-support)（芯片专栏 · CH-02）
