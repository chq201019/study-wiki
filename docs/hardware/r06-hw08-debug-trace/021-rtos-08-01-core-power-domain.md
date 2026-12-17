---
category: hardware
description: 电流探头与功耗测量的内核供电域与实时响应：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-058）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/bench
- new
title: 电流探头与功耗测量：内核供电域与实时响应（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 电流探头与功耗测量：内核供电域与实时响应（看门狗）

> 阅读提示：R06-HW-08-058 属于 硬件开发 · HW-08「调试与 trace 硬件：SWO/ETM/ITM、DWT、逻辑分析仪与 RTOS 感知调试」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：电流探头与功耗测量 · 内核供电域与实时响应：看门狗结论与边界（R06-HW-08-058）

对 电流探头与功耗测量 做 内核供电域与实时响应 时，R06-HW-08-058 要求记录对象型号、tb_energy_s 复位值、CH3/CURRENT 外围电路与 看门狗 条件。记录号 R06-HW-08-058 把 电流探头与功耗测量 的 内核供电域与实时响应 与 HW-08 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz。

- 记录号：R06-HW-08-058；对象：电流探头与功耗测量（HW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲。
- 目标模式：看门狗；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_energy_s 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-HW-08-058）。

- R06-HW-08-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与功耗测量（HW-08）：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲 |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | tb_energy_s 与 tb_log_interval；接口调用 measure_wakeup_latency / profile_energy |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 WDT_IRQ |
| F5 异常与边界 | baseline_drift；trigger_missed |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 928 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-058 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tb_energy_s看电流探头与功耗测量的内核供电域与实时响应

在 看门狗 场景，R06-HW-08-058 把 电流探头与功耗测量 的 内核供电域与实时响应 与温度、供电波动联系起来，预留 20% 以上时序余量。OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年；因此在 R06-HW-08-058 中检查 电流探头与功耗测量 时，CH3/CURRENT 的外部条件与 tb_energy_s 状态必须一起核对。

- 平台事实（R06-HW-08-058）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-HW-08-058）：电流探头与功耗测量 须同时核对 CH3/CURRENT、tb_energy_s 与 tb_log_interval 的读回条件。
- 公式展开（R06-HW-08-058）：看门狗余量=200−50=150 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 928 B。

- R06-HW-08-058 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-058 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-058） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、168 MHz、tick 500 Hz（2000 µs）、优先级 30/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×32 B、负载 63 %、看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-08-058 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 30/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：测量记录：内核供电域与实时响应在电流探头与功耗测量上的表现

R06-HW-08-058 的测量顺序是：静态电压与共地，再 CH3/CURRENT 波形与 WDT_IRQ 计数，然后带载测 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA，最后做异常与恢复。检查 电流探头与功耗测量 的 内核供电域与实时响应 时，R06-HW-08-058 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-08-058 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-08-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | baseline_drift | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-08-058 的数值口径为 datasheet，在 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/CURRENT 与 tb_log_interval。

## 知识点 4：异常定位：电流探头与功耗测量的baseline_drift

遇到 电流探头与功耗测量 的 trigger_missed，R06-HW-08-058 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 电流探头与功耗测量 的偶发失败，R06-HW-08-058 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-08-058 的故障与错误索引：

| 症状/错误线索（R06-HW-08-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_energy_s 未使能 | 读回 tb_energy_s 与 tb_log_interval，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| baseline_drift | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CH3/CURRENT 波形与 measure_wakeup_latency 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-058 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与 baseline_drift / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-058）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 baseline_drift 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：内核供电域与实时响应实操：电流探头与功耗测量接线与初始化

下方主代码给出 电流探头与功耗测量 在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上的最小实现骨架，R06-HW-08-058 的寄存器与 API 均按该平台命名。面向 电流探头与功耗测量 的 内核供电域与实时响应，R06-HW-08-058 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-08-058）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-058 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_energy_s、tb_log_interval，调用 measure_wakeup_latency 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 profile_energy 输出，按 R06-HW-08-058 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 baseline_drift 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-058）。

- 主代码示例（R06-HW-08-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-058 | 电流探头与功耗测量 | 内核供电域与实时响应 | 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_energy_s reg2=tb_log_interval pin=CH3/CURRENT irq=WDT_IRQ；measure_wakeup_latency / profile_energy
echo "case=R06-HW-08-058 bench topic=rtos tick_ms=2 isr_us=3.2 jitter_us=5.0"
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz；失败判据 baseline_drift / trigger_missed
python3 - <<'PY'
print("R06-HW-08-058", "pin", "CH3/CURRENT", "metric", "看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-058 台架/跟踪检查：电流探头与功耗测量 / 内核供电域与实时响应
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz；tb_energy_s 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_log_interval 状态位、baseline_drift 与 trigger_missed，再记录 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-HW-08-058 batch=HW-08 topic=rtos pin=CH3/CURRENT irq=WDT_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-HW-08-058：看门狗 验证中 电流探头与功耗测量 触发“baseline_drift”；现场先量 3.3 V 与 CH3/CURRENT，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 WDT_IRQ 与日志，读回 tb_energy_s 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz。

## 知识点 6：电流探头与功耗测量的看门狗证据链与复盘（R06-HW-08-058）

维护窗口内复核 电流探头与功耗测量 的 内核供电域与实时响应，R06-HW-08-058 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。交付 电流探头与功耗测量 的 内核供电域与实时响应 之前，R06-HW-08-058 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-08-058 交付前逐项勾选：
- [ ] 确认 电流探头与功耗测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-058 已归档。
- [ ] 核对 R06-HW-08-058 的 CH3/CURRENT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_energy_s 与 tb_log_interval，确认 measure_wakeup_latency 调用成功且无 baseline_drift。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-058 的 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-HW-08-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-058）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与功耗测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：电流探头与功耗测量跨平台对照与选型

在 R06-HW-08-058 的对照表中，电流探头与功耗测量 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 与相邻平台之间移植 电流探头与功耗测量 时，R06-HW-08-058 先对齐时钟/优先级与接口电平，再迁移 measure_wakeup_latency 调用。

- R06-HW-08-058 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_wakeup_latency + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_energy_s、WDT_IRQ 与 profile_energy 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-058 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 回归 measure_wakeup_latency 与 baseline_drift。

- 兼容提醒（R06-HW-08-058）：核对 CH3/CURRENT 复用、tb_energy_s/tb_log_interval 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-08-058）

> 以下链接把 R06-HW-08-058 中的 电流探头与功耗测量 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [async 取消安全：跟踪/日志与断言定位（清单）](/docs/software/r06-sw02-rust-concurrency-rtos/148-scheduling-08-19-trace-assert-log)（软件编程 · SW-02）
- [深化：l4 外设级实时控制专题：常见卡点与突破（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-059)（课程路线 · CR-01）
- [深化：STM32MP1 A7/M4 协核：低功耗模式与唤醒源](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-036)（芯片专栏 · CH-01）
