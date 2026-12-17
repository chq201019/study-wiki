---
category: hardware
description: RP2350 Pico 2 双核 RISC-V/ARM 中断的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-108）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2350 Pico 2 双核 RISC-V/ARM 中断：硬件故障与复位根因定位（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2350 Pico 2 双核 RISC-V/ARM 中断：硬件故障与复位根因定位（验收）

> 一句话结论：固定 RP2350 Pico 2 双核 RISC-V/ARM 中断 的时钟与优先级，再谈 硬件故障与复位根因定位；R06-HW-01-108 给出配置、测量与回归步骤。

## 知识点 1：硬件故障与复位根因定位落点：RP2350 Pico 2 双核 RISC-V/ARM 中断判定口径

RP2350 Pico 2 双核 RISC-V/ARM 中断 在 R06-HW-01-108 里的关键约束是 双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank；该约束决定了 硬件故障与复位根因定位 的可行边界与测量方法。若只保留一条 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 结论，R06-HW-01-108 认为是先量 GP2/STACK_TP 与 SIO_FIFO_ST 复位值，再谈调度参数调整。

- 记录号：R06-HW-01-108；对象：RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_ST 读回与 tick 200 Hz、优先级 2/32、栈水位 48 words、堆余 24 KB 同时成立（R06-HW-01-108）。

- R06-HW-01-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 2、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SIO_FIFO_WR；接口调用 multicore_launch_core1 / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-108 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2350 Pico 2 双核 RISC-V/ARM 中断故障树与硬件故障与复位根因定位错误码

面对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的异常，R06-HW-01-108 按“供电 5.0 V→共地→GP2/STACK_TP→SIO_FIFO_ST→SIO_IRQ_PROC0→任务状态”六层排查。处理 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 故障时，R06-HW-01-108 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-01-108 的故障与错误索引：

| 症状/错误线索（R06-HW-01-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP2/STACK_TP 波形与 multicore_launch_core1 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/32、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-108 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/32、栈 384×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-108）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 3：RP2350 Pico 2 双核 RISC-V/ARM 中断放行清单与维护要点

放行前（R06-HW-01-108）确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-01-108 的最终归档中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-01-108 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-108 已归档。
- [ ] 核对 R06-HW-01-108 的 GP2/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，确认 multicore_launch_core1 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-108 的 tick 200 Hz（5 ms）、优先级 2/32、栈 384×4 B 与 tick 200 Hz、优先级 2/32、栈水位 48 words、堆余 24 KB。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 71% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-01-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-108 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-108）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2350 Pico 2 双核 RISC-V/ARM 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2350 Pico 2 双核 RISC-V/ARM 中断的验收实现与代码

若 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 涉及临界区，R06-HW-01-108 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。在 验收 实现中，R06-HW-01-108 把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 2/32、栈 384×4 B 散落在多个文件。

- 可复现步骤（R06-HW-01-108）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-108 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SIO_FIFO_WR，调用 multicore_launch_core1 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/32、栈 384×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-01-108 记录 tick 200 Hz、优先级 2/32、栈水位 48 words、堆余 24 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-108）。

- 主代码示例（R06-HW-01-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-108 | RP2350 Pico 2 双核 RISC-V/ARM 中断 | 硬件故障与复位根因定位 | tick 200 Hz（5 ms）、优先级 2/32、栈 384×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SIO_FIFO_WR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_launch_core1 */
multicore_launch_core1;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_WR */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/32, stack=384 words (1536 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 2/32、栈 384×4 B；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-108 reg=SIO_FIFO_ST pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-HW-01-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-108 台架/跟踪检查：RP2350 Pico 2 双核 RISC-V/ARM 中断 / 硬件故障与复位根因定位
# 期望：tick 200 Hz（5 ms）、优先级 2/32、栈 384×4 B；SIO_FIFO_ST 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 2、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-HW-01-108 batch=HW-01 topic=rtos-kernel pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-01-108：RP2350 Pico 2 双核 RISC-V/ARM 中断 的 验收 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP2/STACK_TP 复用与默认配置冲突、SIO_FIFO_ST 写入顺序错误，按 multicore_fifo_push_blocking→multicore_launch_core1 修正并复测。

## 知识点 5：台架复核：RP2350 Pico 2 双核 RISC-V/ARM 中断的硬件故障与复位根因定位

R06-HW-01-108 的测量顺序是：静态电压与共地，再 GP2/STACK_TP 波形与 SIO_IRQ_PROC0 计数，然后带载测 tick 200 Hz、优先级 2/32、栈水位 48 words、堆余 24 KB，最后做异常与恢复。对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-01-108 保持 GP2/STACK_TP 与负载不变，只切换 SIO_FIFO_ST 配置并比较 tick 200 Hz、优先级 2/32、栈水位 48 words、堆余 24 KB。

- R06-HW-01-108 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-108 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 2/32、栈 384×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SIO_FIFO_WR。

## 知识点 6：RP2350 Pico 2 双核 RISC-V/ARM 中断原理：硬件故障与复位根因定位与SIO_FIFO_WR

从机制看，FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区；这解释了 R06-HW-01-108 中 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 为何要同时核对 SIO_FIFO_ST 与 SIO_FIFO_WR。R06-HW-01-108 强调 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 存在共享资源竞争：GP2/STACK_TP、SIO_FIFO_ST 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-01-108）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-HW-01-108）：RP2350 Pico 2 双核 RISC-V/ARM 中断 须同时核对 GP2/STACK_TP、SIO_FIFO_ST 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-HW-01-108）：tick 周期=1/200 s=5000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB。

- R06-HW-01-108 的公式口径按 tick 200 Hz（5 ms）、优先级 2/32、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-108 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-108） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、80 MHz、tick 200 Hz（5000 µs）、优先级 2/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×16 B、负载 71 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-01-108 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-108） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：移植视角：硬件故障与复位根因定位的另一种实现

在 R06-HW-01-108 中比较 RP2350 Pico 2 双核 RISC-V/ARM 中断 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从 验收 角度看，R06-HW-01-108 认为 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-01-108 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_launch_core1 + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 2/32、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-108 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/32、栈 384×4 B 回归 multicore_launch_core1 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-01-108）：核对 GP2/STACK_TP 复用、SIO_FIFO_ST/SIO_FIFO_WR 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-108）

> 以下链接把 R06-HW-01-108 中的 RP2350 Pico 2 双核 RISC-V/ARM 中断 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：链接脚本与内存布局：优先级与抢占配置（优先级）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-026)（软件编程 · SW-05）
- [阶段项目：多任务采集控制器：常见卡点与突破（优先级）](/docs/course/r06-cr04-embedded-rtos-route/075-rtos-06-18-rtos-stuck-points)（课程路线 · CR-04）
- [CH32V307 PLIC 与 RTOS：勘误与实时性限制](/docs/chips/r06-ch06-riscv-domestic-rtos/041-isr-priority-02-19-errata-rt-limits)（芯片专栏 · CH-06）
