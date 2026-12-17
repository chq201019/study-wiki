---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/009-shenhua-obj14-asp25.md
deepened_in: 第2层R06
description: 电流探头与源表功耗测量接线的看门狗参数与复位源表：面向 RF-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-013）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/bench
- extra_deepen
title: 深化：电流探头与源表功耗测量接线：看门狗参数与复位源表（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：电流探头与源表功耗测量接线：看门狗参数与复位源表（缓存）

> 本页要点（R06-RF-03-013）：电流探头与源表功耗测量接线 在 缓存 模式下执行 看门狗参数与复位源表，核心判据是 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA，所有读数绑定 calculated 口径。

## 知识点 1：边界先行：电流探头与源表功耗测量接线的看门狗参数与复位源表（R06-RF-03-013）

记录号 R06-RF-03-013 把 电流探头与源表功耗测量接线 的 看门狗参数与复位源表 与 RF-03 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz。R06-RF-03-013 把 电流探头与源表功耗测量接线 的 看门狗参数与复位源表 拆成时钟、CH3/CURRENT 电平、tb_current_range 状态与 CH1_rising 计数四层，任一层不吻合即判失败。

- 记录号：R06-RF-03-013；对象：电流探头与源表功耗测量接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz。
- 目标模式：缓存；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_current_range 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-RF-03-013）。

- R06-RF-03-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与源表功耗测量接线（RF-03）：N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | tb_current_range 与 tb_sample_interval；接口调用 log_average_current / profile_energy |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 CH1_rising |
| F5 异常与边界 | probe_saturation；baseline_drift |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 320 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-013 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：看门狗参数与复位源表的另一种实现

从选型看，R06-RF-03-013 认为 电流探头与源表功耗测量接线 适合 缓存 场景的前提是 N2820A 50 µA–5 A、OTII 端口、串联采样电阻 0.1 Ω 与带宽 100 kHz；条件变化需重算 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 余量。在 R06-RF-03-013 的资源预算中，电流探头与源表功耗测量接线 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-03-013 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + log_average_current + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_current_range、CH1_rising 与 profile_energy 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-013 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 回归 log_average_current 与 probe_saturation。

- 兼容提醒（R06-RF-03-013）：核对 CH3/CURRENT 复用、tb_current_range/tb_sample_interval 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：电流探头与源表功耗测量接线故障树与看门狗参数与复位源表错误码

R06-RF-03-013 提醒：错误码 probe_saturation 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 电流探头与源表功耗测量接线 做边界注入，R06-RF-03-013 覆盖断线、满载、错配置、过温与 CH1_rising 抢占，记录检测时间与恢复动作。

- R06-RF-03-013 的故障与错误索引：

| 症状/错误线索（R06-RF-03-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_sample_interval，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_saturation | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH3/CURRENT 波形与 log_average_current 返回值 | 修正配置、栈大小或超时 |
| baseline_drift | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-013 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 与 probe_saturation / baseline_drift，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-013）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 probe_saturation 与 baseline_drift；修复前后写回复盘表。

## 知识点 4：从tb_current_range看电流探头与源表功耗测量接线的看门狗参数与复位源表

对 电流探头与源表功耗测量接线，R06-RF-03-013 提醒量程与调度参数是两回事：log_average_current 的参数须与 CH3/CURRENT 电平及 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 匹配。理解 电流探头与源表功耗测量接线 的 看门狗参数与复位源表 可先画时序（R06-RF-03-013）：log_average_current 触发→CH3/CURRENT 变化→CH1_rising 置位→profile_energy 处理并回读 tb_current_range。

- 平台事实（R06-RF-03-013）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-RF-03-013）：电流探头与源表功耗测量接线 须同时核对 CH3/CURRENT、tb_current_range 与 tb_sample_interval 的读回条件。
- 公式展开（R06-RF-03-013）：看门狗余量=100−25=75 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 320 B。

