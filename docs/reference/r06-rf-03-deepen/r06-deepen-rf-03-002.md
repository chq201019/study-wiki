---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/012-shenhua-obj01-asp09.md
deepened_in: 第2层R06
description: 电流探头与源表功耗测量接线的命令与跟踪记录：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-002）。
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
- topic/trace
- trace
- platform/bench
- extra_deepen
title: 深化：电流探头与源表功耗测量接线：命令与跟踪记录
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：电流探头与源表功耗测量接线：命令与跟踪记录

> 结论（R06-RF-03-002）：电流探头与源表功耗测量接线 的 命令与跟踪记录 先把 tb_energy_s 复位值与 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：电流探头与源表功耗测量接线的命令与跟踪记录（R06-RF-03-002）

R06-RF-03-002 关注的不是孤立读数，而是 电流探头与源表功耗测量接线 从 CH3/CURRENT 激励到 tb_energy_s 状态再到 profile_energy 返回值的证据链。若只保留一条 电流探头与源表功耗测量接线 的 命令与跟踪记录 结论，R06-RF-03-002 认为是先量 CH3/CURRENT 与 tb_energy_s 复位值，再谈调度参数调整。

- 记录号：R06-RF-03-002；对象：电流探头与源表功耗测量接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz。
- 目标模式：基础；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_energy_s 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 同时成立（R06-RF-03-002）。

- R06-RF-03-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与源表功耗测量接线（RF-03）：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | tb_energy_s 与 tb_current_range；接口调用 profile_energy / log_average_current |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 RTC_IRQ |
| F5 异常与边界 | baseline_drift；trigger_missed |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-002 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：电流探头与源表功耗测量接线的命令与跟踪记录

为复现 R06-RF-03-002，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tb_current_range 状态变化。R06-RF-03-002 将 电流探头与源表功耗测量接线 的 命令与跟踪记录 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-RF-03-002）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-002 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_energy_s、tb_current_range，调用 profile_energy 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 log_average_current 输出，按 R06-RF-03-002 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
5. 注入 baseline_drift 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-002）。

- 主代码示例（R06-RF-03-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-002 | 电流探头与源表功耗测量接线 | 命令与跟踪记录 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_energy_s reg2=tb_current_range pin=CH3/CURRENT irq=RTC_IRQ；profile_energy / log_average_current
echo "case=R06-RF-03-002 bench topic=rtos tick_ms=1 isr_us=0.8 jitter_us=8.0"
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz；失败判据 baseline_drift / trigger_missed
python3 - <<'PY'
print("R06-RF-03-002", "pin", "CH3/CURRENT", "metric", "看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-002 台架/跟踪检查：电流探头与源表功耗测量接线 / 命令与跟踪记录
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz；tb_energy_s 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_current_range 状态位、baseline_drift 与 trigger_missed，再记录 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-RF-03-002 batch=RF-03 topic=rtos pin=CH3/CURRENT irq=RTC_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 排障 R06-RF-03-002：电流探头与源表功耗测量接线 的 命令与跟踪记录 出现 baseline_drift，复现条件 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz；保存 tb_current_range 状态与 CH3/CURRENT 波形后排除外围，确认 profile_energy 返回值被忽略，补错误检查后通过。

## 知识点 3：验收与来源：电流探头与源表功耗测量接线的命令与跟踪记录

在 R06-RF-03-002 的最终归档中，电流探头与源表功耗测量接线 的 命令与跟踪记录 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-RF-03-002 的交付清单中，电流探头与源表功耗测量接线 的 命令与跟踪记录 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-03-002 交付前逐项勾选：
- [ ] 确认 电流探头与源表功耗测量接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-002 已归档。
- [ ] 核对 R06-RF-03-002 的 CH3/CURRENT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_energy_s 与 tb_current_range，确认 profile_energy 调用成功且无 baseline_drift。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-002 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 71% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-RF-03-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-002）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与源表功耗测量接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：命令与跟踪记录在电流探头与源表功耗测量接线上的表现

在 R06-RF-03-002 的复核表里，电流探头与源表功耗测量接线 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-RF-03-002 中，电流探头与源表功耗测量接线 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-RF-03-002 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-03-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | baseline_drift | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-03-002 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/CURRENT 与 tb_current_range。

## 知识点 5：电流探头与源表功耗测量接线原理：命令与跟踪记录与tb_current_range

理解 电流探头与源表功耗测量接线 的 命令与跟踪记录 可先画时序（R06-RF-03-002）：profile_energy 触发→CH3/CURRENT 变化→RTC_IRQ 置位→log_average_current 处理并回读 tb_energy_s。对 电流探头与源表功耗测量接线 的 命令与跟踪记录，R06-RF-03-002 把执行链拆成时钟、tb_energy_s 配置、log_average_current 任务逻辑与 RTC_IRQ 通知四段。

- 平台事实（R06-RF-03-002）：看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。
- 对象与接口（R06-RF-03-002）：电流探头与源表功耗测量接线 须同时核对 CH3/CURRENT、tb_energy_s 与 tb_current_range 的读回条件。
- 公式展开（R06-RF-03-002）：看门狗余量=1000−250=750 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B。

- R06-RF-03-002 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-002 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-002） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 5/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×8 B、负载 71 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-03-002 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：电流探头与源表功耗测量接线：故障定位与保护动作

对 电流探头与源表功耗测量接线 的 命令与跟踪记录 看门狗复位，R06-RF-03-002 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-RF-03-002 中，电流探头与源表功耗测量接线 的 baseline_drift 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-03-002 的故障与错误索引：

| 症状/错误线索（R06-RF-03-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_energy_s 未使能 | 读回 tb_energy_s 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| baseline_drift | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、CH3/CURRENT 波形与 profile_energy 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-002 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与 baseline_drift / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-002）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 baseline_drift 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：命令与跟踪记录选型：电流探头与源表功耗测量接线的替代与边界

跨平台移植检查（R06-RF-03-002）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若把 电流探头与源表功耗测量接线 迁移到其他平台，R06-RF-03-002 要求复用同一组 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 用例，比较 CH3/CURRENT 时序与 baseline_drift 处理差异。

- R06-RF-03-002 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + profile_energy + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_energy_s、RTC_IRQ 与 log_average_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-002 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 回归 profile_energy 与 baseline_drift。

- 兼容提醒（R06-RF-03-002）：核对 CH3/CURRENT 复用、tb_energy_s/tb_current_range 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-03-002）

> 以下链接把 R06-RF-03-002 中的 电流探头与源表功耗测量接线 与 命令与跟踪记录 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核启动与复位顺序：缓存一致性与内存屏障（量产）](/docs/hardware/r06-hw04-multicore-ipc/165-rtos-kernel-14-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [深化：串口 termios：依赖管理与版本控制](/docs/software/sw-04-deepen/020-shenhua-obj10-asp22)（软件编程 · SW-04）
- [裸机状态机到 RTOS 迁移：中英术语与文档阅读](/docs/course/r06-cr04-embedded-rtos-route/082-rtos-kernel-01-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- 原页互链：[深化：I2C OLED 接线：表格读法与字段解释](/docs/reference/rf-03-deepen/012-shenhua-obj01-asp09)（同栏目基础页，R06 独立深化对应原页）
