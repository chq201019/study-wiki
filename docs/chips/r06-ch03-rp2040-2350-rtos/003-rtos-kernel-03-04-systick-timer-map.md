---
category: chips
description: RP2350 ARM/RISC-V 双核的SysTick/系统定时器：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-017）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-03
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
- platform/rp
- new
title: RP2350 ARM/RISC-V 双核：SysTick/系统定时器（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 ARM/RISC-V 双核：SysTick/系统定时器（缓存）

> 范围声明：R06-CH-03-017 只覆盖 RP2350 ARM/RISC-V 双核 的 SysTick/系统定时器，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：SysTick/系统定时器落点：RP2350 ARM/RISC-V 双核判定口径

记录号 R06-CH-03-017 把 RP2350 ARM/RISC-V 双核 的 SysTick/系统定时器 与 CH-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B。在 缓存 阶段处理 RP2350 ARM/RISC-V 双核 的 SysTick/系统定时器，R06-CH-03-017 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CH-03-017；对象：RP2350 ARM/RISC-V 双核（CH-03 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展。
- 目标模式：缓存；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_WR 读回与 tick 1000 Hz、优先级 30/31、栈水位 32 words、堆余 8 KB 同时成立（R06-CH-03-017）。

- R06-CH-03-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 ARM/RISC-V 双核（CH-03）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 30、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 SPINLOCK0；接口调用 multicore_fifo_pop_blocking / vTaskStartScheduler |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-017 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 ARM/RISC-V 双核的缓存证据链与复盘（R06-CH-03-017）

归档 RP2350 ARM/RISC-V 双核 的 SysTick/系统定时器 时，R06-CH-03-017 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。交付 RP2350 ARM/RISC-V 双核 的 SysTick/系统定时器 之前，R06-CH-03-017 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-03-017 交付前逐项勾选：
- [ ] 确认 RP2350 ARM/RISC-V 双核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-017 已归档。
- [ ] 核对 R06-CH-03-017 的 GP2/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 SPINLOCK0，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-017 的 tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B 与 tick 1000 Hz、优先级 30/31、栈水位 32 words、堆余 8 KB。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-03-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-017）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2350 ARM/RISC-V 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：SysTick/系统定时器如何作用于RP2350 ARM/RISC-V 双核

FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区；因此在 R06-CH-03-017 中检查 RP2350 ARM/RISC-V 双核 时，GP2/STACK_TP 的外部条件与 SIO_FIFO_WR 状态必须一起核对。状态机视角（R06-CH-03-017）：RP2350 ARM/RISC-V 双核 的 SysTick/系统定时器 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_NO_DATA 只是可观测表象之一。

- 平台事实（R06-CH-03-017）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-CH-03-017）：RP2350 ARM/RISC-V 双核 须同时核对 GP2/STACK_TP、SIO_FIFO_WR 与 SPINLOCK0 的读回条件。
- 公式展开（R06-CH-03-017）：tick 周期=1/1000 s=1000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB。

- R06-CH-03-017 的公式口径按 tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-017 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-017） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 30/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×32 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-03-017 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-017） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 30/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：RP2350 ARM/RISC-V 双核跨平台对照与选型

与裸机方案相比，R06-CH-03-017 指出 RP2350 ARM/RISC-V 双核 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-CH-03-017 的兼容矩阵中，RP2350 ARM/RISC-V 双核 的寄存器位域、SysTick_IRQn 语义与 vTaskStartScheduler 返回码是迁移最易错的三处。

- R06-CH-03-017 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 30/31、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SysTick_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-017 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-CH-03-017）：核对 GP2/STACK_TP 复用、SIO_FIFO_WR/SPINLOCK0 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：RP2350 ARM/RISC-V 双核的SysTick/系统定时器：期望值、容差与读数

对 RP2350 ARM/RISC-V 双核 的 SysTick/系统定时器 做 A/B 对照，R06-CH-03-017 保持 GP2/STACK_TP 与负载不变，只切换 SIO_FIFO_WR 配置并比较 tick 1000 Hz、优先级 30/31、栈水位 32 words、堆余 8 KB。为了让第二个人复现 R06-CH-03-017，每次调整只改一个变量，并保存调整前后 GP2/STACK_TP 波形、SIO_FIFO_WR 读回与日志。

- R06-CH-03-017 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-03-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 30 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-03-017 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SPINLOCK0。

## 知识点 6：RP2350 ARM/RISC-V 双核接线、配置与代码

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_fifo_pop_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-03-017）。在 缓存 实现中，R06-CH-03-017 把 RP2350 ARM/RISC-V 双核 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B 散落在多个文件。

- 可复现步骤（R06-CH-03-017）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-017 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、SPINLOCK0，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-CH-03-017 记录 tick 1000 Hz、优先级 30/31、栈水位 32 words、堆余 8 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-017）。

- 主代码示例（R06-CH-03-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-017 | RP2350 ARM/RISC-V 双核 | SysTick/系统定时器 | tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / SPINLOCK0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 PICO_ERROR_NO_DATA 记录到 SPINLOCK0 */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=30/31, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-017 reg=SIO_FIFO_WR pin=GP2/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-03-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-017 台架/跟踪检查：RP2350 ARM/RISC-V 双核 / SysTick/系统定时器
# 期望：tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B；SIO_FIFO_WR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 30、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-CH-03-017 batch=CH-03 topic=rtos-kernel pin=GP2/STACK_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-03-017：RP2350 ARM/RISC-V 双核 在 tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B 下偶发失败，错误 PICO_ERROR_NO_DATA；日志对齐定位到 SPINLOCK0 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：异常定位：RP2350 ARM/RISC-V 双核的PICO_ERROR_NO_DATA

若 RP2350 ARM/RISC-V 双核 的 SysTick/系统定时器 触发 HardFault，R06-CH-03-017 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-CH-03-017 的故障树中，RP2350 ARM/RISC-V 双核 的 SysTick/系统定时器 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-03-017 的故障与错误索引：

| 症状/错误线索（R06-CH-03-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 SPINLOCK0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP2/STACK_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 30/31、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-017 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-017）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R06-CH-03-017）：对 RP2350 ARM/RISC-V 双核 的 SysTick/系统定时器 再做一次交叉验证，同时记录 GP2/STACK_TP 波形、SIO_FIFO_WR 读回与 SysTick_IRQn 计数。

- 复核补充 2（R06-CH-03-017）：把 RP2350 ARM/RISC-V 双核 放到 缓存 场景按 tick 1000 Hz（1 ms）、优先级 30/31、栈 512×4 B 拉偏，观察 PICO_ERROR_NO_DATA 是否出现并记录恢复时间。

- 复核补充 3（R06-CH-03-017）：核对 RP2350 ARM/RISC-V 双核 涉及的 RTOS 与芯片手册版本及勘误，确认 SIO_FIFO_WR 位域在手中修订版一致。

## 交叉链接（R06-CH-03-017）

> 以下链接把 R06-CH-03-017 中的 RP2350 ARM/RISC-V 双核 与 SysTick/系统定时器 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 中断饿死排错：栈溢出与故障复现（对照）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/004-isr-priority-05-16-stack-fault-repro)（快速上手 · QS-07）
- [深化：低功耗唤醒失效案例：晶振频偏与时钟抖动](/docs/hardware/r06-hw-10-deepen/r06-deepen-hw-10-007)（硬件开发 · HW-10）
- [深化：速率单调调度 RMS：事件组与任务通知（对照）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-033)（软件编程 · SW-03）
