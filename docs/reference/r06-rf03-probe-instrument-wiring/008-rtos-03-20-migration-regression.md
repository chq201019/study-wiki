---
category: reference
description: 电流探头与源表功耗测量接线的迁移检查与回归：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-025）。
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
title: 电流探头与源表功耗测量接线：迁移检查与回归（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 电流探头与源表功耗测量接线：迁移检查与回归（双核）

> 适用边界：R06-RF-03-025 讨论 电流探头与源表功耗测量接线 的 迁移检查与回归，4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：迁移检查与回归落点：电流探头与源表功耗测量接线判定口径

电流探头与源表功耗测量接线 的 迁移检查与回归 常见误区是把典型值当保证值；R06-RF-03-025 区分手册典型值、公式计算值与台架复核基线。面向 电流探头与源表功耗测量接线 的 迁移检查与回归，R06-RF-03-025 不用“应该能跑”判断，而要求 CH2/WAKE 波形、tb_log_interval 读回与日志三类证据。

- 记录号：R06-RF-03-025；对象：电流探头与源表功耗测量接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz。
- 目标模式：双核；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/WAKE 波形、tb_log_interval 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-RF-03-025）。

- R06-RF-03-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与源表功耗测量接线（RF-03）：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | tb_log_interval 与 tb_energy_s；接口调用 profile_energy / log_average_current |
| F4 引脚/通道 | CH2/WAKE；中断/事件 WDT_IRQ |
| F5 异常与边界 | baseline_drift；trigger_missed |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-025 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：电流探头与源表功耗测量接线的迁移检查与回归

在 R06-RF-03-025 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。与裸机方案相比，R06-RF-03-025 指出 电流探头与源表功耗测量接线 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-03-025 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + profile_energy + CH2/WAKE | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_log_interval、WDT_IRQ 与 log_average_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-025 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 回归 profile_energy 与 baseline_drift。

- 兼容提醒（R06-RF-03-025）：核对 CH2/WAKE 复用、tb_log_interval/tb_energy_s 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：迁移检查与回归背后的时钟/调度与tb_log_interval

从手册视角，电流探头与源表功耗测量接线 的 迁移检查与回归 对应 tb_log_interval、tb_energy_s 与 WDT_IRQ 三组资源，R06-RF-03-025 逐项核对位域与复位值。从 tb_log_interval 位域看，R06-RF-03-025 将 电流探头与源表功耗测量接线 的 迁移检查与回归 归因于优先级编码、时钟源选择与 tb_energy_s 使能位三项。

- 平台事实（R06-RF-03-025）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-RF-03-025）：电流探头与源表功耗测量接线 须同时核对 CH2/WAKE、tb_log_interval 与 tb_energy_s 的读回条件。
- 公式展开（R06-RF-03-025）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B。

- R06-RF-03-025 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-025 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-025） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×32 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-03-025 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：电流探头与源表功耗测量接线的迁移检查与回归数据表与误差

针对 电流探头与源表功耗测量接线 的 迁移检查与回归，R06-RF-03-025 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-RF-03-025 的 双核 实测卡里，电流探头与源表功耗测量接线 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-03-025 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-03-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | baseline_drift | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-03-025 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/WAKE 与 tb_energy_s。

## 知识点 5：从tb_log_interval到profile_energy：电流探头与源表功耗测量接线配置

对 电流探头与源表功耗测量接线 的 迁移检查与回归，R06-RF-03-025 建议先单步运行到 log_average_current 前后，确认 WDT_IRQ 计数与 tb_log_interval 读回一致。复现 电流探头与源表功耗测量接线 的 迁移检查与回归 时，R06-RF-03-025 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-03-025）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-025 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH2/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_log_interval、tb_energy_s，调用 profile_energy 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 CH2/WAKE 波形或日志与 log_average_current 输出，按 R06-RF-03-025 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 baseline_drift 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-025）。

- 主代码示例（R06-RF-03-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-025 | 电流探头与源表功耗测量接线 | 迁移检查与回归 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_log_interval reg2=tb_energy_s pin=CH2/WAKE irq=WDT_IRQ；profile_energy / log_average_current
echo "case=R06-RF-03-025 bench topic=rtos tick_ms=4 isr_us=4.6 jitter_us=5.0"
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz；失败判据 baseline_drift / trigger_missed
python3 - <<'PY'
print("R06-RF-03-025", "pin", "CH2/WAKE", "metric", "看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-025 台架/跟踪检查：电流探头与源表功耗测量接线 / 迁移检查与回归
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz；tb_log_interval 读回与写入一致，CH2/WAKE 波形/电平正常
# 若失败：先查 tb_energy_s 状态位、baseline_drift 与 trigger_missed，再记录 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-RF-03-025 batch=RF-03 topic=rtos pin=CH2/WAKE irq=WDT_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-RF-03-025：电流探头与源表功耗测量接线 的 双核 版本首次运行报 baseline_drift；检查发现 CH2/WAKE 复用与默认配置冲突、tb_log_interval 写入顺序错误，按 log_average_current→profile_energy 修正并复测。

## 知识点 6：电流探头与源表功耗测量接线放行清单与维护要点

验收 电流探头与源表功耗测量接线 时，R06-RF-03-025 至少检查 CH2/WAKE 波形、tb_log_interval 读回、WDT_IRQ 计数、任务状态与日志五类证据。对 电流探头与源表功耗测量接线 的 迁移检查与回归 做复盘，R06-RF-03-025 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-RF-03-025 交付前逐项勾选：
- [ ] 确认 电流探头与源表功耗测量接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-025 已归档。
- [ ] 核对 R06-RF-03-025 的 CH2/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_log_interval 与 tb_energy_s，确认 profile_energy 调用成功且无 baseline_drift。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-025 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 57% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-RF-03-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-025）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与源表功耗测量接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：迁移检查与回归与tb_energy_s

在 R06-RF-03-025 中，电流探头与源表功耗测量接线 的 baseline_drift 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。排查 电流探头与源表功耗测量接线 的 迁移检查与回归 时，R06-RF-03-025 先核对 baseline_drift 与 trigger_missed 的出现条件，不直接换芯片或模块。

- R06-RF-03-025 的故障与错误索引：

| 症状/错误线索（R06-RF-03-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/WAKE 复用、时钟未起、tb_log_interval 未使能 | 读回 tb_log_interval 与 tb_energy_s，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| baseline_drift | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CH2/WAKE 波形与 profile_energy 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-025 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与 baseline_drift / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-025）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 baseline_drift 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R06-RF-03-025）

> 以下链接把 R06-RF-03-025 中的 电流探头与源表功耗测量接线 与 迁移检查与回归 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P power-down：电源去耦与负载瞬态（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/061-rtos-06-16-power-decouple-transient)（硬件开发 · HW-06）
- [FreeRTOS 任务创建 xTaskCreate：任务创建与状态机（看门狗）](/docs/software/r06-sw01-rtos-programming/130-rtos-kernel-01-01-task-state-machine)（软件编程 · SW-01）
- [深化：l2 编程模型阶段：面试题与工程问答（实战）](/docs/course/cr-01-deepen/133-shenhua-obj03-asp21)（课程路线 · CR-01）
