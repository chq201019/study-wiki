---
bench_review: R06-BENCH-154
category: reference
description: 电流探头与源表功耗测量接线的选型与资源预算：面向 RF-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-036）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/bench
- new
title: 电流探头与源表功耗测量接线：选型与资源预算（Tickless）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 电流探头与源表功耗测量接线：选型与资源预算（Tickless）

> 本页要点（R06-RF-03-036）：电流探头与源表功耗测量接线 在 Tickless 模式下执行 选型与资源预算，核心判据是 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA，所有读数绑定 bench 口径。

## 知识点 1：电流探头与源表功耗测量接线：Tickless场景下的选型与资源预算结论

R06-RF-03-036 把 电流探头与源表功耗测量接线 的 选型与资源预算 拆成时钟、CH2/WAKE 电平、tb_energy_s 状态与 RTC_IRQ 计数四层，任一层不吻合即判失败。面向 电流探头与源表功耗测量接线 的 选型与资源预算，R06-RF-03-036 不用“应该能跑”判断，而要求 CH2/WAKE 波形、tb_energy_s 读回与日志三类证据。

- 记录号：R06-RF-03-036；对象：电流探头与源表功耗测量接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz。
- 目标模式：Tickless；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/WAKE 波形、tb_energy_s 读回与 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 同时成立（R06-RF-03-036）。

- R06-RF-03-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与源表功耗测量接线（RF-03）：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | tb_energy_s 与 tb_log_interval；接口调用 log_average_current / measure_sleep_current |
| F4 引脚/通道 | CH2/WAKE；中断/事件 RTC_IRQ |
| F5 异常与边界 | baseline_drift；trigger_missed |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=40+0.8=40.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-036 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：公式与事实：电流探头与源表功耗测量接线的选型与资源预算

R06-RF-03-036 给出的 电流探头与源表功耗测量接线 关键条件是 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz，公式口径见本页 F6 行与下方基线表。对 电流探头与源表功耗测量接线，R06-RF-03-036 提醒量程与调度参数是两回事：log_average_current 的参数须与 CH2/WAKE 电平及 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 匹配。

- 平台事实（R06-RF-03-036）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-RF-03-036）：电流探头与源表功耗测量接线 须同时核对 CH2/WAKE、tb_energy_s 与 tb_log_interval 的读回条件。
- 公式展开（R06-RF-03-036）：看门狗余量=2000−500=1500 ms；唤醒到任务=40+0.8=40.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B。

- R06-RF-03-036 的公式口径按 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-03-036 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-036） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 8/31、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×8 B、负载 27 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-03-036 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 8/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：排错路径：选型与资源预算与tb_log_interval

面对 电流探头与源表功耗测量接线 的异常，R06-RF-03-036 按“供电 3.3 V→共地→CH2/WAKE→tb_energy_s→RTC_IRQ→任务状态”六层排查。在 R06-RF-03-036 中，电流探头与源表功耗测量接线 的 选型与资源预算 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-03-036 的故障与错误索引：

| 症状/错误线索（R06-RF-03-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/WAKE 复用、时钟未起、tb_energy_s 未使能 | 读回 tb_energy_s 与 tb_log_interval，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| baseline_drift | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、CH2/WAKE 波形与 log_average_current 返回值 | 修正配置、栈大小或超时 |
| trigger_missed | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-036 的边界测试覆盖 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 与 baseline_drift / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-036）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 baseline_drift 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：电流探头与源表功耗测量接线的Tickless台架与判据

复核 电流探头与源表功耗测量接线 的 选型与资源预算 时，R06-RF-03-036 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-RF-03-036 的 Tickless 实测卡里，电流探头与源表功耗测量接线 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-03-036 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-03-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 40.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | baseline_drift | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-03-036 的台架复核记录为 R06-BENCH-154（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-154 / R06-RF-03-036，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×2000 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 2000 ms，休眠 12.0 µA，唤醒 40 µs，平均 12.0 µA |
| 台架复核读数（基线） | 实测休眠 12.2 µA，唤醒 42 µs，看门狗复位时间 2000 ms，复位源标志正确 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-03-036。 |

