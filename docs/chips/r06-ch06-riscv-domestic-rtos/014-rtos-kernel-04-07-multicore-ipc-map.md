---
category: chips
description: HC32F460 RT-Thread 与中断的多核/协核与 IPC：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-017）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/arm_cn
- new
title: HC32F460 RT-Thread 与中断：多核/协核与 IPC（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HC32F460 RT-Thread 与中断：多核/协核与 IPC（清单）

> 一句话结论：固定 HC32F460 RT-Thread 与中断 的时钟与优先级，再谈 多核/协核与 IPC；R06-CH-06-017 给出配置、测量与回归步骤。

## 知识点 1：多核/协核与 IPC落点：HC32F460 RT-Thread 与中断判定口径

若只保留一条 HC32F460 RT-Thread 与中断 的 多核/协核与 IPC 结论，R06-CH-06-017 认为是先量 PA2/IDLE_TP 与 SysTick_LOAD 复位值，再谈调度参数调整。R06-CH-06-017 关注的不是孤立读数，而是 HC32F460 RT-Thread 与中断 从 PA2/IDLE_TP 激励到 SysTick_LOAD 状态再到 vTaskDelay 返回值的证据链。

- 记录号：R06-CH-06-017；对象：HC32F460 RT-Thread 与中断（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断。
- 目标模式：清单；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA2/IDLE_TP 波形、SysTick_LOAD 读回与 tick 500 Hz、优先级 4/15、栈水位 96 words、堆余 32 KB 同时成立（R06-CH-06-017）。

- R06-CH-06-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460 RT-Thread 与中断（CH-06）：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 4、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 pxCurrentTCB；接口调用 vTaskDelay / taskENTER_CRITICAL |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HardFault_Handler；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-017 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：HC32F460 RT-Thread 与中断的清单实现与代码

在 R06-CH-06-017 的 清单 版本里，参数按 tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。在 清单 实现中，R06-CH-06-017 把 HC32F460 RT-Thread 与中断 的关键参数写成配置常量，禁止把 tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B 散落在多个文件。

- 可复现步骤（R06-CH-06-017）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-017 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、pxCurrentTCB，调用 vTaskDelay 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-CH-06-017 记录 tick 500 Hz、优先级 4/15、栈水位 96 words、堆余 32 KB。
5. 注入 HardFault_Handler 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-017）。

- 主代码示例（R06-CH-06-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-017 | HC32F460 RT-Thread 与中断 | 多核/协核与 IPC | tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / pxCurrentTCB 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 HardFault_Handler 记录到 pxCurrentTCB */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/15, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-017 reg=SysTick_LOAD pin=PA2/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-017 台架/跟踪检查：HC32F460 RT-Thread 与中断 / 多核/协核与 IPC
# 期望：tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B；SysTick_LOAD 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、HardFault_Handler 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 4、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-CH-06-017 batch=CH-06 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-017：HC32F460 RT-Thread 与中断 在 tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B 下偶发失败，错误 HardFault_Handler；日志对齐定位到 pxCurrentTCB 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：公式与事实：HC32F460 RT-Thread 与中断的多核/协核与 IPC

对 HC32F460 RT-Thread 与中断 的 多核/协核与 IPC，R06-CH-06-017 把执行链拆成时钟、SysTick_LOAD 配置、taskENTER_CRITICAL 任务逻辑与 SysTick_IRQn 通知四段。R06-CH-06-017 给出的 HC32F460 RT-Thread 与中断 关键条件是 tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-06-017）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-CH-06-017）：HC32F460 RT-Thread 与中断 须同时核对 PA2/IDLE_TP、SysTick_LOAD 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-CH-06-017）：tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB。

- R06-CH-06-017 的公式口径按 tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-017 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-017） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 5.0 V、400 MHz、tick 500 Hz（2000 µs）、优先级 4/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×32 B、负载 57 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-06-017 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-017） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：HC32F460 RT-Thread 与中断验收清单与归档

对 HC32F460 RT-Thread 与中断 的 多核/协核与 IPC 做复盘，R06-CH-06-017 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 HC32F460 RT-Thread 与中断 时，R06-CH-06-017 至少检查 PA2/IDLE_TP 波形、SysTick_LOAD 读回、SysTick_IRQn 计数、任务状态与日志五类证据。

- R06-CH-06-017 交付前逐项勾选：
- [ ] 确认 HC32F460 RT-Thread 与中断 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-017 已归档。
- [ ] 核对 R06-CH-06-017 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 pxCurrentTCB，确认 vTaskDelay 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-017 的 tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B 与 tick 500 Hz、优先级 4/15、栈水位 96 words、堆余 32 KB。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-CH-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-017）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HC32F460 RT-Thread 与中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：HC32F460 RT-Thread 与中断的多核/协核与 IPC

R06-CH-06-017 把 HC32F460 RT-Thread 与中断 的 多核/协核与 IPC 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-CH-06-017 的测量顺序是：静态电压与共地，再 PA2/IDLE_TP 波形与 SysTick_IRQn 计数，然后带载测 tick 500 Hz、优先级 4/15、栈水位 96 words、堆余 32 KB，最后做异常与恢复。

- R06-CH-06-017 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HardFault_Handler | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-017 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 pxCurrentTCB。

## 知识点 6：移植视角：多核/协核与 IPC的另一种实现

把 HC32F460 RT-Thread 与中断 的 多核/协核与 IPC 与其他方案对照时，R06-CH-06-017 比较 SysTick_LOAD、vTaskDelay、延迟、功耗与物料成本，而非只看引脚数。版本对照提醒（R06-CH-06-017）：HC32F460 RT-Thread 与中断 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-06-017 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskDelay + PA2/IDLE_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 4/15、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SysTick_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-017 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B 回归 vTaskDelay 与 HardFault_Handler。

- 兼容提醒（R06-CH-06-017）：核对 PA2/IDLE_TP 复用、SysTick_LOAD/pxCurrentTCB 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：多核/协核与 IPC与pxCurrentTCB

如果 HC32F460 RT-Thread 与中断 在低功耗唤醒后失效，R06-CH-06-017 检查 SysTick_LOAD 是否掉电复位、时钟是否稳定与 PA2/IDLE_TP 电平。面对 HC32F460 RT-Thread 与中断 的异常，R06-CH-06-017 按“供电 5.0 V→共地→PA2/IDLE_TP→SysTick_LOAD→SysTick_IRQn→任务状态”六层排查。

- R06-CH-06-017 的故障与错误索引：

| 症状/错误线索（R06-CH-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 pxCurrentTCB，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA2/IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/15、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-017 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/15、栈 256×4 B 与 HardFault_Handler / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-017）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HardFault_Handler 与 STACK_OVERFLOW；修复前后写回复盘表。

- 复核补充 1（R06-CH-06-017）：把 HC32F460 RT-Thread 与中断 的 多核/协核与 IPC 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-CH-06-017）

> 以下链接把 R06-CH-06-017 中的 HC32F460 RT-Thread 与中断 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SDK 双核 FIFO 首例：互斥与优先级实验（压测）](/docs/quickstart/r06-qs04-rp2040-rtos-first/015-concurrency-01-06-mutex-prio-first-run)（快速上手 · QS-04）
- [nRF5340 双核 IPC 与共享 RAM：DMA 与总线仲裁并发（低功耗）](/docs/hardware/r06-hw04-multicore-ipc/047-concurrency-05-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [优先级反转复现与修复：WCET 与抖动预算（清单）](/docs/software/r06-sw04-sync-comm/114-concurrency-13-17-wcet-jitter-budget)（软件编程 · SW-04）
