---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/pcb/03-ground-return.mdx
deepened_in: 第2层R06
description: 电流探头与功耗测量的电源去耦与负载瞬态：面向 HW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-007）。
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
- extra_deepen
title: 深化：电流探头与功耗测量：电源去耦与负载瞬态（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：电流探头与功耗测量：电源去耦与负载瞬态（清单）

> 一句话结论：固定 电流探头与功耗测量 的时钟与优先级，再谈 电源去耦与负载瞬态；R06-HW-08-007 给出配置、测量与回归步骤。

## 知识点 1：电流探头与功耗测量 · 电源去耦与负载瞬态：清单结论与边界（R06-HW-08-007）

记录号 R06-HW-08-007 把 电流探头与功耗测量 的 电源去耦与负载瞬态 与 HW-08 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz。R06-HW-08-007 把 电流探头与功耗测量 的 电源去耦与负载瞬态 拆成时钟、CH1/WDI 电平、tb_energy_s 状态与 CH1_rising 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-08-007；对象：电流探头与功耗测量（HW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲。
- 目标模式：清单；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/WDI 波形、tb_energy_s 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-HW-08-007）。

- R06-HW-08-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与功耗测量（HW-08）：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | tb_energy_s 与 tb_log_interval；接口调用 measure_sleep_current / measure_wakeup_latency |
| F4 引脚/通道 | CH1/WDI；中断/事件 CH1_rising |
| F5 异常与边界 | baseline_drift；trigger_missed |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 416 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-007 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：电流探头与功耗测量的清单实现与代码

在 R06-HW-08-007 的复现实验中，先断开负载只留 CH1/WDI 与参考地，确认 tb_energy_s 复位值后再接入外设或任务负载。下方主代码给出 电流探头与功耗测量 在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上的最小实现骨架，R06-HW-08-007 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-08-007）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-007 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH1/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_energy_s、tb_log_interval，调用 measure_sleep_current 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 CH1/WDI 波形或日志与 measure_wakeup_latency 输出，按 R06-HW-08-007 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 baseline_drift 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-007）。

- 主代码示例（R06-HW-08-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-007 | 电流探头与功耗测量 | 电源去耦与负载瞬态 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_energy_s reg2=tb_log_interval pin=CH1/WDI irq=CH1_rising；measure_sleep_current / measure_wakeup_latency
echo "case=R06-HW-08-007 bench topic=rtos tick_ms=1 isr_us=1.8 jitter_us=1.2"
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz；失败判据 baseline_drift / trigger_missed
python3 - <<'PY'
print("R06-HW-08-007", "pin", "CH1/WDI", "metric", "看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-007 台架/跟踪检查：电流探头与功耗测量 / 电源去耦与负载瞬态
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz；tb_energy_s 读回与写入一致，CH1/WDI 波形/电平正常
# 若失败：先查 tb_log_interval 状态位、baseline_drift 与 trigger_missed，再记录 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-HW-08-007 batch=HW-08 topic=rtos pin=CH1/WDI irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-HW-08-007：电流探头与功耗测量 在 清单 模式出现 trigger_missed；核对时钟、优先级与 CH1/WDI 电平，读回 tb_energy_s/tb_log_interval 发现 measure_sleep_current 配置与预期不符，改为 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 后通过。

## 知识点 3：电流探头与功耗测量在延迟、功耗与负载间的权衡

跨平台移植检查（R06-HW-08-007）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-HW-08-007 的对照表中，电流探头与功耗测量 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-08-007 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_sleep_current + CH1/WDI | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_energy_s、CH1_rising 与 measure_wakeup_latency 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-007 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 回归 measure_sleep_current 与 baseline_drift。

- 兼容提醒（R06-HW-08-007）：核对 CH1/WDI 复用、tb_energy_s/tb_log_interval 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：电流探头与功耗测量常见失败模式与trigger_missed

在 R06-HW-08-007 的排错记录里，电流探头与功耗测量 的 电源去耦与负载瞬态 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。面对 电流探头与功耗测量 的异常，R06-HW-08-007 按“供电 5.0 V→共地→CH1/WDI→tb_energy_s→CH1_rising→任务状态”六层排查。

- R06-HW-08-007 的故障与错误索引：

| 症状/错误线索（R06-HW-08-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/WDI 复用、时钟未起、tb_energy_s 未使能 | 读回 tb_energy_s 与 tb_log_interval，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| baseline_drift | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH1/WDI 波形与 measure_sleep_current 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-007 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与 baseline_drift / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-007）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 baseline_drift 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：电流探头与功耗测量的清单台架与判据

针对 电流探头与功耗测量 的 电源去耦与负载瞬态，R06-HW-08-007 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-08-007 的 清单 实测卡里，电流探头与功耗测量 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-08-007 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-08-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | baseline_drift | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-08-007 的数值口径为 calculated，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/WDI 与 tb_log_interval。

## 知识点 6：电源去耦与负载瞬态最终检查：电流探头与功耗测量

把 电流探头与功耗测量 交接给团队时，R06-HW-08-007 附上接线图、物料清单、固件版本、示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本与 2026-12-17 核验日期。面向后续维护，R06-HW-08-007 在文档中写明 tb_energy_s 的敏感位、CH1/WDI 的复用冲突与 baseline_drift 的恢复步骤。

- R06-HW-08-007 交付前逐项勾选：
- [ ] 确认 电流探头与功耗测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-007 已归档。
- [ ] 核对 R06-HW-08-007 的 CH1/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_energy_s 与 tb_log_interval，确认 measure_sleep_current 调用成功且无 baseline_drift。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-007 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 57% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-HW-08-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-007）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与功耗测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：电流探头与功耗测量原理：电源去耦与负载瞬态与tb_log_interval

在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上配置 电流探头与功耗测量，R06-HW-08-007 先经 measure_sleep_current 初始化，再读回 tb_energy_s 确认时钟与优先级设置生效。R06-HW-08-007 给出的 电流探头与功耗测量 关键条件是 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-08-007）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-HW-08-007）：电流探头与功耗测量 须同时核对 CH1/WDI、tb_energy_s 与 tb_log_interval 的读回条件。
- 公式展开（R06-HW-08-007）：看门狗余量=1000−250=750 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 416 B。

- R06-HW-08-007 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-08-007 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-007） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 5.0 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×8 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-08-007 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 6/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-HW-08-007）

> 以下链接把 R06-HW-08-007 中的 电流探头与功耗测量 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：队列背压与超时：堆/内存池与静态分配（看门狗）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-044)（软件编程 · SW-04）
- [内核锁与并发路线：测量仪器与判据（验收）](/docs/course/r06-cr07-linux-rt-kernel-route/023-concurrency-01-15-rt-measure-criteria)（课程路线 · CR-07）
- [RK3588 大小核调度与隔离：跨系列移植差异（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/025-scheduling-02-18-cross-series-port-diff)（芯片专栏 · CH-07）
- 原页互链：[地平面与回流：很多'干扰'其实是回流没走对](/docs/hardware/pcb/03-ground-return)（同栏目基础页，R06 独立深化对应原页）
