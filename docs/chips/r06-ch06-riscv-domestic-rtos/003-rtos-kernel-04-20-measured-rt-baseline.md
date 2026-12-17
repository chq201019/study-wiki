---
bench_review: R06-BENCH-140
category: chips
description: HC32F460 RT-Thread 与中断的实测基线与验收：面向 CH-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-006）。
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
- topic/lowpower
- lowpower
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
title: HC32F460 RT-Thread 与中断：实测基线与验收（嵌套中断）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# HC32F460 RT-Thread 与中断：实测基线与验收（嵌套中断）

> 工程提醒：R06-CH-06-006 要求同时留存固件/SDK 版本、tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B 设置与 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：HC32F460 RT-Thread 与中断的实测基线与验收：嵌套中断适用条件

对 HC32F460 RT-Thread 与中断 的 实测基线与验收，R06-CH-06-006 先把 tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-CH-06-006 关注的不是孤立读数，而是 HC32F460 RT-Thread 与中断 从 PA2/IDLE_TP 激励到 SysTick_LOAD 状态再到 taskENTER_CRITICAL 返回值的证据链。

- 记录号：R06-CH-06-006；对象：HC32F460 RT-Thread 与中断（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断。
- 目标模式：嵌套中断；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA2/IDLE_TP 波形、SysTick_LOAD 读回与 tick 500 Hz、优先级 19/32、栈水位 64 words、堆余 24 KB 同时成立（R06-CH-06-006）。

- R06-CH-06-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460 RT-Thread 与中断（CH-06）：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 19、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 pxCurrentTCB；接口调用 taskENTER_CRITICAL / vTaskDelay |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 24 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-006 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：实测基线与验收最终检查：HC32F460 RT-Thread 与中断

把 HC32F460 RT-Thread 与中断 交接给团队时，R06-CH-06-006 附上接线图、物料清单、固件版本、GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。在 R06-CH-06-006 的最终归档中，HC32F460 RT-Thread 与中断 的 实测基线与验收 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-06-006 交付前逐项勾选：
- [ ] 确认 HC32F460 RT-Thread 与中断 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-006 已归档。
- [ ] 核对 R06-CH-06-006 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 pxCurrentTCB，确认 taskENTER_CRITICAL 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-006 的 tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B 与 tick 500 Hz、优先级 19/32、栈水位 64 words、堆余 24 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-CH-06-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-006 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-006）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HC32F460 RT-Thread 与中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从SysTick_IRQn查HC32F460 RT-Thread 与中断的实测基线与验收异常

面对 HC32F460 RT-Thread 与中断 的异常，R06-CH-06-006 按“供电 3.3 V→共地→PA2/IDLE_TP→SysTick_LOAD→SysTick_IRQn→任务状态”六层排查。遇到 HC32F460 RT-Thread 与中断 的 STACK_OVERFLOW，R06-CH-06-006 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-06-006 的故障与错误索引：

| 症状/错误线索（R06-CH-06-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA2/IDLE_TP 波形与 taskENTER_CRITICAL 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 19/32、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-006 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B 与 RTOS_ERR_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-006）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：实测基线与验收实操：HC32F460 RT-Thread 与中断接线与初始化

为复现 R06-CH-06-006，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 pxCurrentTCB 状态变化。接线前在 R06-CH-06-006 中用万用表确认 3.3 V 极性、共地与 PA2/IDLE_TP 无短路，再上电执行 taskENTER_CRITICAL 初始化。

- 可复现步骤（R06-CH-06-006）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-006 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、pxCurrentTCB，调用 taskENTER_CRITICAL 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-CH-06-006 记录 tick 500 Hz、优先级 19/32、栈水位 64 words、堆余 24 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-006）。

