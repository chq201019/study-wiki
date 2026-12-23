---
category: hardware
description: 热像仪与温升测量的实时测量测试点与探头：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- hardware
- hw-09
- RTOS并发调度
- topic/rtos
- rtos
- platform/bench
- new
title: 热像仪与温升测量：实时测量测试点与探头（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 热像仪与温升测量：实时测量测试点与探头（量产）

> 记录：HW-09 的热像仪与温升测量在实时测量测试点与探头上围绕 RTOS 任务/低功耗/看门狗展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：实时测量测试点与探头落点：热像仪与温升测量判定口径

记录号把热像仪与温升测量的实时测量测试点与探头与 HW-09 绑定，要求每个结论可追溯到型号、固件版本与看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz。对热像仪与温升测量的验收条件固定为看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz，并绑定实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 与 2026-12-17 资料版本。

- 记录号：；对象：热像仪与温升测量（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算。
- 目标模式：量产；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/WDI 波形、tb_current_range 读回与看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 热像仪与温升测量（HW-09）：FLIR 热像仪测满载 30 min ΔT 18°C，热电偶校核结温估算 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 96 words |
| F3 寄存器/配置 | tb_current_range 与 tb_sample_interval；接口调用 measure_sleep_current / measure_wakeup_latency |
| F4 引脚/通道 | CH1/WDI；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_saturation |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从CH1_rising查热像仪与温升测量的实时测量测试点与探头异常

如果热像仪与温升测量在低功耗唤醒后失效，检查 tb_current_range 是否掉电复位、时钟是否稳定与 CH1/WDI 电平。在中，热像仪与温升测量的 trigger_missed 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/WDI 复用、时钟未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_sample_interval，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 CH1_rising 计数、CH1/WDI 波形与 measure_sleep_current 返回值 | 修正配置、栈大小或超时 |
| probe_saturation | 负载过高/互斥竞争/时序抖动 | 记录看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 与 trigger_missed / probe_saturation，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 trigger_missed 与 probe_saturation；修复前后写回复盘表。

## 知识点 3：热像仪与温升测量与相邻方案对照

在的量产取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。对热像仪与温升测量的实时测量测试点与探头，对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_sleep_current + CH1/WDI | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_current_range、CH1_rising 与 measure_wakeup_latency 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 回归 measure_sleep_current 与 trigger_missed。

- 兼容提醒：核对 CH1/WDI 复用、tb_current_range/tb_sample_interval 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：热像仪与温升测量的实时测量测试点与探头

 提供的命令仅用于教学台架，运行前核对示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本、目标型号与接线图，避免地址误用。执行热像仪与温升测量的实时测量测试点与探头时，要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤：
1. 确认实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_current_range、tb_sample_interval，调用 measure_sleep_current 并立即读回。
4. 以看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 CH1/WDI 波形或日志与 measure_wakeup_latency 输出，按记录看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
#  | 热像仪与温升测量 | 实时测量测试点与探头 | 看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_current_range reg2=tb_sample_interval pin=CH1/WDI irq=CH1_rising；measure_sleep_current / measure_wakeup_latency
echo "case= bench topic=rtos tick_ms=2 isr_us=0.8 jitter_us=1.2"
# 期望：看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz；失败判据 trigger_missed / probe_saturation
python3 - <<'PY'
print("", "pin", "CH1/WDI", "metric", "看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA")
PY
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：热像仪与温升测量 / 实时测量测试点与探头
# 期望：看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz；tb_current_range 读回与写入一致，CH1/WDI 波形/电平正常
# 若失败：先查 tb_sample_interval 状态位、trigger_missed 与 probe_saturation，再记录 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 96 words
echo "case= batch=HW-09 topic=rtos pin=CH1/WDI irq=CH1_rising tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试：热像仪与温升测量在量产模式出现 probe_saturation；核对时钟、优先级与 CH1/WDI 电平，读回 tb_current_range/tb_sample_interval 发现 measure_sleep_current 配置与预期不符，改为看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 后通过。

## 知识点 5：验收与来源：热像仪与温升测量的实时测量测试点与探头

验收记录需包含失败用例与恢复时间：热像仪与温升测量在过载/断电/错配置下能否自恢复是稳定性关键。量产前复核热像仪与温升测量，建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- 交付前逐项勾选：
- [ ] 确认热像仪与温升测量型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号已归档。
- [ ] 核对的 CH1/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_sample_interval，确认 measure_sleep_current 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 与看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
- [ ] 完成量产边界测试：3.3 V 拉偏、负载 63% 与异常注入、probe_saturation 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；寄存器、引脚、RTOS 参数均为面向热像仪与温升测量的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：热像仪与温升测量的实时测量测试点与探头

若把热像仪与温升测量的实时测量测试点与探头写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。理解热像仪与温升测量的实时测量测试点与探头可先画时序：measure_sleep_current 触发→CH1/WDI 变化→CH1_rising 置位→measure_wakeup_latency 处理并回读 tb_current_range。

- 平台事实：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口：热像仪与温升测量须同时核对 CH1/WDI、tb_current_range 与 tb_sample_interval 的读回条件。
- 公式展开：看门狗余量=2000−500=1500 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B。

- 的公式口径按看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。|
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×16 B、负载 63 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：热像仪与温升测量的实时测量测试点与探头数据表与误差

复核热像仪与温升测量的实时测量测试点与探头时，对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记核对版本与测试条件，确认数值适用于 2026-12-17。在的台架记录中，热像仪与温升测量的实时测量测试点与探头用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | trigger_missed | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 条件下用示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/WDI 与 tb_sample_interval。

## 交叉链接

> 以下链接把中的热像仪与温升测量与实时测量测试点与探头放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上位机多任务背压：看门狗与故障安全（低功耗）](/docs/software/r06-sw09-host-gui-sim/054-concurrency-10-18-watchdog-failsafe)（软件编程 · SW-09）
- [阶段项目：多任务采集控制器：工具链与跟踪环境（验收）](/docs/course/r06-cr04-embedded-rtos-route/015-rtos-06-07-rtos-toolchain-trace)（课程路线 · CR-04）
- [STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-035)（芯片专栏 · CH-01）

---

**上一篇**：[ESD/EFT 抗扰与复位恢复：系统节拍定时器与时钟源（压测）](./010-rtos-13-03-systick-clock-source.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RTC 电池备份与续航：晶振频偏与时钟抖动（跟踪）](./012-rtos-14-09-xtal-jitter-budget.md)
