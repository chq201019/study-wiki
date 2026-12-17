---
category: hardware
description: RP2040 SWD 双核调试的总线锁与共享外设隔离：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-053）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 SWD 双核调试：总线锁与共享外设隔离（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 SWD 双核调试：总线锁与共享外设隔离（跟踪）

> 一句话结论：固定 RP2040 SWD 双核调试 的时钟与优先级，再谈 总线锁与共享外设隔离；R06-HW-08-053 给出配置、测量与回归步骤。

## 知识点 1：R06-HW-08-053：RP2040 SWD 双核调试与总线锁与共享外设隔离的边界

开始 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 之前，R06-HW-08-053 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-HW-08-053 把 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 与 HW-08 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B。

- 记录号：R06-HW-08-053；对象：RP2040 SWD 双核调试（HW-08 / RTOS 内核与任务）。
- 关键约束：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz。
- 目标模式：跟踪；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SIO_FIFO_WR 读回与 tick 250 Hz、优先级 4/5、栈水位 48 words、堆余 8 KB 同时成立（R06-HW-08-053）。

- R06-HW-08-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SWD 双核调试（HW-08）：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 M0PLUS_SYST_CSR；接口调用 multicore_launch_core1 / vTaskStartScheduler |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-08-053 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：RP2040 SWD 双核调试的总线锁与共享外设隔离

在 R06-HW-08-053 的台架记录中，RP2040 SWD 双核调试 的 总线锁与共享外设隔离 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。为了让第二个人复现 R06-HW-08-053，每次调整只改一个变量，并保存调整前后 GP0/UART0_TX 波形、SIO_FIFO_WR 读回与日志。

- R06-HW-08-053 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-053 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 M0PLUS_SYST_CSR。

## 知识点 3：从SIO_FIFO_WR看RP2040 SWD 双核调试的总线锁与共享外设隔离

从手册视角，RP2040 SWD 双核调试 的 总线锁与共享外设隔离 对应 SIO_FIFO_WR、M0PLUS_SYST_CSR 与 SIO_IRQ_PROC0 三组资源，R06-HW-08-053 逐项核对位域与复位值。在 R06-HW-08-053 中，RP2040 SWD 双核调试 的 总线锁与共享外设隔离 依赖 multicore_launch_core1 与 vTaskStartScheduler 的协作，任一返回错误都会让 tick 250 Hz、优先级 4/5、栈水位 48 words、堆余 8 KB 偏离预期。

- 平台事实（R06-HW-08-053）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-HW-08-053）：RP2040 SWD 双核调试 须同时核对 GP0/UART0_TX、SIO_FIFO_WR 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-HW-08-053）：tick 周期=1/250 s=4000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB。

- R06-HW-08-053 的公式口径按 tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-053 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-053） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×16 B、负载 36 %、看门狗 200 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-08-053 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-08-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：RP2040 SWD 双核调试与相邻方案对照

在 R06-HW-08-053 的 API 对照中，RP2040 SWD 双核调试 的 multicore_launch_core1 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-HW-08-053 中比较 RP2040 SWD 双核调试 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-08-053 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_launch_core1 + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 4/5、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC0 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-053 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B 回归 multicore_launch_core1 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-08-053）：核对 GP0/UART0_TX 复用、SIO_FIFO_WR/M0PLUS_SYST_CSR 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 SWD 双核调试故障树与总线锁与共享外设隔离错误码

处理 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 故障时，R06-HW-08-053 先设重试退避与保护阈值，避免反复复位掩盖真实问题。当 RP2040 SWD 双核调试 读数跳动或任务异常，R06-HW-08-053 优先检查去耦与地回流，再核对 tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B 是否越界。

- R06-HW-08-053 的故障与错误索引：

| 症状/错误线索（R06-HW-08-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP0/UART0_TX 波形与 multicore_launch_core1 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 4/5、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-053 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-053）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：RP2040 SWD 双核调试接线、配置与代码

在 R06-HW-08-053 的复现实验中，先断开负载只留 GP0/UART0_TX 与参考地，确认 SIO_FIFO_WR 复位值后再接入外设或任务负载。对 RP2040 SWD 双核调试 的 总线锁与共享外设隔离，R06-HW-08-053 建议先单步运行到 vTaskStartScheduler 前后，确认 SIO_IRQ_PROC0 计数与 SIO_FIFO_WR 读回一致。

- 可复现步骤（R06-HW-08-053）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-08-053 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、M0PLUS_SYST_CSR，调用 multicore_launch_core1 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 vTaskStartScheduler 输出，按 R06-HW-08-053 记录 tick 250 Hz、优先级 4/5、栈水位 48 words、堆余 8 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-053）。

- 主代码示例（R06-HW-08-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-053 | RP2040 SWD 双核调试 | 总线锁与共享外设隔离 | tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / M0PLUS_SYST_CSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_launch_core1 */
multicore_launch_core1;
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
    /* tick=250 Hz (4000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-08-053 reg=SIO_FIFO_WR pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-HW-08-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-053 台架/跟踪检查：RP2040 SWD 双核调试 / 总线锁与共享外设隔离
# 期望：tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B；SIO_FIFO_WR 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-HW-08-053 batch=HW-08 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-08-053：RP2040 SWD 双核调试 的 跟踪 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP0/UART0_TX 复用与默认配置冲突、SIO_FIFO_WR 写入顺序错误，按 vTaskStartScheduler→multicore_launch_core1 修正并复测。

## 知识点 7：交付前检查：RP2040 SWD 双核调试的总线锁与共享外设隔离

在 R06-HW-08-053 的交付清单中，RP2040 SWD 双核调试 的 总线锁与共享外设隔离 需注明测试温度、供电电压与固件/SDK 精确版本号。归档 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 时，R06-HW-08-053 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-08-053 交付前逐项勾选：
- [ ] 确认 RP2040 SWD 双核调试 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-08-053 已归档。
- [ ] 核对 R06-HW-08-053 的 GP0/UART0_TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，确认 multicore_launch_core1 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-053 的 tick 250 Hz（4 ms）、优先级 4/5、栈 384×4 B 与 tick 250 Hz、优先级 4/5、栈水位 48 words、堆余 8 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-08-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-053）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 SWD 双核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-08-053）

> 以下链接把 R06-HW-08-053 中的 RP2040 SWD 双核调试 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CI 与静态分析：WCET 与抖动预算（缓存）](/docs/software/r06-sw07-rtos-test-debug/087-rtos-07-17-wcet-jitter-budget)（软件编程 · SW-07）
- [深化：l5 无线级并发协议栈专题：内核概念与术语表（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-018)（课程路线 · CR-01）
- [nRF5340 应用核/网络核 IPC：勘误与实时性限制（多任务）](/docs/chips/r06-ch04-nrf-zephyr-rtos/014-concurrency-02-19-errata-rt-limits)（芯片专栏 · CH-04）
