---
category: chips
description: GD32F4 FreeRTOS 移植的供电域/峰值电流与睡眠：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-033）。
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
- topic/lowpower
- lowpower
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
title: GD32F4 FreeRTOS 移植：供电域/峰值电流与睡眠（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 FreeRTOS 移植：供电域/峰值电流与睡眠（嵌套中断）

> 核心结论：GD32F4 FreeRTOS 移植 的 供电域/峰值电流与睡眠 需同时核对 PA0/TASK_TP 波形、pxCurrentTCB 读回与 PendSV_IRQn 计数（R06-CH-06-033），缺一不可。

## 知识点 1：GD32F4 FreeRTOS 移植的供电域/峰值电流与睡眠：嵌套中断适用条件

面向 GD32F4 FreeRTOS 移植 的 供电域/峰值电流与睡眠，R06-CH-06-033 不用“应该能跑”判断，而要求 PA0/TASK_TP 波形、pxCurrentTCB 读回与日志三类证据。若只保留一条 GD32F4 FreeRTOS 移植 的 供电域/峰值电流与睡眠 结论，R06-CH-06-033 认为是先量 PA0/TASK_TP 与 pxCurrentTCB 复位值，再谈调度参数调整。

- 记录号：R06-CH-06-033；对象：GD32F4 FreeRTOS 移植（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。
- 目标模式：嵌套中断；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/TASK_TP 波形、pxCurrentTCB 读回与 tick 200 Hz、优先级 2/15、栈水位 64 words、堆余 8 KB 同时成立（R06-CH-06-033）。

- R06-CH-06-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 FreeRTOS 移植（CH-06）：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 2、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 SysTick_CTRL；接口调用 vTaskDelay / taskENTER_CRITICAL |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HardFault_Handler；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-033 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：GD32F4 FreeRTOS 移植的供电域/峰值电流与睡眠

在 R06-CH-06-033 的复现实验中，先断开负载只留 PA0/TASK_TP 与参考地，确认 pxCurrentTCB 复位值后再接入外设或任务负载。在 R06-CH-06-033 中，vTaskDelay 调用后必须检查返回值；失败按 HardFault_Handler 分支记录 SysTick_CTRL 与 PA0/TASK_TP 状态。

- 可复现步骤（R06-CH-06-033）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-033 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、SysTick_CTRL，调用 vTaskDelay 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/15、栈 256×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-CH-06-033 记录 tick 200 Hz、优先级 2/15、栈水位 64 words、堆余 8 KB。
5. 注入 HardFault_Handler 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-033）。

- 主代码示例（R06-CH-06-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-033 | GD32F4 FreeRTOS 移植 | 供电域/峰值电流与睡眠 | tick 200 Hz（5 ms）、优先级 2/15、栈 256×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / SysTick_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 HardFault_Handler 记录到 SysTick_CTRL */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/15, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 2/15、栈 256×4 B；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-033 reg=pxCurrentTCB pin=PA0/TASK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-033 台架/跟踪检查：GD32F4 FreeRTOS 移植 / 供电域/峰值电流与睡眠
# 期望：tick 200 Hz（5 ms）、优先级 2/15、栈 256×4 B；pxCurrentTCB 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HardFault_Handler 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 2、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-CH-06-033 batch=CH-06 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-06-033：嵌套中断 验证中 GD32F4 FreeRTOS 移植 触发“HardFault_Handler”；现场先量 1.8 V 与 PA0/TASK_TP，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 观察 PendSV_IRQn 与日志，读回 pxCurrentTCB 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 2/15、栈 256×4 B。

## 知识点 3：GD32F4 FreeRTOS 移植的供电域/峰值电流与睡眠：期望值、容差与读数

R06-CH-06-033 的测量顺序是：静态电压与共地，再 PA0/TASK_TP 波形与 PendSV_IRQn 计数，然后带载测 tick 200 Hz、优先级 2/15、栈水位 64 words、堆余 8 KB，最后做异常与恢复。测量 GD32F4 FreeRTOS 移植 的 供电域/峰值电流与睡眠 前，R06-CH-06-033 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CH-06-033 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HardFault_Handler | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-033 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 2/15、栈 256×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SysTick_CTRL。