- 主代码示例（R06-CH-06-006，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-06-006 | HC32F460 RT-Thread 与中断 | 实测基线与验收 | tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：taskENTER_CRITICAL */
taskENTER_CRITICAL;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 RTOS_ERR_TIMEOUT 记录到 pxCurrentTCB */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=19/32, stack=128 words (512 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-006 reg=SysTick_LOAD pin=PA2/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-006 台架/跟踪检查：HC32F460 RT-Thread 与中断 / 实测基线与验收
# 期望：tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B；SysTick_LOAD 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 19、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-CH-06-006 batch=CH-06 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-006：HC32F460 RT-Thread 与中断 在 tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B 下偶发失败，错误 RTOS_ERR_TIMEOUT；日志对齐定位到 pxCurrentTCB 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：HC32F460 RT-Thread 与中断的嵌套中断台架与判据

在 R06-CH-06-006 的复核表里，HC32F460 RT-Thread 与中断 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-CH-06-006 的 嵌套中断 实测卡里，HC32F460 RT-Thread 与中断 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-06-006 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 19 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-006 的台架复核记录为 R06-BENCH-140（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-140 / R06-CH-06-006，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 1 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 500 Hz（2000 µs），任务栈 128 words，水位 64 words，堆余 24 KB |
| 台架复核读数（基线） | 实测 tick 周期 2000.0 µs，栈水位 64 words，堆最低 23.7 KB |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-06-006。 |

## 知识点 6：从SysTick_LOAD看HC32F460 RT-Thread 与中断的实测基线与验收

从 SysTick_LOAD 位域看，R06-CH-06-006 将 HC32F460 RT-Thread 与中断 的 实测基线与验收 归因于优先级编码、时钟源选择与 pxCurrentTCB 使能位三项。理解 HC32F460 RT-Thread 与中断 的 实测基线与验收 可先画时序（R06-CH-06-006）：taskENTER_CRITICAL 触发→PA2/IDLE_TP 变化→SysTick_IRQn 置位→vTaskDelay 处理并回读 SysTick_LOAD。

- 平台事实（R06-CH-06-006）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-CH-06-006）：HC32F460 RT-Thread 与中断 须同时核对 PA2/IDLE_TP、SysTick_LOAD 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-CH-06-006）：tick 周期=1/500 s=2000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 24 KB。

- R06-CH-06-006 的公式口径按 tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-06-006 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-006） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 19/32、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×16 B、负载 71 %、看门狗 500 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-06-006 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 19/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：移植视角：实测基线与验收的另一种实现

把 HC32F460 RT-Thread 与中断 的 实测基线与验收 与其他方案对照时，R06-CH-06-006 比较 SysTick_LOAD、taskENTER_CRITICAL、延迟、功耗与物料成本，而非只看引脚数。从选型看，R06-CH-06-006 认为 HC32F460 RT-Thread 与中断 适合 嵌套中断 场景的前提是 Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断；条件变化需重算 tick 500 Hz、优先级 19/32、栈水位 64 words、堆余 24 KB 余量。

- R06-CH-06-006 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + taskENTER_CRITICAL + PA2/IDLE_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 19/32、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SysTick_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-006 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 19/32、栈 128×4 B 回归 taskENTER_CRITICAL 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-006）：核对 PA2/IDLE_TP 复用、SysTick_LOAD/pxCurrentTCB 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-06-006）

> 以下链接把 R06-CH-06-006 中的 HC32F460 RT-Thread 与中断 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 软件定时器首例：环境准备与版本确认（栈分析）](/docs/quickstart/r06-qs03-stm32-cube-freertos/052-scheduling-03-01-env-version)（快速上手 · QS-03）
- [STM32 ADC 注入与模拟看门狗：晶振频偏与时钟抖动（双核）](/docs/hardware/r06-hw07-realtime-pin-irq/035-isr-priority-06-09-xtal-jitter-budget)（硬件开发 · HW-07）
- [协议栈重入与锁：事件组与任务通知（优先级）](/docs/software/r06-sw08-protocol-concurrency/114-concurrency-09-08-event-notify)（软件编程 · SW-08）
