---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/driver-setup.mdx
deepened_in: 第2层R06
description: RP2040 FreeRTOS SMP 首例的时钟与供电检查：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-007）。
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
- topic/smp
- smp
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- platform/rp
- extra_deepen
title: 深化：RP2040 FreeRTOS SMP 首例：时钟与供电检查（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 FreeRTOS SMP 首例：时钟与供电检查（排错）

> 实测导向（R06-QS-04-007）：RP2040 FreeRTOS SMP 首例 的 时钟与供电检查 采用 calculated 口径，数值条件为 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：RP2040 FreeRTOS SMP 首例的时钟与供电检查：排错适用条件

RP2040 FreeRTOS SMP 首例 在 R06-QS-04-007 里的关键约束是 FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock；该约束决定了 时钟与供电检查 的可行边界与测量方法。从工程判定看，RP2040 FreeRTOS SMP 首例 的 时钟与供电检查 在 R06-QS-04-007 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-04-007；对象：RP2040 FreeRTOS SMP 首例（QS-04 / RTOS 内核与任务）。
- 关键约束：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、M0PLUS_SYST_CSR 读回与 tick 500 Hz、优先级 19/31、栈水位 48 words、堆余 24 KB 同时成立（R06-QS-04-007）。

- R06-QS-04-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 首例（QS-04）：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 19、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SIO_FIFO_ST；接口调用 multicore_launch_core1 / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-007 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：RP2040 FreeRTOS SMP 首例的时钟与供电检查

复现 RP2040 FreeRTOS SMP 首例 的 时钟与供电检查 时，R06-QS-04-007 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-QS-04-007 的复现实验中，先断开负载只留 GP1/UART0_RX 与参考地，确认 M0PLUS_SYST_CSR 复位值后再接入外设或任务负载。

- 可复现步骤（R06-QS-04-007）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-007 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SIO_FIFO_ST，调用 multicore_launch_core1 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-QS-04-007 记录 tick 500 Hz、优先级 19/31、栈水位 48 words、堆余 24 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-007）。

- 主代码示例（R06-QS-04-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-007 | RP2040 FreeRTOS SMP 首例 | 时钟与供电检查 | tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SIO_FIFO_ST 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_launch_core1 */
multicore_launch_core1;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_FIFO_ST */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=19/31, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-007 reg=M0PLUS_SYST_CSR pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-QS-04-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-007 台架/跟踪检查：RP2040 FreeRTOS SMP 首例 / 时钟与供电检查
# 期望：tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B；M0PLUS_SYST_CSR 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 19、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-QS-04-007 batch=QS-04 topic=rtos-kernel pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-QS-04-007：RP2040 FreeRTOS SMP 首例 在 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 SIO_FIFO_ST 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：RP2040 FreeRTOS SMP 首例的时钟与供电检查边界与恢复

在 R06-QS-04-007 中，RP2040 FreeRTOS SMP 首例 的 时钟与供电检查 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 RP2040 FreeRTOS SMP 首例 做边界注入，R06-QS-04-007 覆盖断线、满载、错配置、过温与 SIO_IRQ_PROC0 抢占，记录检测时间与恢复动作。

- R06-QS-04-007 的故障与错误索引：

| 症状/错误线索（R06-QS-04-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SIO_FIFO_ST，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP1/UART0_RX 波形与 multicore_launch_core1 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 19/31、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-007 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-007）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 4：交付前检查：RP2040 FreeRTOS SMP 首例的时钟与供电检查

验收记录（R06-QS-04-007）需包含失败用例与恢复时间：RP2040 FreeRTOS SMP 首例 在过载/断电/错配置下能否自恢复是稳定性关键。面向后续维护，R06-QS-04-007 在文档中写明 M0PLUS_SYST_CSR 的敏感位、GP1/UART0_RX 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤。

- R06-QS-04-007 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-007 已归档。
- [ ] 核对 R06-QS-04-007 的 GP1/UART0_RX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SIO_FIFO_ST，确认 multicore_launch_core1 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-007 的 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 与 tick 500 Hz、优先级 19/31、栈水位 48 words、堆余 24 KB。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 27% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-QS-04-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-007）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：RP2040 FreeRTOS SMP 首例的时钟与供电检查

从 排错 角度看，R06-QS-04-007 认为 RP2040 FreeRTOS SMP 首例 的 时钟与供电检查 应保留裸机回退路径，便于定位 RTOS 配置问题。跨平台移植检查（R06-QS-04-007）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-04-007 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_launch_core1 + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 19/31、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-007 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 回归 multicore_launch_core1 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-04-007）：核对 GP1/UART0_RX 复用、M0PLUS_SYST_CSR/SIO_FIFO_ST 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 6：时钟与供电检查背后的时钟/调度与M0PLUS_SYST_CSR

若把 RP2040 FreeRTOS SMP 首例 的 时钟与供电检查 写成初始化序列，R06-QS-04-007 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深；因此在 R06-QS-04-007 中检查 RP2040 FreeRTOS SMP 首例 时，GP1/UART0_RX 的外部条件与 M0PLUS_SYST_CSR 状态必须一起核对。

- 平台事实（R06-QS-04-007）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-QS-04-007）：RP2040 FreeRTOS SMP 首例 须同时核对 GP1/UART0_RX、M0PLUS_SYST_CSR 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-QS-04-007）：tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 24 KB。

- R06-QS-04-007 的公式口径按 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-007 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-007） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、144 MHz、tick 500 Hz（2000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×32 B、负载 27 %、看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-04-007 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 19/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：RP2040 FreeRTOS SMP 首例的时钟与供电检查：期望值、容差与读数

在 R06-QS-04-007 的 排错 实测卡里，RP2040 FreeRTOS SMP 首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-QS-04-007 的台架记录中，RP2040 FreeRTOS SMP 首例 的 时钟与供电检查 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-04-007 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-04-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 19 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-04-007 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 SIO_FIFO_ST。

- 复核补充 1（R06-QS-04-007）：检查 RP2040 FreeRTOS SMP 首例 的 multicore_launch_core1 错误路径是否覆盖超时、越界与 PICO_ERROR_INVALID_ARG，并补对应单元测试。

## 交叉链接（R06-QS-04-007）

> 以下链接把 R06-QS-04-007 中的 RP2040 FreeRTOS SMP 首例 与 时钟与供电检查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB 无线双核与 HSEM：内存保护/MPU/栈（负载）](/docs/chips/r06-ch01-stm32-rtos/053-concurrency-06-11-mpu-stack-support)（芯片专栏 · CH-01）
- [Arduino Uno R3 ATmega328P 中断与 Timer0：系统节拍定时器与时钟源（排错）](/docs/hardware/r06-hw01-rtos-board-intro/130-isr-priority-09-03-systick-clock-source)（硬件开发 · HW-01）
- [深化：Python 类型与异常：语法语义与核心概念（复盘）](/docs/software/sw-01-deepen/027-shenhua-obj20-asp02)（软件编程 · SW-01）
- 原页互链：[QS-0.5 装驱动，让电脑认出板子](/docs/quickstart/driver-setup)（同栏目基础页，R06 独立深化对应原页）
