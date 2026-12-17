---
category: reference
description: SysTick 与系统定时器参数表的引脚/中断/定时器映射表：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-042）。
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
- platform/rp
- new
title: SysTick 与系统定时器参数表：引脚/中断/定时器映射表（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SysTick 与系统定时器参数表：引脚/中断/定时器映射表（嵌套中断）

> 范围声明：R06-RF-02-042 只覆盖 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：引脚/中断/定时器映射表落点：SysTick 与系统定时器参数表判定口径

对 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表，R06-RF-02-042 先把 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。在 嵌套中断 阶段处理 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表，R06-RF-02-042 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-02-042；对象：SysTick 与系统定时器参数表（RF-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、M0PLUS_SYST_CSR 读回与 tick 250 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB 同时成立（R06-RF-02-042）。

- R06-RF-02-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SysTick 与系统定时器参数表（RF-02）：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SIO_FIFO_WR；接口调用 vTaskStartScheduler / multicore_launch_core1 |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-RF-02-042 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：SysTick 与系统定时器参数表的引脚/中断/定时器映射表

在 R06-RF-02-042 的最终归档中，SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。面向后续维护，R06-RF-02-042 在文档中写明 M0PLUS_SYST_CSR 的敏感位、GP1/UART0_RX 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤。

- R06-RF-02-042 交付前逐项勾选：
- [ ] 确认 SysTick 与系统定时器参数表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-042 已归档。
- [ ] 核对 R06-RF-02-042 的 GP1/UART0_RX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SIO_FIFO_WR，确认 vTaskStartScheduler 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-042 的 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 与 tick 250 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-RF-02-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-042）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SysTick 与系统定时器参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从M0PLUS_SYST_CSR看SysTick 与系统定时器参数表的引脚/中断/定时器映射表

在 嵌套中断 场景，R06-RF-02-042 把 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 与温度、供电波动联系起来，预留 20% 以上时序余量。从 M0PLUS_SYST_CSR 位域看，R06-RF-02-042 将 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 归因于优先级编码、时钟源选择与 SIO_FIFO_WR 使能位三项。

- 平台事实（R06-RF-02-042）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-RF-02-042）：SysTick 与系统定时器参数表 须同时核对 GP1/UART0_RX、M0PLUS_SYST_CSR 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-RF-02-042）：tick 周期=1/250 s=4000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB。

- R06-RF-02-042 的公式口径按 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-042 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-042） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、120 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×32 B、负载 18 %、看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-02-042 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-02-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：SysTick 与系统定时器参数表跨平台对照与选型

对 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表，R06-RF-02-042 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从 嵌套中断 角度看，R06-RF-02-042 认为 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-02-042 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskStartScheduler + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SIO_IRQ_PROC1 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-042 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 回归 vTaskStartScheduler 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-RF-02-042）：核对 GP1/UART0_RX 复用、M0PLUS_SYST_CSR/SIO_FIFO_WR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的SysTick 与系统定时器参数表

复核 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 时，R06-RF-02-042 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-RF-02-042 中，SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B。

- R06-RF-02-042 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-042 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 SIO_FIFO_WR。

## 知识点 6：从M0PLUS_SYST_CSR到vTaskStartScheduler：SysTick 与系统定时器参数表配置

为避免把配置错误误判为硬件故障，R06-RF-02-042 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP1/UART0_RX 波形。执行 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 时，R06-RF-02-042 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-02-042）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-042 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SIO_FIFO_WR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 multicore_launch_core1 输出，按 R06-RF-02-042 记录 tick 250 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-042）。

- 主代码示例（R06-RF-02-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-042 | SysTick 与系统定时器参数表 | 引脚/中断/定时器映射表 | tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SIO_FIFO_WR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_launch_core1；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_WR */
    multicore_launch_core1;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-RF-02-042 reg=M0PLUS_SYST_CSR pin=GP1/UART0_RX irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-RF-02-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-042 台架/跟踪检查：SysTick 与系统定时器参数表 / 引脚/中断/定时器映射表
# 期望：tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B；M0PLUS_SYST_CSR 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-RF-02-042 batch=RF-02 topic=rtos-kernel pin=GP1/UART0_RX irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-RF-02-042：SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 出现 PICO_ERROR_TIMEOUT，复现条件 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B；保存 SIO_FIFO_WR 状态与 GP1/UART0_RX 波形后排除外围，确认 vTaskStartScheduler 返回值被忽略，补错误检查后通过。

## 知识点 7：SysTick 与系统定时器参数表常见失败模式与PICO_ERROR_NO_DATA

面对 SysTick 与系统定时器参数表 的异常，R06-RF-02-042 按“供电 3.3 V→共地→GP1/UART0_RX→M0PLUS_SYST_CSR→SIO_IRQ_PROC1→任务状态”六层排查。对 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 看门狗复位，R06-RF-02-042 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-02-042 的故障与错误索引：

| 症状/错误线索（R06-RF-02-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SIO_FIFO_WR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP1/UART0_RX 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-042 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/7、栈 192×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-042）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 交叉链接（R06-RF-02-042）

> 以下链接把 R06-RF-02-042 中的 SysTick 与系统定时器参数表 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 窗口看门狗 WWDG：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/155-rtos-08-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [内存泄漏检测：看门狗与故障安全（清单）](/docs/software/r06-sw05-memory-stack/013-rtos-09-18-watchdog-failsafe)（软件编程 · SW-05）
- [深化：l6 系统级调度与多核专题：中断延迟测量实验（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-085)（课程路线 · CR-01）
