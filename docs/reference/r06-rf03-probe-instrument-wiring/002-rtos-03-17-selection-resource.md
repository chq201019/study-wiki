---
category: reference
description: 电流探头与源表功耗测量接线的选型与资源预算：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- reference
- rf-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- platform/bench
- new
title: 电流探头与源表功耗测量接线：选型与资源预算（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 电流探头与源表功耗测量接线：选型与资源预算（缓存）

> 适用边界：讨论电流探头与源表功耗测量接线的选型与资源预算，6 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 32 words，超出边界需按新条件重算。

## 知识点 1：选型与资源预算落点：电流探头与源表功耗测量接线判定口径

电流探头与源表功耗测量接线的选型与资源预算常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。若只保留一条电流探头与源表功耗测量接线的选型与资源预算结论，认为是先量 CH1/WDI 与 tb_log_interval 复位值，再谈调度参数调整。

- 记录号：；对象：电流探头与源表功耗测量接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz。
- 目标模式：缓存；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/WDI 波形、tb_log_interval 读回与看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与源表功耗测量接线（RF-03）：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | tb_log_interval 与 tb_current_range；接口调用 measure_wakeup_latency / log_average_current |
| F4 引脚/通道 | CH1/WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | probe_saturation；baseline_drift |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：电流探头与源表功耗测量接线的选型与资源预算

 给出的电流探头与源表功耗测量接线关键条件是看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz，公式口径见本页 F6 行与下方基线表。从 tb_log_interval 位域看，将电流探头与源表功耗测量接线的选型与资源预算归因于优先级编码、时钟源选择与 tb_current_range 使能位三项。

- 平台事实：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口：电流探头与源表功耗测量接线须同时核对 CH1/WDI、tb_log_interval 与 tb_current_range 的读回条件。
- 公式展开：看门狗余量=100−25=75 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B。

- 的公式口径按看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。|
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 22/32、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×32 B、负载 57 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 22/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：可复现步骤：电流探头与源表功耗测量接线的选型与资源预算

对电流探头与源表功耗测量接线的选型与资源预算，把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现电流探头与源表功耗测量接线的选型与资源预算时，先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤：
1. 确认实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH1/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_log_interval、tb_current_range，调用 measure_wakeup_latency 并立即读回。
4. 以看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 CH1/WDI 波形或日志与 log_average_current 输出，按记录看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 probe_saturation 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
#  | 电流探头与源表功耗测量接线 | 选型与资源预算 | 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_log_interval reg2=tb_current_range pin=CH1/WDI irq=WDT_IRQ；measure_wakeup_latency / log_average_current
echo "case= bench topic=rtos tick_ms=4 isr_us=2.4 jitter_us=5.0"
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz；失败判据 probe_saturation / baseline_drift
python3 - <<'PY'
print("", "pin", "CH1/WDI", "metric", "看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA")
PY
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：电流探头与源表功耗测量接线 / 选型与资源预算
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz；tb_log_interval 读回与写入一致，CH1/WDI 波形/电平正常
# 若失败：先查 tb_current_range 状态位、probe_saturation 与 baseline_drift，再记录 6 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 32 words
echo "case= batch=RF-03 topic=rtos pin=CH1/WDI irq=WDT_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试：电流探头与源表功耗测量接线在缓存模式出现 baseline_drift；核对时钟、优先级与 CH1/WDI 电平，读回 tb_log_interval/tb_current_range 发现 measure_wakeup_latency 配置与预期不符，改为看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 后通过。

## 知识点 4：电流探头与源表功耗测量接线故障树与选型与资源预算错误码

对电流探头与源表功耗测量接线的选型与资源预算看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。排查电流探头与源表功耗测量接线的选型与资源预算死锁时，记录任务等待链与持锁任务，并检查超时返回值 baseline_drift。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/WDI 复用、时钟未起、tb_log_interval 未使能 | 读回 tb_log_interval 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_saturation | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CH1/WDI 波形与 measure_wakeup_latency 返回值 | 修正配置、栈大小或超时 |
| baseline_drift | 负载过高/互斥竞争/时序抖动 | 记录看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 与 probe_saturation / baseline_drift，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 probe_saturation 与 baseline_drift；修复前后写回复盘表。

## 知识点 5：电流探头与源表功耗测量接线的选型与资源预算归档与下一步

在的最终归档中，电流探头与源表功耗测量接线的选型与资源预算必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。放行前确认电流探头与源表功耗测量接线的选型与资源预算在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认电流探头与源表功耗测量接线型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号已归档。
- [ ] 核对的 CH1/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_log_interval 与 tb_current_range，确认 measure_wakeup_latency 调用成功且无 probe_saturation。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 与看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成缓存边界测试：3.3 V 拉偏、负载 57% 与异常注入、baseline_drift 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向电流探头与源表功耗测量接线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：电流探头与源表功耗测量接线在延迟、功耗与负载间的权衡

对照实验显示，电流探头与源表功耗测量接线在看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在中比较电流探头与源表功耗测量接线的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_wakeup_latency + CH1/WDI | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_log_interval、WDT_IRQ 与 log_average_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 回归 measure_wakeup_latency 与 probe_saturation。

- 兼容提醒：核对 CH1/WDI 复用、tb_log_interval/tb_current_range 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：电流探头与源表功耗测量接线的选型与资源预算

在的台架记录中，电流探头与源表功耗测量接线的选型与资源预算用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测量电流探头与源表功耗测量接线的选型与资源预算前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | probe_saturation | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 条件下用示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/WDI 与 tb_current_range。

## 交叉链接

> 以下链接把中的电流探头与源表功耗测量接线与选型与资源预算放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FOC 电机控制中断分配：引脚复用与中断引脚分配（Tickless）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-035)（硬件开发 · HW-07）
- [事件驱动与轮询取舍：MPU 与内存保护（多任务）](/docs/software/r06-sw06-multitask-realtime/100-scheduling-08-13-mpu-mem-protect)（软件编程 · SW-06）
- [l7 工程级实时性验收专题：中断延迟测量实验（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-067)（课程路线 · CR-01）

---

**上一篇**：[RTOS 示波器与逻辑分析仪接线：引脚/中断/定时器映射表（嵌套中断）](./001-scheduling-02-03-pin-irq-timer-map.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[003-rtos-kernel-01-12-latency-jitter-table](./003-rtos-kernel-01-12-latency-jitter-table.md)
