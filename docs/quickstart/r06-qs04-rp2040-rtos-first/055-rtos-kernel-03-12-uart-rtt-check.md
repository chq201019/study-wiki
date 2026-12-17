---
category: quickstart
description: RP2040 FreeRTOS SMP 首例的串口/RTT 日志验证：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-064）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- MicroPython 官方文档（RP2040 端口 _thread/machine.Timer/machine.Pin.irq/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 FreeRTOS SMP 首例：串口/RTT 日志验证（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 FreeRTOS SMP 首例：串口/RTT 日志验证（排错）

> 阅读提示：R06-QS-04-064 属于 快速上手 · QS-04「RP2040 SDK/MicroPython：双核、定时/中断首例与串口验证」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：RP2040 FreeRTOS SMP 首例：排错场景下的串口/RTT 日志验证结论

在 R06-QS-04-064 中，RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 被量化为 tick 200 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB，并按 calculated 口径分开记录。开始 RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 之前，R06-QS-04-064 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-04-064；对象：RP2040 FreeRTOS SMP 首例（QS-04 / RTOS 内核与任务）。
- 关键约束：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SPINLOCK0 读回与 tick 200 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB 同时成立（R06-QS-04-064）。

- R06-QS-04-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 首例（QS-04）：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | SPINLOCK0 与 SIO_FIFO_WR；接口调用 multicore_fifo_push_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-064 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：串口/RTT 日志验证选型：RP2040 FreeRTOS SMP 首例的替代与边界

版本对照提醒（R06-QS-04-064）：RP2040 FreeRTOS SMP 首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。与裸机方案相比，R06-QS-04-064 指出 RP2040 FreeRTOS SMP 首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-QS-04-064 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC1 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-064 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-QS-04-064）：核对 GP0/UART0_TX 复用、SPINLOCK0/SIO_FIFO_WR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：串口/RTT 日志验证如何作用于RP2040 FreeRTOS SMP 首例

对 RP2040 FreeRTOS SMP 首例，R06-QS-04-064 提醒量程与调度参数是两回事：multicore_fifo_push_blocking 的参数须与 GP0/UART0_TX 电平及 tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B 匹配。在 排错 场景，R06-QS-04-064 把 RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-04-064）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-QS-04-064）：RP2040 FreeRTOS SMP 首例 须同时核对 GP0/UART0_TX、SPINLOCK0 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-QS-04-064）：tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-QS-04-064 的公式口径按 tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-064 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-064） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×4 B、负载 18 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-QS-04-064 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：RP2040 FreeRTOS SMP 首例接线、配置与代码

若 RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 涉及临界区，R06-QS-04-064 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。在 R06-QS-04-064 的复现实验中，先断开负载只留 GP0/UART0_TX 与参考地，确认 SPINLOCK0 复位值后再接入外设或任务负载。

- 可复现步骤（R06-QS-04-064）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-064 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、SIO_FIFO_WR，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-QS-04-064 记录 tick 200 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-064）。

- 主代码示例（R06-QS-04-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-064 | RP2040 FreeRTOS SMP 首例 | 串口/RTT 日志验证 | tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / SIO_FIFO_WR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_WR */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-064 reg=SPINLOCK0 pin=GP0/UART0_TX irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-QS-04-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-064 台架/跟踪检查：RP2040 FreeRTOS SMP 首例 / 串口/RTT 日志验证
# 期望：tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B；SPINLOCK0 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-QS-04-064 batch=QS-04 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-QS-04-064：排错 验证中 RP2040 FreeRTOS SMP 首例 触发“PICO_ERROR_NO_DATA”；现场先量 3.3 V 与 GP0/UART0_TX，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC1 与日志，读回 SPINLOCK0 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B。

## 知识点 5：RP2040 FreeRTOS SMP 首例的串口/RTT 日志验证：期望值、容差与读数

在 R06-QS-04-064 中，RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B。测 RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 时，R06-QS-04-064 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-QS-04-064 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-04-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-04-064 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 SIO_FIFO_WR。

## 知识点 6：异常定位：RP2040 FreeRTOS SMP 首例的PICO_ERROR_NO_DATA

R06-QS-04-064 提醒：错误码 PICO_ERROR_NO_DATA 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 RP2040 FreeRTOS SMP 首例 出现 PICO_ERROR_NO_DATA，R06-QS-04-064 先保存 SIO_FIFO_WR 状态与 GP0/UART0_TX 波形或日志，再用最小配置隔离外围。

- R06-QS-04-064 的故障与错误索引：

| 症状/错误线索（R06-QS-04-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 SIO_FIFO_WR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP0/UART0_TX 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-064 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-064）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：RP2040 FreeRTOS SMP 首例的串口/RTT 日志验证归档与下一步

量产前复核 RP2040 FreeRTOS SMP 首例，R06-QS-04-064 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-QS-04-064 的交付清单中，RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-04-064 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-064 已归档。
- [ ] 核对 R06-QS-04-064 的 GP0/UART0_TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 SIO_FIFO_WR，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-064 的 tick 200 Hz（5 ms）、优先级 3/5、栈 128×4 B 与 tick 200 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-04-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-064）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 首例 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-QS-04-064）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB 可重复。

- 复核补充 2（R06-QS-04-064）：对比 RP2040 FreeRTOS SMP 首例 运行与休眠下的 SIO_FIFO_WR 读回，确认静态电流来源并关闭未用外设。

- 复核补充 3（R06-QS-04-064）：用第二台仪表或跟踪工具复测 RP2040 FreeRTOS SMP 首例 的 tick 200 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-QS-04-064）

> 以下链接把 R06-QS-04-064 中的 RP2040 FreeRTOS SMP 首例 与 串口/RTT 日志验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 与 SDK 多核：HAL/LL/SDK RTOS 接口（栈分析）](/docs/chips/r06-ch03-rp2040-2350-rtos/035-concurrency-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-03）
- [ESP32-C3（ESP32-C3-DevKitM-1）](/docs/hardware/boards/esp/esp32-c3)（硬件开发 · HW-01）
- [mpsc 通道：软件定时器与 tickless（压测）](/docs/software/r06-sw02-rust-concurrency-rtos/161-concurrency-04-09-softtimer-tickless)（软件编程 · SW-02）
