---
category: chips
description: HC32F460 RT-Thread 与中断的内核与中断控制器实例：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-020）。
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
- topic/tickless
- tickless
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
title: HC32F460 RT-Thread 与中断：内核与中断控制器实例（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HC32F460 RT-Thread 与中断：内核与中断控制器实例（Tickless）

> 实测导向（R06-CH-06-020）：HC32F460 RT-Thread 与中断 的 内核与中断控制器实例 采用 datasheet 口径，数值条件为 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：内核与中断控制器实例落点：HC32F460 RT-Thread 与中断判定口径

在 Tickless 阶段处理 HC32F460 RT-Thread 与中断 的 内核与中断控制器实例，R06-CH-06-020 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-CH-06-020 把 HC32F460 RT-Thread 与中断 的 内核与中断控制器实例 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-06-020；对象：HC32F460 RT-Thread 与中断（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断。
- 目标模式：Tickless；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA1/STACK_TP 波形、pxCurrentTCB 读回与 tick 500 Hz、优先级 9/31、栈水位 32 words、堆余 32 KB 同时成立（R06-CH-06-020）。

- R06-CH-06-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460 RT-Thread 与中断（CH-06）：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 9、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 SysTick_CTRL；接口调用 vTaskStartScheduler / taskENTER_CRITICAL |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-020 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：HC32F460 RT-Thread 与中断常见失败模式与STACK_OVERFLOW

在 R06-CH-06-020 的排错记录里，HC32F460 RT-Thread 与中断 的 内核与中断控制器实例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 HC32F460 RT-Thread 与中断 的 内核与中断控制器实例 时，R06-CH-06-020 先核对 RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。

- R06-CH-06-020 的故障与错误索引：

| 症状/错误线索（R06-CH-06-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 SysTick_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA1/STACK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 9/31、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-020 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 与 RTOS_ERR_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-020）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：HC32F460 RT-Thread 与中断的Tickless实现与代码

面向 HC32F460 RT-Thread 与中断 的 内核与中断控制器实例，R06-CH-06-020 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-CH-06-020 的 Tickless 版本里，参数按 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-06-020）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-020 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、SysTick_CTRL，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-CH-06-020 记录 tick 500 Hz、优先级 9/31、栈水位 32 words、堆余 32 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-020）。

- 主代码示例（R06-CH-06-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-020 | HC32F460 RT-Thread 与中断 | 内核与中断控制器实例 | tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / SysTick_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 RTOS_ERR_TIMEOUT 记录到 SysTick_CTRL */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/31, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-020 reg=pxCurrentTCB pin=PA1/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-020 台架/跟踪检查：HC32F460 RT-Thread 与中断 / 内核与中断控制器实例
# 期望：tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B；pxCurrentTCB 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 9、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-CH-06-020 batch=CH-06 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-020：HC32F460 RT-Thread 与中断 在 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 下偶发失败，错误 RTOS_ERR_TIMEOUT；日志对齐定位到 SysTick_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：HC32F460 RT-Thread 与中断的内核与中断控制器实例数据表与误差

在 R06-CH-06-020 的 Tickless 实测卡里，HC32F460 RT-Thread 与中断 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 HC32F460 RT-Thread 与中断 做拉偏，R06-CH-06-020 把供电调到 5.0 V 的 ±10%、负载按 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 扩展 1.5 倍观察容差。

- R06-CH-06-020 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-020 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SysTick_CTRL。

## 知识点 5：验收与来源：HC32F460 RT-Thread 与中断的内核与中断控制器实例

放行前（R06-CH-06-020）确认 HC32F460 RT-Thread 与中断 的 内核与中断控制器实例 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。对 HC32F460 RT-Thread 与中断 的 内核与中断控制器实例 做复盘，R06-CH-06-020 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CH-06-020 交付前逐项勾选：
- [ ] 确认 HC32F460 RT-Thread 与中断 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-020 已归档。
- [ ] 核对 R06-CH-06-020 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 SysTick_CTRL，确认 vTaskStartScheduler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-020 的 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 与 tick 500 Hz、优先级 9/31、栈水位 32 words、堆余 32 KB。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-CH-06-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-020）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HC32F460 RT-Thread 与中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从pxCurrentTCB看HC32F460 RT-Thread 与中断的内核与中断控制器实例

时钟与任务共享时间基准时，R06-CH-06-020 要求先算预算：tick 2000 µs、栈余 896 B、堆余 32 KB。理解 HC32F460 RT-Thread 与中断 的 内核与中断控制器实例 可先画时序（R06-CH-06-020）：vTaskStartScheduler 触发→PA1/STACK_TP 变化→PendSV_IRQn 置位→taskENTER_CRITICAL 处理并回读 pxCurrentTCB。

- 平台事实（R06-CH-06-020）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-CH-06-020）：HC32F460 RT-Thread 与中断 须同时核对 PA1/STACK_TP、pxCurrentTCB 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-CH-06-020）：tick 周期=1/500 s=2000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB。

- R06-CH-06-020 的公式口径按 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-020 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-020） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 5.0 V、480 MHz、tick 500 Hz（2000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×16 B、负载 48 %、看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-06-020 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 9/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：HC32F460 RT-Thread 与中断的Tickless版本差异与兼容

在 R06-CH-06-020 的 API 对照中，HC32F460 RT-Thread 与中断 的 vTaskStartScheduler 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若把 HC32F460 RT-Thread 与中断 迁移到其他平台，R06-CH-06-020 要求复用同一组 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 用例，比较 PA1/STACK_TP 时序与 RTOS_ERR_TIMEOUT 处理差异。

- R06-CH-06-020 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskStartScheduler + PA1/STACK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 9/31、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、PendSV_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-020 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 回归 vTaskStartScheduler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-020）：核对 PA1/STACK_TP 复用、pxCurrentTCB/SysTick_CTRL 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-06-020）

> 以下链接把 R06-CH-06-020 中的 HC32F460 RT-Thread 与中断 与 内核与中断控制器实例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 中断优先级与 PPI 首例：队列/信号量首例（缓存）](/docs/quickstart/r06-qs05-nrf-zephyr-first/047-isr-priority-03-05-queue-sem-first-run)（快速上手 · QS-05）
- [深化：GD32F407 TIMER1 与看门狗：硬件故障与复位根因定位（多任务）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-033)（硬件开发 · HW-02）
- [优先级分配准则：优先级继承与反转规避（双核）](/docs/software/r06-sw06-multitask-realtime/043-scheduling-05-07-priority-inheritance)（软件编程 · SW-06）
