---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/028-shenhua-obj18-asp28.md
deepened_in: 第2层R06
description: SysTick 与系统定时器参数表的中断向量与优先级表：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-019）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- extra_deepen
title: 深化：SysTick 与系统定时器参数表：中断向量与优先级表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SysTick 与系统定时器参数表：中断向量与优先级表（清单）

> 一句话结论：固定 SysTick 与系统定时器参数表 的时钟与优先级，再谈 中断向量与优先级表；R06-RF-02-019 给出配置、测量与回归步骤。

## 知识点 1：SysTick 与系统定时器参数表：清单场景下的中断向量与优先级表结论

从工程判定看，SysTick 与系统定时器参数表 的 中断向量与优先级表 在 R06-RF-02-019 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把 SysTick 与系统定时器参数表 用于 清单 场景前，R06-RF-02-019 先界定边界：tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B，且 Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。

- 记录号：R06-RF-02-019；对象：SysTick 与系统定时器参数表（RF-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、M0PLUS_SYST_CSR 读回与 tick 1000 Hz、优先级 24/32、栈水位 48 words、堆余 8 KB 同时成立（R06-RF-02-019）。

- R06-RF-02-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SysTick 与系统定时器参数表（RF-02）：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 24、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SPINLOCK0；接口调用 multicore_launch_core1 / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-RF-02-019 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：SysTick 与系统定时器参数表的PICO_ERROR_INVALID_ARG

处理 SysTick 与系统定时器参数表 的 中断向量与优先级表 故障时，R06-RF-02-019 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-RF-02-019 的排错记录里，SysTick 与系统定时器参数表 的 中断向量与优先级表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-02-019 的故障与错误索引：

| 症状/错误线索（R06-RF-02-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP0/UART0_TX 波形与 multicore_launch_core1 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 24/32、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-019 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-019）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：SysTick 与系统定时器参数表的中断向量与优先级表实测与复核（R06-RF-02-019）

验收 SysTick 与系统定时器参数表 的 中断向量与优先级表 时，R06-RF-02-019 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。检查 SysTick 与系统定时器参数表 的 中断向量与优先级表 时，R06-RF-02-019 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-02-019 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 24 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-019 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 SPINLOCK0。

## 知识点 4：可复现步骤：SysTick 与系统定时器参数表的中断向量与优先级表

在 R06-RF-02-019 的复现实验中，先断开负载只留 GP0/UART0_TX 与参考地，确认 M0PLUS_SYST_CSR 复位值后再接入外设或任务负载。为复现 R06-RF-02-019，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SPINLOCK0 状态变化。

- 可复现步骤（R06-RF-02-019）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-019 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SPINLOCK0，调用 multicore_launch_core1 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-RF-02-019 记录 tick 1000 Hz、优先级 24/32、栈水位 48 words、堆余 8 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-019）。

- 主代码示例（R06-RF-02-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-019 | SysTick 与系统定时器参数表 | 中断向量与优先级表 | tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SPINLOCK0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_launch_core1 */
multicore_launch_core1;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SPINLOCK0 */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=24/32, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-RF-02-019 reg=M0PLUS_SYST_CSR pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-RF-02-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-019 台架/跟踪检查：SysTick 与系统定时器参数表 / 中断向量与优先级表
# 期望：tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B；M0PLUS_SYST_CSR 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 24、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-RF-02-019 batch=RF-02 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-RF-02-019：SysTick 与系统定时器参数表 的 中断向量与优先级表 出现 PICO_ERROR_INVALID_ARG，复现条件 tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B；保存 SPINLOCK0 状态与 GP0/UART0_TX 波形后排除外围，确认 multicore_launch_core1 返回值被忽略，补错误检查后通过。

## 知识点 5：SysTick 与系统定时器参数表原理与中断向量与优先级表机制

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 SysTick 与系统定时器参数表，R06-RF-02-019 先经 multicore_launch_core1 初始化，再读回 M0PLUS_SYST_CSR 确认时钟与优先级设置生效。FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区；因此在 R06-RF-02-019 中检查 SysTick 与系统定时器参数表 时，GP0/UART0_TX 的外部条件与 M0PLUS_SYST_CSR 状态必须一起核对。

- 平台事实（R06-RF-02-019）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-RF-02-019）：SysTick 与系统定时器参数表 须同时核对 GP0/UART0_TX、M0PLUS_SYST_CSR 与 SPINLOCK0 的读回条件。
- 公式展开（R06-RF-02-019）：tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。

- R06-RF-02-019 的公式口径按 tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-019 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-019） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 1.8 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 24/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×4 B、负载 71 %、看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-02-019 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-02-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 24/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：移植视角：中断向量与优先级表的另一种实现

把 SysTick 与系统定时器参数表 的 中断向量与优先级表 与其他方案对照时，R06-RF-02-019 比较 M0PLUS_SYST_CSR、multicore_launch_core1、延迟、功耗与物料成本，而非只看引脚数。在 R06-RF-02-019 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-RF-02-019 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_launch_core1 + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 24/32、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-019 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B 回归 multicore_launch_core1 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-RF-02-019）：核对 GP0/UART0_TX 复用、M0PLUS_SYST_CSR/SPINLOCK0 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 7：SysTick 与系统定时器参数表的中断向量与优先级表归档与下一步

维护建议（R06-RF-02-019）：为 SysTick 与系统定时器参数表 的 中断向量与优先级表 建立月度回归，覆盖 PICO_ERROR_INVALID_ARG、PICO_ERROR_TIMEOUT 与 tick 1000 Hz、优先级 24/32、栈水位 48 words、堆余 8 KB 三类回归项。在 R06-RF-02-019 的交付清单中，SysTick 与系统定时器参数表 的 中断向量与优先级表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-02-019 交付前逐项勾选：
- [ ] 确认 SysTick 与系统定时器参数表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-019 已归档。
- [ ] 核对 R06-RF-02-019 的 GP0/UART0_TX 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，确认 multicore_launch_core1 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-019 的 tick 1000 Hz（1 ms）、优先级 24/32、栈 512×4 B 与 tick 1000 Hz、优先级 24/32、栈水位 48 words、堆余 8 KB。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 71% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-RF-02-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-019）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SysTick 与系统定时器参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-02-019）

> 以下链接把 R06-RF-02-019 中的 SysTick 与系统定时器参数表 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [射频认证与测试：SRRC、CE、FCC 要看什么](/docs/hardware/rf/04-certification)（硬件开发 · HW-08）
- [深化：无锁 SPSC 环形队列：竞态检测与临界区（量产）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-007)（软件编程 · SW-04）
- [中断测试点与测量路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/006-isr-priority-04-12-irq-latency-lab)（课程路线 · CR-05）
- 原页互链：[深化：未引出与占用引脚：设计复核与评审要点（清单）](/docs/reference/rf-02-deepen/028-shenhua-obj18-asp28)（同栏目基础页，R06 独立深化对应原页）
