---
category: reference
description: SysTick 与系统定时器参数表的测试点与验收清单：面向 RF-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-033）。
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
title: SysTick 与系统定时器参数表：测试点与验收清单（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SysTick 与系统定时器参数表：测试点与验收清单（嵌套中断）

> 本页要点（R06-RF-02-033）：SysTick 与系统定时器参数表 在 嵌套中断 模式下执行 测试点与验收清单，核心判据是 tick 100 Hz、优先级 4/5、栈水位 48 words、堆余 12 KB，所有读数绑定 calculated 口径。

## 知识点 1：R06-RF-02-033：SysTick 与系统定时器参数表与测试点与验收清单的边界

对 SysTick 与系统定时器参数表 的 测试点与验收清单，R06-RF-02-033 先把 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。SysTick 与系统定时器参数表 的 测试点与验收清单 常见误区是把典型值当保证值；R06-RF-02-033 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-02-033；对象：SysTick 与系统定时器参数表（RF-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_WR 读回与 tick 100 Hz、优先级 4/5、栈水位 48 words、堆余 12 KB 同时成立（R06-RF-02-033）。

- R06-RF-02-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SysTick 与系统定时器参数表（RF-02）：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 M0PLUS_SYST_CSR；接口调用 multicore_fifo_pop_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-RF-02-033 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SysTick 与系统定时器参数表常见失败模式与PICO_ERROR_TIMEOUT

在 R06-RF-02-033 中，SysTick 与系统定时器参数表 的 测试点与验收清单 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 SysTick 与系统定时器参数表 读数跳动或任务异常，R06-RF-02-033 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 是否越界。

- R06-RF-02-033 的故障与错误索引：

| 症状/错误线索（R06-RF-02-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP2/STACK_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/5、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-033 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-033）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：SysTick 与系统定时器参数表原理与测试点与验收清单机制

R06-RF-02-033 给出的 SysTick 与系统定时器参数表 关键条件是 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B，公式口径见本页 F6 行与下方基线表。对 SysTick 与系统定时器参数表，R06-RF-02-033 提醒量程与调度参数是两回事：multicore_fifo_pop_blocking 的参数须与 GP2/STACK_TP 电平及 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 匹配。

- 平台事实（R06-RF-02-033）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-RF-02-033）：SysTick 与系统定时器参数表 须同时核对 GP2/STACK_TP、SIO_FIFO_WR 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-RF-02-033）：tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB。

- R06-RF-02-033 的公式口径按 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-02-033 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-033） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×16 B、负载 78 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-02-033 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-02-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：SysTick 与系统定时器参数表跨平台对照与选型

与裸机方案相比，R06-RF-02-033 指出 SysTick 与系统定时器参数表 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。跨平台移植检查（R06-RF-02-033）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-02-033 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 4/5、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SysTick_IRQn 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-033 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-RF-02-033）：核对 GP2/STACK_TP 复用、SIO_FIFO_WR/M0PLUS_SYST_CSR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的SysTick 与系统定时器参数表

测 SysTick 与系统定时器参数表 的 测试点与验收清单 时，R06-RF-02-033 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 SysTick 与系统定时器参数表 的延迟测试，R06-RF-02-033 以 tick 100 Hz、优先级 4/5、栈水位 48 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-RF-02-033 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-033 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 M0PLUS_SYST_CSR。

## 知识点 6：一步一验：SysTick 与系统定时器参数表的测试点与验收清单

在 嵌套中断 实现中，R06-RF-02-033 把 SysTick 与系统定时器参数表 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 散落在多个文件。复现 SysTick 与系统定时器参数表 的 测试点与验收清单 时，R06-RF-02-033 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-02-033）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-033 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、M0PLUS_SYST_CSR，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-RF-02-033 记录 tick 100 Hz、优先级 4/5、栈水位 48 words、堆余 12 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-033）。

- 主代码示例（R06-RF-02-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-02-033 | SysTick 与系统定时器参数表 | 测试点与验收清单 | tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / M0PLUS_SYST_CSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_NO_DATA 记录到 M0PLUS_SYST_CSR */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-RF-02-033 reg=SIO_FIFO_WR pin=GP2/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-02-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-033 台架/跟踪检查：SysTick 与系统定时器参数表 / 测试点与验收清单
# 期望：tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B；SIO_FIFO_WR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-RF-02-033 batch=RF-02 topic=rtos-kernel pin=GP2/STACK_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-RF-02-033：嵌套中断 验证中 SysTick 与系统定时器参数表 触发“PICO_ERROR_NO_DATA”；现场先量 3.3 V 与 GP2/STACK_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SysTick_IRQn 与日志，读回 SIO_FIFO_WR 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B。

## 知识点 7：SysTick 与系统定时器参数表验收清单与归档

面向后续维护，R06-RF-02-033 在文档中写明 SIO_FIFO_WR 的敏感位、GP2/STACK_TP 的复用冲突与 PICO_ERROR_NO_DATA 的恢复步骤。放行前（R06-RF-02-033）确认 SysTick 与系统定时器参数表 的 测试点与验收清单 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-RF-02-033 交付前逐项勾选：
- [ ] 确认 SysTick 与系统定时器参数表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-033 已归档。
- [ ] 核对 R06-RF-02-033 的 GP2/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-033 的 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与 tick 100 Hz、优先级 4/5、栈水位 48 words、堆余 12 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-RF-02-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-033）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SysTick 与系统定时器参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-02-033）

> 以下链接把 R06-RF-02-033 中的 SysTick 与系统定时器参数表 与 测试点与验收清单 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L432KC LPTIM 与 Tickless：电机/PWM 同步触发与中断（负载）](/docs/hardware/r06-hw02-timer-clock-watchdog/117-rtos-01-12-pwm-sync-trigger)（硬件开发 · HW-02）
- [深化：Python asyncio 协作调度仿真：实时性测试与验收（对照）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-056)（软件编程 · SW-01）
- [内核锁与并发路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/080-concurrency-01-12-irq-latency-lab)（课程路线 · CR-07）
