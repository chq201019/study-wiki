---
category: reference
description: 电流探头与源表功耗测量接线的测试点与验收清单：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-021）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- platform/bench
- new
title: 电流探头与源表功耗测量接线：测试点与验收清单（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 电流探头与源表功耗测量接线：测试点与验收清单（双核）

> 结论（R06-RF-03-021）：电流探头与源表功耗测量接线 的 测试点与验收清单 先把 tb_sample_interval 复位值与 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：电流探头与源表功耗测量接线 · 测试点与验收清单：双核结论与边界（R06-RF-03-021）

开始 电流探头与源表功耗测量接线 的 测试点与验收清单 之前，R06-RF-03-021 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。电流探头与源表功耗测量接线 的 测试点与验收清单 常见误区是把典型值当保证值；R06-RF-03-021 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-03-021；对象：电流探头与源表功耗测量接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz。
- 目标模式：双核；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_sample_interval 读回与 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-RF-03-021）。

- R06-RF-03-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与源表功耗测量接线（RF-03）：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | tb_sample_interval 与 tb_log_interval；接口调用 measure_sleep_current / log_average_current |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 RTC_IRQ |
| F5 异常与边界 | trigger_missed；probe_saturation |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-021 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：电流探头与源表功耗测量接线的测试点与验收清单

R06-RF-03-021 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本、目标型号与接线图，避免地址误用。在 R06-RF-03-021 中，measure_sleep_current 调用后必须检查返回值；失败按 trigger_missed 分支记录 tb_log_interval 与 CH3/CURRENT 状态。

- 可复现步骤（R06-RF-03-021）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-021 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_sample_interval、tb_log_interval，调用 measure_sleep_current 并立即读回。
4. 以 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 log_average_current 输出，按 R06-RF-03-021 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 trigger_missed 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-021）。

- 主代码示例（R06-RF-03-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-021 | 电流探头与源表功耗测量接线 | 测试点与验收清单 | 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_sample_interval reg2=tb_log_interval pin=CH3/CURRENT irq=RTC_IRQ；measure_sleep_current / log_average_current
echo "case=R06-RF-03-021 bench topic=rtos tick_ms=2 isr_us=4.6 jitter_us=12.5"
# 期望：看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz；失败判据 trigger_missed / probe_saturation
python3 - <<'PY'
print("R06-RF-03-021", "pin", "CH3/CURRENT", "metric", "看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-021 台架/跟踪检查：电流探头与源表功耗测量接线 / 测试点与验收清单
# 期望：看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz；tb_sample_interval 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_log_interval 状态位、trigger_missed 与 probe_saturation，再记录 5 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-RF-03-021 batch=RF-03 topic=rtos pin=CH3/CURRENT irq=RTC_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-RF-03-021：双核 验证中 电流探头与源表功耗测量接线 触发“trigger_missed”；现场先量 3.3 V 与 CH3/CURRENT，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 RTC_IRQ 与日志，读回 tb_sample_interval 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz。

## 知识点 3：交付前检查：电流探头与源表功耗测量接线的测试点与验收清单

交付 电流探头与源表功耗测量接线 的 测试点与验收清单 之前，R06-RF-03-021 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 电流探头与源表功耗测量接线 的 测试点与验收清单 做复盘，R06-RF-03-021 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-RF-03-021 交付前逐项勾选：
- [ ] 确认 电流探头与源表功耗测量接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-021 已归档。
- [ ] 核对 R06-RF-03-021 的 CH3/CURRENT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_sample_interval 与 tb_log_interval，确认 measure_sleep_current 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-021 的 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 18% 与异常注入、probe_saturation 注入。
- [ ] 保存 R06-RF-03-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-021）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与源表功耗测量接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：电流探头与源表功耗测量接线的双核台架与判据

针对 电流探头与源表功耗测量接线 的 测试点与验收清单，R06-RF-03-021 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 电流探头与源表功耗测量接线 的 测试点与验收清单 做稳定性测试，R06-RF-03-021 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-03-021 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-03-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | trigger_missed | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-03-021 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/CURRENT 与 tb_log_interval。

## 知识点 5：电流探头与源表功耗测量接线故障树与测试点与验收清单错误码

在 R06-RF-03-021 的故障树中，电流探头与源表功耗测量接线 的 测试点与验收清单 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。遇到 电流探头与源表功耗测量接线 的 probe_saturation，R06-RF-03-021 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-RF-03-021 的故障与错误索引：

| 症状/错误线索（R06-RF-03-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_sample_interval 未使能 | 读回 tb_sample_interval 与 tb_log_interval，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、CH3/CURRENT 波形与 measure_sleep_current 返回值 | 修正配置、栈大小或超时 |
| probe_saturation | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-021 的边界测试覆盖 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与 trigger_missed / probe_saturation，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-021）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 trigger_missed 与 probe_saturation；修复前后写回复盘表。

## 知识点 6：电流探头与源表功耗测量接线原理：测试点与验收清单与tb_log_interval

R06-RF-03-021 用公式把 电流探头与源表功耗测量接线 的 测试点与验收清单 落到数值：看门狗余量=2000−500=1500 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。R06-RF-03-021 给出的 电流探头与源表功耗测量接线 关键条件是 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-03-021）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-RF-03-021）：电流探头与源表功耗测量接线 须同时核对 CH3/CURRENT、tb_sample_interval 与 tb_log_interval 的读回条件。
- 公式展开（R06-RF-03-021）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-RF-03-021 的公式口径按 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-021 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-021） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 30/32、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×8 B、负载 18 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-03-021 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 30/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：电流探头与源表功耗测量接线在延迟、功耗与负载间的权衡

在 R06-RF-03-021 的资源预算中，电流探头与源表功耗测量接线 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从 双核 角度看，R06-RF-03-021 认为 电流探头与源表功耗测量接线 的 测试点与验收清单 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-03-021 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_sleep_current + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_sample_interval、RTC_IRQ 与 log_average_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-021 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 回归 measure_sleep_current 与 trigger_missed。

- 兼容提醒（R06-RF-03-021）：核对 CH3/CURRENT 复用、tb_sample_interval/tb_log_interval 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-03-021）

> 以下链接把 R06-RF-03-021 中的 电流探头与源表功耗测量接线 与 测试点与验收清单 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：硬件故障与复位根因定位（缓存）](/docs/hardware/r06-hw03-irq-priority-nesting/114-isr-priority-14-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [Qt 线程与信号槽：上下文切换与 CPU 负载（验收）](/docs/software/r06-sw09-host-gui-sim/053-concurrency-01-16-ctxswitch-cpuload)（软件编程 · SW-09）
- [深化：l5 无线阶段：作业设计与评分要点（进阶）](/docs/course/cr-01-deepen/174-shenhua-obj06-asp10)（课程路线 · CR-01）