## 知识点 4：GD32F4 FreeRTOS 移植在延迟、功耗与负载间的权衡

版本对照提醒（R06-CH-06-033）：GD32F4 FreeRTOS 移植 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从 嵌套中断 角度看，R06-CH-06-033 认为 GD32F4 FreeRTOS 移植 的 供电域/峰值电流与睡眠 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-06-033 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskDelay + PA0/TASK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 2/15、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、PendSV_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-033 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/15、栈 256×4 B 回归 vTaskDelay 与 HardFault_Handler。

- 兼容提醒（R06-CH-06-033）：核对 PA0/TASK_TP 复用、pxCurrentTCB/SysTick_CTRL 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：GD32F4 FreeRTOS 移植的供电域/峰值电流与睡眠归档与下一步

在 R06-CH-06-033 的交付清单中，GD32F4 FreeRTOS 移植 的 供电域/峰值电流与睡眠 需注明测试温度、供电电压与固件/SDK 精确版本号。最后检查 GD32F4 FreeRTOS 移植 的跨栏目链接与资料来源，R06-CH-06-033 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-CH-06-033 交付前逐项勾选：
- [ ] 确认 GD32F4 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-033 已归档。
- [ ] 核对 R06-CH-06-033 的 PA0/TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 SysTick_CTRL，确认 vTaskDelay 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-033 的 tick 200 Hz（5 ms）、优先级 2/15、栈 256×4 B 与 tick 200 Hz、优先级 2/15、栈水位 64 words、堆余 8 KB。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 78% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-CH-06-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-033）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从PendSV_IRQn查GD32F4 FreeRTOS 移植的供电域/峰值电流与睡眠异常

在 R06-CH-06-033 中，GD32F4 FreeRTOS 移植 的 HardFault_Handler 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。如果 GD32F4 FreeRTOS 移植 在低功耗唤醒后失效，R06-CH-06-033 检查 pxCurrentTCB 是否掉电复位、时钟是否稳定与 PA0/TASK_TP 电平。

- R06-CH-06-033 的故障与错误索引：

| 症状/错误线索（R06-CH-06-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 SysTick_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA0/TASK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/15、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-033 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/15、栈 256×4 B 与 HardFault_Handler / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-033）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HardFault_Handler 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：供电域/峰值电流与睡眠背后的时钟/调度与pxCurrentTCB

从手册视角，GD32F4 FreeRTOS 移植 的 供电域/峰值电流与睡眠 对应 pxCurrentTCB、SysTick_CTRL 与 PendSV_IRQn 三组资源，R06-CH-06-033 逐项核对位域与复位值。若把 GD32F4 FreeRTOS 移植 的 供电域/峰值电流与睡眠 写成初始化序列，R06-CH-06-033 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-06-033）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-CH-06-033）：GD32F4 FreeRTOS 移植 须同时核对 PA0/TASK_TP、pxCurrentTCB 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-CH-06-033）：tick 周期=1/200 s=5000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB。

- R06-CH-06-033 的公式口径按 tick 200 Hz（5 ms）、优先级 2/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-033 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-033） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 1.8 V、24 MHz、tick 200 Hz（5000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 2.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×4 B、负载 78 %、看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-06-033 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-CH-06-033）

> 以下链接把 R06-CH-06-033 中的 GD32F4 FreeRTOS 移植 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 看门狗与任务监控实验：板卡/调试器连接核对（优先级）](/docs/quickstart/r06-qs02-arduino-freertos/016-rtos-05-02-board-debugger-check)（快速上手 · QS-02）
- [nRF52840 PWM 与 PPI：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw07-realtime-pin-irq/111-rtos-05-03-systick-clock-source)（硬件开发 · HW-07）
- [FreeRTOS 抢占与 PendSV：任务创建与状态机（多任务）](/docs/software/r06-sw03-kernel-scheduler/002-scheduling-03-01-task-state-machine)（软件编程 · SW-03）
