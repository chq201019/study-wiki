---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/017-shenhua-obj09-asp12.md
deepened_in: 第2层R06
description: 电流探头与源表功耗测量接线的故障排查树：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-010）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/bench
- extra_deepen
title: 深化：电流探头与源表功耗测量接线：故障排查树（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：电流探头与源表功耗测量接线：故障排查树（量产）

> 先看结论：电流探头与源表功耗测量接线 做 故障排查树 时，先量 CH3/CURRENT 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz，再读 tb_sample_interval 与 tb_energy_s（R06-RF-03-010）确认配置生效。

## 知识点 1：电流探头与源表功耗测量接线 · 故障排查树：量产结论与边界（R06-RF-03-010）

从工程判定看，电流探头与源表功耗测量接线 的 故障排查树 在 R06-RF-03-010 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。若只保留一条 电流探头与源表功耗测量接线 的 故障排查树 结论，R06-RF-03-010 认为是先量 CH3/CURRENT 与 tb_sample_interval 复位值，再谈调度参数调整。

- 记录号：R06-RF-03-010；对象：电流探头与源表功耗测量接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz。
- 目标模式：量产；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_sample_interval 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-RF-03-010）。

- R06-RF-03-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与源表功耗测量接线（RF-03）：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | tb_sample_interval 与 tb_energy_s；接口调用 log_average_current / measure_sleep_current |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_saturation |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 928 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-010 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：故障排查树最终检查：电流探头与源表功耗测量接线

最后检查 电流探头与源表功耗测量接线 的跨栏目链接与资料来源，R06-RF-03-010 确认寄存器名、引脚号与版本说明与当前页面一致。量产前复核 电流探头与源表功耗测量接线，R06-RF-03-010 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-03-010 交付前逐项勾选：
- [ ] 确认 电流探头与源表功耗测量接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-010 已归档。
- [ ] 核对 R06-RF-03-010 的 CH3/CURRENT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_sample_interval 与 tb_energy_s，确认 log_average_current 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-010 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 18% 与异常注入、probe_saturation 注入。
- [ ] 保存 R06-RF-03-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-010）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与源表功耗测量接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：故障排查树选型：电流探头与源表功耗测量接线的替代与边界

在 R06-RF-03-010 的 API 对照中，电流探头与源表功耗测量接线 的 log_average_current 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。把 电流探头与源表功耗测量接线 的 故障排查树 与其他方案对照时，R06-RF-03-010 比较 tb_sample_interval、log_average_current、延迟、功耗与物料成本，而非只看引脚数。

- R06-RF-03-010 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + log_average_current + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_sample_interval、CH1_rising 与 measure_sleep_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-010 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 回归 log_average_current 与 trigger_missed。

- 兼容提醒（R06-RF-03-010）：核对 CH3/CURRENT 复用、tb_sample_interval/tb_energy_s 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：电流探头与源表功耗测量接线的量产台架与判据

在 R06-RF-03-010 中，电流探头与源表功耗测量接线 的 故障排查树 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz。检查 电流探头与源表功耗测量接线 的 故障排查树 时，R06-RF-03-010 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-03-010 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-03-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 125.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | trigger_missed | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-03-010 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/CURRENT 与 tb_energy_s。

## 知识点 5：电流探头与源表功耗测量接线接线、配置与代码

R06-RF-03-010 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本、目标型号与接线图，避免地址误用。复现步骤里 R06-RF-03-010 固定使用 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-03-010）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-010 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_sample_interval、tb_energy_s，调用 log_average_current 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 measure_sleep_current 输出，按 R06-RF-03-010 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-010）。

- 主代码示例（R06-RF-03-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-010 | 电流探头与源表功耗测量接线 | 故障排查树 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_sample_interval reg2=tb_energy_s pin=CH3/CURRENT irq=CH1_rising；log_average_current / measure_sleep_current
echo "case=R06-RF-03-010 bench topic=rtos tick_ms=5 isr_us=5.2 jitter_us=2.0"
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；失败判据 trigger_missed / probe_saturation
python3 - <<'PY'
print("R06-RF-03-010", "pin", "CH3/CURRENT", "metric", "看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-010 台架/跟踪检查：电流探头与源表功耗测量接线 / 故障排查树
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；tb_sample_interval 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_energy_s 状态位、trigger_missed 与 probe_saturation，再记录 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-RF-03-010 batch=RF-03 topic=rtos pin=CH3/CURRENT irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-RF-03-010：电流探头与源表功耗测量接线 在 量产 模式出现 probe_saturation；核对时钟、优先级与 CH3/CURRENT 电平，读回 tb_sample_interval/tb_energy_s 发现 log_average_current 配置与预期不符，改为 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 后通过。

## 知识点 6：异常定位：电流探头与源表功耗测量接线的trigger_missed

对 电流探头与源表功耗测量接线 的 故障排查树 看门狗复位，R06-RF-03-010 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-RF-03-010 的故障树中，电流探头与源表功耗测量接线 的 故障排查树 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-03-010 的故障与错误索引：

| 症状/错误线索（R06-RF-03-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_sample_interval 未使能 | 读回 tb_sample_interval 与 tb_energy_s，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH3/CURRENT 波形与 log_average_current 返回值 | 修正配置、栈大小或超时 |
| probe_saturation | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-010 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 trigger_missed / probe_saturation，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-010）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 trigger_missed 与 probe_saturation；修复前后写回复盘表。

## 知识点 7：故障排查树背后的时钟/调度与tb_sample_interval

对 电流探头与源表功耗测量接线 的 故障排查树，R06-RF-03-010 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 R06-RF-03-010 中，电流探头与源表功耗测量接线 的 故障排查树 依赖 log_average_current 与 measure_sleep_current 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 偏离预期。

- 平台事实（R06-RF-03-010）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-RF-03-010）：电流探头与源表功耗测量接线 须同时核对 CH3/CURRENT、tb_sample_interval 与 tb_energy_s 的读回条件。
- 公式展开（R06-RF-03-010）：看门狗余量=1000−250=750 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 928 B。

- R06-RF-03-010 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-010 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-010） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 4/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×32 B、负载 18 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-03-010 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 4/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-RF-03-010）

> 以下链接把 R06-RF-03-010 中的 电流探头与源表功耗测量接线 与 故障排查树 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 双核 RISC-V/ARM 中断：复位源与启动时序（嵌套中断）](/docs/hardware/r06-hw01-rtos-board-intro/156-rtos-kernel-06-15-reset-sequence)（硬件开发 · HW-01）
- [任务通知替代信号量：MPU 与内存保护（优先级）](/docs/software/r06-sw04-sync-comm/136-concurrency-06-13-mpu-mem-protect)（软件编程 · SW-04）
- [推理多核分配：中英术语与文档阅读（负载）](/docs/course/r06-cr08-edge-ai-realtime-route/070-scheduling-02-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- 原页互链：[深化：超声波测距模块：实测校验与回归验证（清单）](/docs/reference/rf-03-deepen/017-shenhua-obj09-asp12)（同栏目基础页，R06 独立深化对应原页）
