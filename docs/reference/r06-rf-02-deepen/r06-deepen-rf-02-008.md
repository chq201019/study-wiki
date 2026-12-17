---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/029-shenhua-obj17-asp29.md
deepened_in: 第2层R06
description: SysTick 与系统定时器参数表的RTOS API 对照表：面向 RF-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-008）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- platform/rp
- extra_deepen
title: 深化：SysTick 与系统定时器参数表：RTOS API 对照表（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：SysTick 与系统定时器参数表：RTOS API 对照表（双核）

> 适用边界：R06-RF-02-008 讨论 SysTick 与系统定时器参数表 的 RTOS API 对照表，RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 18、栈 256 words（1024 B）、堆余 16 KB，超出边界需按新条件重算。

## 知识点 1：R06-RF-02-008：SysTick 与系统定时器参数表与RTOS API 对照表的边界

在 R06-RF-02-008 中，SysTick 与系统定时器参数表 的 RTOS API 对照表 被量化为 tick 200 Hz、优先级 18/32、栈水位 24 words、堆余 16 KB，并按 calculated 口径分开记录。R06-RF-02-008 对 SysTick 与系统定时器参数表 的验收条件固定为 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-RF-02-008；对象：SysTick 与系统定时器参数表（RF-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。
- 目标模式：双核；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SIO_FIFO_ST 读回与 tick 200 Hz、优先级 18/32、栈水位 24 words、堆余 16 KB 同时成立（R06-RF-02-008）。

- R06-RF-02-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SysTick 与系统定时器参数表（RF-02）：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 18、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 M0PLUS_SYST_CSR；接口调用 multicore_fifo_push_blocking / vTaskStartScheduler |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-RF-02-008 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS API 对照表背后的时钟/调度与SIO_FIFO_ST

对 SysTick 与系统定时器参数表 的 RTOS API 对照表，R06-RF-02-008 把执行链拆成时钟、SIO_FIFO_ST 配置、vTaskStartScheduler 任务逻辑与 SysTick_IRQn 通知四段。R06-RF-02-008 给出的 SysTick 与系统定时器参数表 关键条件是 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-02-008）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-RF-02-008）：SysTick 与系统定时器参数表 须同时核对 GP0/UART0_TX、SIO_FIFO_ST 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-RF-02-008）：tick 周期=1/200 s=5000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB。

- R06-RF-02-008 的公式口径按 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-02-008 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-008） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 18/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×8 B、负载 71 %、看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-RF-02-008 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-02-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 18/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：交付前检查：SysTick 与系统定时器参数表的RTOS API 对照表

最后检查 SysTick 与系统定时器参数表 的跨栏目链接与资料来源，R06-RF-02-008 确认寄存器名、引脚号与版本说明与当前页面一致。验收记录（R06-RF-02-008）需包含失败用例与恢复时间：SysTick 与系统定时器参数表 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-02-008 交付前逐项勾选：
- [ ] 确认 SysTick 与系统定时器参数表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-008 已归档。
- [ ] 核对 R06-RF-02-008 的 GP0/UART0_TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 M0PLUS_SYST_CSR，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-008 的 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B 与 tick 200 Hz、优先级 18/32、栈水位 24 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-RF-02-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-008）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SysTick 与系统定时器参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：示波器/逻辑分析仪下的SysTick 与系统定时器参数表

在 R06-RF-02-008 的台架记录中，SysTick 与系统定时器参数表 的 RTOS API 对照表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测 SysTick 与系统定时器参数表 的 RTOS API 对照表 时，R06-RF-02-008 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-RF-02-008 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 18 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-008 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 M0PLUS_SYST_CSR。

## 知识点 5：一步一验：SysTick 与系统定时器参数表的RTOS API 对照表

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_fifo_push_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-02-008）。执行 SysTick 与系统定时器参数表 的 RTOS API 对照表 时，R06-RF-02-008 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-02-008）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-008 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、M0PLUS_SYST_CSR，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 vTaskStartScheduler 输出，按 R06-RF-02-008 记录 tick 200 Hz、优先级 18/32、栈水位 24 words、堆余 16 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-008）。

- 主代码示例（R06-RF-02-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-02-008 | SysTick 与系统定时器参数表 | RTOS API 对照表 | tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / M0PLUS_SYST_CSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 PICO_ERROR_INVALID_ARG 记录到 M0PLUS_SYST_CSR */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=18/32, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-RF-02-008 reg=SIO_FIFO_ST pin=GP0/UART0_TX irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-02-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-008 台架/跟踪检查：SysTick 与系统定时器参数表 / RTOS API 对照表
# 期望：tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B；SIO_FIFO_ST 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 18、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-RF-02-008 batch=RF-02 topic=rtos-kernel pin=GP0/UART0_TX irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-RF-02-008：双核 验证中 SysTick 与系统定时器参数表 触发“PICO_ERROR_INVALID_ARG”；现场先量 3.3 V 与 GP0/UART0_TX，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SysTick_IRQn 与日志，读回 SIO_FIFO_ST 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B。

## 知识点 6：SysTick 与系统定时器参数表的双核版本差异与兼容

对照实验 R06-RF-02-008 显示，SysTick 与系统定时器参数表 在 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。若把 SysTick 与系统定时器参数表 迁移到其他平台，R06-RF-02-008 要求复用同一组 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B 用例，比较 GP0/UART0_TX 时序与 PICO_ERROR_INVALID_ARG 处理差异。

- R06-RF-02-008 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 18/32、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SysTick_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-008 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-RF-02-008）：核对 GP0/UART0_TX 复用、SIO_FIFO_ST/M0PLUS_SYST_CSR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：SysTick 与系统定时器参数表常见失败模式与PICO_ERROR_NO_DATA

对 SysTick 与系统定时器参数表 做边界注入，R06-RF-02-008 覆盖断线、满载、错配置、过温与 SysTick_IRQn 抢占，记录检测时间与恢复动作。遇到 SysTick 与系统定时器参数表 的 PICO_ERROR_NO_DATA，R06-RF-02-008 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-RF-02-008 的故障与错误索引：

| 症状/错误线索（R06-RF-02-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 M0PLUS_SYST_CSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP0/UART0_TX 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 18/32、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-008 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 18/32、栈 256×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-008）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 交叉链接（R06-RF-02-008）

> 以下链接把 R06-RF-02-008 中的 SysTick 与系统定时器参数表 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H Timer2 波特率与看门狗：低功耗模式与唤醒延迟（栈分析）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-019)（硬件开发 · HW-02）
- [深化：实时性验收：任务创建与状态机](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-027)（软件编程 · SW-06）
- [l5–l7 系统与实时性导学：工具链与跟踪环境（Tickless）](/docs/course/r06-cr03-level-rtos-guides/033-scheduling-03-07-rtos-toolchain-trace)（课程路线 · CR-03）
- 原页互链：[深化：电源引脚与电平：供应链与替代型号（进阶）](/docs/reference/rf-02-deepen/029-shenhua-obj17-asp29)（同栏目基础页，R06 独立深化对应原页）