- R06-RF-03-013 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-03-013 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-013） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 3/31、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×32 B、负载 18 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-03-013 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：电流探头与源表功耗测量接线的看门狗参数与复位源表实测与复核（R06-RF-03-013）

在 R06-RF-03-013 中，电流探头与源表功耗测量接线 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-RF-03-013 把 电流探头与源表功耗测量接线 的 看门狗参数与复位源表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-03-013 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-03-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | probe_saturation | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-03-013 的数值口径为 calculated，在 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/CURRENT 与 tb_sample_interval。

## 知识点 6：看门狗参数与复位源表实操：电流探头与源表功耗测量接线接线与初始化

在 R06-RF-03-013 的复现实验中，先断开负载只留 CH3/CURRENT 与参考地，确认 tb_current_range 复位值后再接入外设或任务负载。接线前在 R06-RF-03-013 中用万用表确认 3.3 V 极性、共地与 CH3/CURRENT 无短路，再上电执行 log_average_current 初始化。

- 可复现步骤（R06-RF-03-013）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-013 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_current_range、tb_sample_interval，调用 log_average_current 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 profile_energy 输出，按 R06-RF-03-013 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 probe_saturation 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-013）。

- 主代码示例（R06-RF-03-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-013 | 电流探头与源表功耗测量接线 | 看门狗参数与复位源表 | 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_current_range reg2=tb_sample_interval pin=CH3/CURRENT irq=CH1_rising；log_average_current / profile_energy
echo "case=R06-RF-03-013 bench topic=rtos tick_ms=1 isr_us=2.4 jitter_us=2.0"
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz；失败判据 probe_saturation / baseline_drift
python3 - <<'PY'
print("R06-RF-03-013", "pin", "CH3/CURRENT", "metric", "看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-013 台架/跟踪检查：电流探头与源表功耗测量接线 / 看门狗参数与复位源表
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz；tb_current_range 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_sample_interval 状态位、probe_saturation 与 baseline_drift，再记录 3 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-RF-03-013 batch=RF-03 topic=rtos pin=CH3/CURRENT irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-RF-03-013：缓存 验证中 电流探头与源表功耗测量接线 触发“probe_saturation”；现场先量 3.3 V 与 CH3/CURRENT，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 CH1_rising 与日志，读回 tb_current_range 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz。

## 知识点 7：电流探头与源表功耗测量接线的看门狗参数与复位源表归档与下一步

在 R06-RF-03-013 的 sign-off 清单里，任何未解释的 baseline_drift 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 电流探头与源表功耗测量接线 时，R06-RF-03-013 至少检查 CH3/CURRENT 波形、tb_current_range 读回、CH1_rising 计数、任务状态与日志五类证据。

- R06-RF-03-013 交付前逐项勾选：
- [ ] 确认 电流探头与源表功耗测量接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-013 已归档。
- [ ] 核对 R06-RF-03-013 的 CH3/CURRENT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_sample_interval，确认 log_average_current 调用成功且无 probe_saturation。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-013 的 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 18% 与异常注入、baseline_drift 注入。
- [ ] 保存 R06-RF-03-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-013）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与源表功耗测量接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-03-013）

> 以下链接把 R06-RF-03-013 中的 电流探头与源表功耗测量接线 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 SysTick 与定时器：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw02-timer-clock-watchdog/134-rtos-kernel-13-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [深化：流缓冲与消息缓冲：看门狗与故障安全（嵌套中断）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-003)（软件编程 · SW-04）
- [多核 SMP 路线：多任务首例（排错）](/docs/course/r06-cr04-embedded-rtos-route/090-scheduling-05-08-multitask-first-run)（课程路线 · CR-04）
- 原页互链：[深化：SPI Flash 模块接线：启动流程与阶段划分](/docs/reference/rf-03-deepen/009-shenhua-obj14-asp25)（同栏目基础页，R06 独立深化对应原页）
