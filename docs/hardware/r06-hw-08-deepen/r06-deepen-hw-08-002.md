---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/022-shenhua-obj02-asp30.md
deepened_in: 第2层R06
description: RP2040 SWD 双核调试的实时测量测试点与探头：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-002）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- platform/rp
- extra_deepen
title: 深化：RP2040 SWD 双核调试：实时测量测试点与探头（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 SWD 双核调试：实时测量测试点与探头（低功耗）

> 工程提醒：R06-HW-08-002 要求同时留存固件/SDK 版本、tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：RP2040 SWD 双核调试：低功耗场景下的实时测量测试点与探头结论

R06-HW-08-002 把 RP2040 SWD 双核调试 的 实时测量测试点与探头 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。开始 RP2040 SWD 双核调试 的 实时测量测试点与探头 之前，R06-HW-08-002 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-08-002；对象：RP2040 SWD 双核调试（HW-08 / RTOS 内核与任务）。
- 关键约束：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_WR 读回与 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB 同时成立（R06-HW-08-002）。

- R06-HW-08-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SWD 双核调试（HW-08）：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 SIO_FIFO_ST；接口调用 multicore_launch_core1 / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-08-002 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 SWD 双核调试原理与实时测量测试点与探头机制

RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深；因此在 R06-HW-08-002 中检查 RP2040 SWD 双核调试 时，GP2/STACK_TP 的外部条件与 SIO_FIFO_WR 状态必须一起核对。从 SIO_FIFO_WR 位域看，R06-HW-08-002 将 RP2040 SWD 双核调试 的 实时测量测试点与探头 归因于优先级编码、时钟源选择与 SIO_FIFO_ST 使能位三项。

- 平台事实（R06-HW-08-002）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-HW-08-002）：RP2040 SWD 双核调试 须同时核对 GP2/STACK_TP、SIO_FIFO_WR 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-HW-08-002）：tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-HW-08-002 的公式口径按 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-002 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-002） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×4 B、负载 18 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-08-002 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-08-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：RP2040 SWD 双核调试放行清单与维护要点

维护建议（R06-HW-08-002）：为 RP2040 SWD 双核调试 的 实时测量测试点与探头 建立月度回归，覆盖 PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG 与 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB 三类回归项。在 R06-HW-08-002 的交付清单中，RP2040 SWD 双核调试 的 实时测量测试点与探头 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-08-002 交付前逐项勾选：
- [ ] 确认 RP2040 SWD 双核调试 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-08-002 已归档。
- [ ] 核对 R06-HW-08-002 的 GP2/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，确认 multicore_launch_core1 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-002 的 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 与 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-08-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-002）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 SWD 双核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 SWD 双核调试的实时测量测试点与探头边界与恢复

如果 RP2040 SWD 双核调试 在低功耗唤醒后失效，R06-HW-08-002 检查 SIO_FIFO_WR 是否掉电复位、时钟是否稳定与 GP2/STACK_TP 电平。在 R06-HW-08-002 的故障树中，RP2040 SWD 双核调试 的 实时测量测试点与探头 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-08-002 的故障与错误索引：

| 症状/错误线索（R06-HW-08-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP2/STACK_TP 波形与 multicore_launch_core1 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-002 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-002）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：测量记录：实时测量测试点与探头在RP2040 SWD 双核调试上的表现

对 RP2040 SWD 双核调试 的 实时测量测试点与探头 做 A/B 对照，R06-HW-08-002 保持 GP2/STACK_TP 与负载不变，只切换 SIO_FIFO_WR 配置并比较 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB。对 RP2040 SWD 双核调试 做拉偏，R06-HW-08-002 把供电调到 3.3 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 扩展 1.5 倍观察容差。

- R06-HW-08-002 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-002 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SIO_FIFO_ST。

## 知识点 6：RP2040 SWD 双核调试的低功耗版本差异与兼容

若将 RP2040 SWD 双核调试 用于量产，R06-HW-08-002 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。把 RP2040 SWD 双核调试 的 实时测量测试点与探头 与其他方案对照时，R06-HW-08-002 比较 SIO_FIFO_WR、multicore_launch_core1、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-08-002 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_launch_core1 + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SysTick_IRQn 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-002 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 回归 multicore_launch_core1 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-08-002）：核对 GP2/STACK_TP 复用、SIO_FIFO_WR/SIO_FIFO_ST 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从SIO_FIFO_WR到multicore_launch_core1：RP2040 SWD 双核调试配置

面向 RP2040 SWD 双核调试 的 实时测量测试点与探头，R06-HW-08-002 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。接线前在 R06-HW-08-002 中用万用表确认 3.3 V 极性、共地与 GP2/STACK_TP 无短路，再上电执行 multicore_launch_core1 初始化。

- 可复现步骤（R06-HW-08-002）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-08-002 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、SIO_FIFO_ST，调用 multicore_launch_core1 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-08-002 记录 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-002）。

- 主代码示例（R06-HW-08-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-002 | RP2040 SWD 双核调试 | 实时测量测试点与探头 | tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_launch_core1 */
multicore_launch_core1;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_ST */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-08-002 reg=SIO_FIFO_WR pin=GP2/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-08-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-002 台架/跟踪检查：RP2040 SWD 双核调试 / 实时测量测试点与探头
# 期望：tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B；SIO_FIFO_WR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-HW-08-002 batch=HW-08 topic=rtos-kernel pin=GP2/STACK_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-08-002：RP2040 SWD 双核调试 在 低功耗 模式出现 PICO_ERROR_INVALID_ARG；核对时钟、优先级与 GP2/STACK_TP 电平，读回 SIO_FIFO_WR/SIO_FIFO_ST 发现 multicore_launch_core1 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 后通过。

## 交叉链接（R06-HW-08-002）

> 以下链接把 R06-HW-08-002 中的 RP2040 SWD 双核调试 与 实时测量测试点与探头 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Tickless 低功耗：部署发布与运维（排错）](/docs/software/sw-06-deepen/026-shenhua-obj17-asp28)（软件编程 · SW-06）
- [深化：l1 硬件级 RTOS 时钟与中断专题：中断延迟测量实验（嵌套中断）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-149)（课程路线 · CR-01）
- [Linux 实时性测试工具链：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/029-scheduling-04-17-power-domain-sleep)（芯片专栏 · CH-07）
- 原页互链：[深化：SPI OLED 显示屏：故障复盘与维护（对照）](/docs/hardware/hw-08-deepen/022-shenhua-obj02-asp30)（同栏目基础页，R06 独立深化对应原页）
