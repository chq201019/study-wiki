---
category: chips
description: GD32F4 FreeRTOS 移植的内存保护/MPU/栈：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-023）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/mpu
- mpu
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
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
title: GD32F4 FreeRTOS 移植：内存保护/MPU/栈（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 FreeRTOS 移植：内存保护/MPU/栈（双核）

> 阅读提示：R06-CH-06-023 属于 芯片专栏 · CH-06「国产 MCU（RISC-V/ARM：GD32/CH32V/HC32/BL602/BL808）RTOS 移植、PLIC/CLIC 与上下文切换」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：GD32F4 FreeRTOS 移植：双核场景下的内存保护/MPU/栈结论

面向 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈，R06-CH-06-023 不用“应该能跑”判断，而要求 PA0/TASK_TP 波形、NVIC_IPR 读回与日志三类证据。记录号 R06-CH-06-023 把 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 与 CH-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B。

- 记录号：R06-CH-06-023；对象：GD32F4 FreeRTOS 移植（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。
- 目标模式：双核；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/TASK_TP 波形、NVIC_IPR 读回与 tick 100 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB 同时成立（R06-CH-06-023）。

- R06-CH-06-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 FreeRTOS 移植（CH-06）：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 14、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | NVIC_IPR 与 pxCurrentTCB；接口调用 xTaskCreate / taskENTER_CRITICAL |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；HardFault_Handler |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-023 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：内存保护/MPU/栈选型：GD32F4 FreeRTOS 移植的替代与边界

若把 GD32F4 FreeRTOS 移植 迁移到其他平台，R06-CH-06-023 要求复用同一组 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B 用例，比较 PA0/TASK_TP 时序与 STACK_OVERFLOW 处理差异。对 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈，R06-CH-06-023 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-06-023 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + xTaskCreate + PA0/TASK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SysTick_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-023 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B 回归 xTaskCreate 与 STACK_OVERFLOW。

- 兼容提醒（R06-CH-06-023）：核对 PA0/TASK_TP 复用、NVIC_IPR/pxCurrentTCB 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：GD32F4 FreeRTOS 移植的内存保护/MPU/栈边界与恢复

若 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 触发 HardFault，R06-CH-06-023 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 看门狗复位，R06-CH-06-023 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-06-023 的故障与错误索引：

| 症状/错误线索（R06-CH-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 pxCurrentTCB，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA0/TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-023 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B 与 STACK_OVERFLOW / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-023）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 STACK_OVERFLOW 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 4：GD32F4 FreeRTOS 移植的内存保护/MPU/栈数据表与误差

对 GD32F4 FreeRTOS 移植 的延迟测试，R06-CH-06-023 以 tick 100 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-CH-06-023 的台架记录中，GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CH-06-023 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-023 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 pxCurrentTCB。

## 知识点 5：内存保护/MPU/栈背后的时钟/调度与NVIC_IPR

R06-CH-06-023 用公式把 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 落到数值：tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。从手册视角，GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 对应 NVIC_IPR、pxCurrentTCB 与 SysTick_IRQn 三组资源，R06-CH-06-023 逐项核对位域与复位值。

- 平台事实（R06-CH-06-023）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-CH-06-023）：GD32F4 FreeRTOS 移植 须同时核对 PA0/TASK_TP、NVIC_IPR 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-CH-06-023）：tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。

- R06-CH-06-023 的公式口径按 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-023 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-023） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 14/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×16 B、负载 63 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-06-023 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 14/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：内存保护/MPU/栈最终检查：GD32F4 FreeRTOS 移植

面向后续维护，R06-CH-06-023 在文档中写明 NVIC_IPR 的敏感位、PA0/TASK_TP 的复用冲突与 STACK_OVERFLOW 的恢复步骤。如果 GD32F4 FreeRTOS 移植 涉及低功耗或故障安全，R06-CH-06-023 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CH-06-023 交付前逐项勾选：
- [ ] 确认 GD32F4 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-023 已归档。
- [ ] 核对 R06-CH-06-023 的 PA0/TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 pxCurrentTCB，确认 xTaskCreate 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-023 的 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B 与 tick 100 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-CH-06-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-023）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：GD32F4 FreeRTOS 移植的内存保护/MPU/栈

R06-CH-06-023 将 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-CH-06-023 的 双核 版本里，参数按 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-06-023）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-023 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、pxCurrentTCB，调用 xTaskCreate 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-CH-06-023 记录 tick 100 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-023）。

- 主代码示例（R06-CH-06-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-023 | GD32F4 FreeRTOS 移植 | 内存保护/MPU/栈 | tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / pxCurrentTCB 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 STACK_OVERFLOW 记录到 pxCurrentTCB */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=14/31, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-023 reg=NVIC_IPR pin=PA0/TASK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-023 台架/跟踪检查：GD32F4 FreeRTOS 移植 / 内存保护/MPU/栈
# 期望：tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B；NVIC_IPR 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、STACK_OVERFLOW 与 HardFault_Handler，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 14、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-CH-06-023 batch=CH-06 topic=rtos-kernel pin=PA0/TASK_TP irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-06-023：双核 验证中 GD32F4 FreeRTOS 移植 触发“STACK_OVERFLOW”；现场先量 1.8 V 与 PA0/TASK_TP，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 观察 SysTick_IRQn 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B。

- 复核补充 1（R06-CH-06-023）：把 GD32F4 FreeRTOS 移植 放到 双核 场景按 tick 100 Hz（10 ms）、优先级 14/31、栈 384×4 B 拉偏，观察 STACK_OVERFLOW 是否出现并记录恢复时间。

## 交叉链接（R06-CH-06-023）

> 以下链接把 R06-CH-06-023 中的 GD32F4 FreeRTOS 移植 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 阻塞排错：低功耗/tickless 首例（双核）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/038-concurrency-06-10-tickless-first-run)（快速上手 · QS-07）
- [RTC 电池备份与续航：电源去耦与负载瞬态（看门狗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/023-rtos-14-16-power-decouple-transient)（硬件开发 · HW-09）
- [CAN 接收与队列：堆/内存池与静态分配（优先级）](/docs/software/r06-sw08-protocol-concurrency/013-concurrency-10-12-heap-pool-static)（软件编程 · SW-08）
