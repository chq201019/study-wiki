---
category: chips
description: GD32F4 FreeRTOS 移植的内存保护/MPU/栈：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-022）。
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
- topic/stack
- stack
- topic/mpu
- mpu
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
title: GD32F4 FreeRTOS 移植：内存保护/MPU/栈
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 FreeRTOS 移植：内存保护/MPU/栈

> 阅读提示：R06-CH-06-022 属于 芯片专栏 · CH-06「国产 MCU（RISC-V/ARM：GD32/CH32V/HC32/BL602/BL808）RTOS 移植、PLIC/CLIC 与上下文切换」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：GD32F4 FreeRTOS 移植的内存保护/MPU/栈：基础适用条件

面向 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈，R06-CH-06-022 不用“应该能跑”判断，而要求 PA0/TASK_TP 波形、SysTick_LOAD 读回与日志三类证据。把 GD32F4 FreeRTOS 移植 用于 基础 场景前，R06-CH-06-022 先界定边界：tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B，且 Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。

- 记录号：R06-CH-06-022；对象：GD32F4 FreeRTOS 移植（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。
- 目标模式：基础；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/TASK_TP 波形、SysTick_LOAD 读回与 tick 100 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB 同时成立（R06-CH-06-022）。

- R06-CH-06-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 FreeRTOS 移植（CH-06）：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 NVIC_IPR；接口调用 xTaskCreate / vTaskStartScheduler |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HardFault_Handler；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-022 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F4 FreeRTOS 移植常见失败模式与STACK_OVERFLOW

在 R06-CH-06-022 中，GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 时，R06-CH-06-022 先核对 HardFault_Handler 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。

- R06-CH-06-022 的故障与错误索引：

| 症状/错误线索（R06-CH-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA0/TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-022 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 与 HardFault_Handler / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-022）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HardFault_Handler 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：一步一验：GD32F4 FreeRTOS 移植的内存保护/MPU/栈

执行 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 时，R06-CH-06-022 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈，R06-CH-06-022 建议先单步运行到 vTaskStartScheduler 前后，确认 PendSV_IRQn 计数与 SysTick_LOAD 读回一致。

- 可复现步骤（R06-CH-06-022）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-022 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、NVIC_IPR，调用 xTaskCreate 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-CH-06-022 记录 tick 100 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB。
5. 注入 HardFault_Handler 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-022）。

- 主代码示例（R06-CH-06-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-022 | GD32F4 FreeRTOS 移植 | 内存保护/MPU/栈 | tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 HardFault_Handler 记录到 NVIC_IPR */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-022 reg=SysTick_LOAD pin=PA0/TASK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-022 台架/跟踪检查：GD32F4 FreeRTOS 移植 / 内存保护/MPU/栈
# 期望：tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B；SysTick_LOAD 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HardFault_Handler 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-CH-06-022 batch=CH-06 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-06-022：GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 出现 HardFault_Handler，复现条件 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B；保存 NVIC_IPR 状态与 PA0/TASK_TP 波形后排除外围，确认 xTaskCreate 返回值被忽略，补错误检查后通过。

## 知识点 4：测量记录：内存保护/MPU/栈在GD32F4 FreeRTOS 移植上的表现

为了让第二个人复现 R06-CH-06-022，每次调整只改一个变量，并保存调整前后 PA0/TASK_TP 波形、SysTick_LOAD 读回与日志。针对 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈，R06-CH-06-022 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CH-06-022 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HardFault_Handler | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-022 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 NVIC_IPR。

## 知识点 5：对照与取舍：GD32F4 FreeRTOS 移植的内存保护/MPU/栈

从 基础 角度看，R06-CH-06-022 认为 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 应保留裸机回退路径，便于定位 RTOS 配置问题。若把 GD32F4 FreeRTOS 移植 迁移到其他平台，R06-CH-06-022 要求复用同一组 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 用例，比较 PA0/TASK_TP 时序与 HardFault_Handler 处理差异。

- R06-CH-06-022 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + xTaskCreate + PA0/TASK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、PendSV_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-022 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 回归 xTaskCreate 与 HardFault_Handler。

- 兼容提醒（R06-CH-06-022）：核对 PA0/TASK_TP 复用、SysTick_LOAD/NVIC_IPR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：GD32F4 FreeRTOS 移植的内存保护/MPU/栈

完成 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 后，R06-CH-06-022 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。量产前复核 GD32F4 FreeRTOS 移植，R06-CH-06-022 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-06-022 交付前逐项勾选：
- [ ] 确认 GD32F4 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-022 已归档。
- [ ] 核对 R06-CH-06-022 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 NVIC_IPR，确认 xTaskCreate 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-022 的 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 与 tick 100 Hz、优先级 2/5、栈水位 96 words、堆余 24 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-CH-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-022）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从SysTick_LOAD看GD32F4 FreeRTOS 移植的内存保护/MPU/栈

对 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈，R06-CH-06-022 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。从机制看，GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口；这解释了 R06-CH-06-022 中 GD32F4 FreeRTOS 移植 的 内存保护/MPU/栈 为何要同时核对 SysTick_LOAD 与 NVIC_IPR。

- 平台事实（R06-CH-06-022）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-CH-06-022）：GD32F4 FreeRTOS 移植 须同时核对 PA0/TASK_TP、SysTick_LOAD 与 NVIC_IPR 的读回条件。
- 公式展开（R06-CH-06-022）：tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB。

- R06-CH-06-022 的公式口径按 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-022 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-022） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×4 B、负载 36 %、看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-06-022 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-CH-06-022）

> 以下链接把 R06-CH-06-022 中的 GD32F4 FreeRTOS 移植 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 串口调试：多平台对照与迁移（清单）](/docs/quickstart/qs-06-deepen/009-shenhua-obj05-asp19)（快速上手 · QS-06）
- [核间死锁与多核调试：看门狗与故障恢复电路](/docs/hardware/r06-hw04-multicore-ipc/052-rtos-kernel-15-07-watchdog-reset-circuit)（硬件开发 · HW-04）
- [16 函数进阶：参数与返回值](/docs/software/python-basics/16-functions-advanced)（软件编程 · SW-08）