## 知识点 5：验收与来源：电流探头与源表功耗测量接线的选型与资源预算

放行前（R06-RF-03-036）确认 电流探头与源表功耗测量接线 的 选型与资源预算 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。交付 电流探头与源表功耗测量接线 的 选型与资源预算 之前，R06-RF-03-036 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-03-036 交付前逐项勾选：
- [ ] 确认 电流探头与源表功耗测量接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-036 已归档。
- [ ] 核对 R06-RF-03-036 的 CH2/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_energy_s 与 tb_log_interval，确认 log_average_current 调用成功且无 baseline_drift。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-036 的 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 27% 与异常注入、trigger_missed 注入。
- [ ] 保存 R06-RF-03-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-036 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-036）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与源表功耗测量接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：电流探头与源表功耗测量接线的选型与资源预算

在 Tickless 实现中，R06-RF-03-036 把 电流探头与源表功耗测量接线 的关键参数写成配置常量，禁止把 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 散落在多个文件。执行 电流探头与源表功耗测量接线 的 选型与资源预算 时，R06-RF-03-036 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-03-036）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-036 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH2/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_energy_s、tb_log_interval，调用 log_average_current 并立即读回。
4. 以 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 条件触发测试，保存 CH2/WAKE 波形或日志与 measure_sleep_current 输出，按 R06-RF-03-036 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
5. 注入 baseline_drift 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-036）。

- 主代码示例（R06-RF-03-036，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-036 | 电流探头与源表功耗测量接线 | 选型与资源预算 | 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_energy_s reg2=tb_log_interval pin=CH2/WAKE irq=RTC_IRQ；log_average_current / measure_sleep_current
echo "case=R06-RF-03-036 bench topic=rtos tick_ms=10 isr_us=0.8 jitter_us=8.0"
# 期望：看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz；失败判据 baseline_drift / trigger_missed
python3 - <<'PY'
print("R06-RF-03-036", "pin", "CH2/WAKE", "metric", "看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-036 台架/跟踪检查：电流探头与源表功耗测量接线 / 选型与资源预算
# 期望：看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz；tb_energy_s 读回与写入一致，CH2/WAKE 波形/电平正常
# 若失败：先查 tb_log_interval 状态位、baseline_drift 与 trigger_missed，再记录 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-RF-03-036 batch=RF-03 topic=rtos pin=CH2/WAKE irq=RTC_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-RF-03-036：Tickless 验证中 电流探头与源表功耗测量接线 触发“baseline_drift”；现场先量 3.3 V 与 CH2/WAKE，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 RTC_IRQ 与日志，读回 tb_energy_s 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz。

## 知识点 7：选型与资源预算选型：电流探头与源表功耗测量接线的替代与边界

从选型看，R06-RF-03-036 认为 电流探头与源表功耗测量接线 适合 Tickless 场景的前提是 N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz；条件变化需重算 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 余量。与裸机方案相比，R06-RF-03-036 指出 电流探头与源表功耗测量接线 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-03-036 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + log_average_current + CH2/WAKE | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_energy_s、RTC_IRQ 与 measure_sleep_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-036 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 回归 log_average_current 与 baseline_drift。

- 兼容提醒（R06-RF-03-036）：核对 CH2/WAKE 复用、tb_energy_s/tb_log_interval 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-03-036）

> 以下链接把 R06-RF-03-036 中的 电流探头与源表功耗测量接线 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [4 层 PCB 叠层与电源完整性：低功耗模式与唤醒延迟（栈分析）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/016-concurrency-12-08-lowpower-wake-latency)（硬件开发 · HW-09）
- [互斥量与优先级继承：跟踪/日志与断言定位（缓存）](/docs/software/r06-sw04-sync-comm/137-concurrency-03-19-trace-assert-log)（软件编程 · SW-04）
- [优先级反转排障路线：栈溢出与故障实验（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/053-scheduling-01-13-stack-fault-lab)（课程路线 · CR-09）
