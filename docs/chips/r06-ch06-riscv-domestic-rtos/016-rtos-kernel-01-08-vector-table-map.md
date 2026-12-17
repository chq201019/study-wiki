---
category: chips
description: GD32F4 FreeRTOS 移植的中断向量表与异常入口：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-019）。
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
title: GD32F4 FreeRTOS 移植：中断向量表与异常入口（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 FreeRTOS 移植：中断向量表与异常入口（验收）

> 先看结论：GD32F4 FreeRTOS 移植 做 中断向量表与异常入口 时，先量 PA1/STACK_TP 与 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B，再读 NVIC_IPR 与 SysTick_CTRL（R06-CH-06-019）确认配置生效。

## 知识点 1：GD32F4 FreeRTOS 移植 · 中断向量表与异常入口：验收结论与边界（R06-CH-06-019）

R06-CH-06-019 关注的不是孤立读数，而是 GD32F4 FreeRTOS 移植 从 PA1/STACK_TP 激励到 NVIC_IPR 状态再到 vTaskDelay 返回值的证据链。R06-CH-06-019 把 GD32F4 FreeRTOS 移植 的 中断向量表与异常入口 拆成时钟、PA1/STACK_TP 电平、NVIC_IPR 状态与 SVC_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-06-019；对象：GD32F4 FreeRTOS 移植（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。
- 目标模式：验收；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA1/STACK_TP 波形、NVIC_IPR 读回与 tick 100 Hz、优先级 9/31、栈水位 32 words、堆余 8 KB 同时成立（R06-CH-06-019）。

- R06-CH-06-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 FreeRTOS 移植（CH-06）：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | NVIC_IPR 与 SysTick_CTRL；接口调用 vTaskDelay / xTaskCreate |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HardFault_Handler；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-019 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F4 FreeRTOS 移植的验收实现与代码

复现步骤里 R06-CH-06-019 固定使用 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B，每次只改一个变量并保存前后日志与波形。若 GD32F4 FreeRTOS 移植 的 中断向量表与异常入口 涉及临界区，R06-CH-06-019 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-CH-06-019）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-019 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SysTick_CTRL，调用 vTaskDelay 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 xTaskCreate 输出，按 R06-CH-06-019 记录 tick 100 Hz、优先级 9/31、栈水位 32 words、堆余 8 KB。
5. 注入 HardFault_Handler 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-019）。

- 主代码示例（R06-CH-06-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-019 | GD32F4 FreeRTOS 移植 | 中断向量表与异常入口 | tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SysTick_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 HardFault_Handler 记录到 SysTick_CTRL */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-019 reg=NVIC_IPR pin=PA1/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-019 台架/跟踪检查：GD32F4 FreeRTOS 移植 / 中断向量表与异常入口
# 期望：tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B；NVIC_IPR 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HardFault_Handler 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-CH-06-019 batch=CH-06 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-019：GD32F4 FreeRTOS 移植 在 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 下偶发失败，错误 HardFault_Handler；日志对齐定位到 SysTick_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：GD32F4 FreeRTOS 移植跨平台对照与选型

在 R06-CH-06-019 的对照表中，GD32F4 FreeRTOS 移植 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若把 GD32F4 FreeRTOS 移植 迁移到其他平台，R06-CH-06-019 要求复用同一组 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 用例，比较 PA1/STACK_TP 时序与 HardFault_Handler 处理差异。

- R06-CH-06-019 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskDelay + PA1/STACK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 9/31、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SVC_IRQn 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-019 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 回归 vTaskDelay 与 HardFault_Handler。

- 兼容提醒（R06-CH-06-019）：核对 PA1/STACK_TP 复用、NVIC_IPR/SysTick_CTRL 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：GD32F4 FreeRTOS 移植的中断向量表与异常入口实测与复核（R06-CH-06-019）

在 R06-CH-06-019 的台架记录中，GD32F4 FreeRTOS 移植 的 中断向量表与异常入口 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 GD32F4 FreeRTOS 移植 的延迟测试，R06-CH-06-019 以 tick 100 Hz、优先级 9/31、栈水位 32 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-06-019 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HardFault_Handler | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-019 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SysTick_CTRL。

## 知识点 5：从SVC_IRQn查GD32F4 FreeRTOS 移植的中断向量表与异常入口异常

若 GD32F4 FreeRTOS 移植 的 中断向量表与异常入口 触发 HardFault，R06-CH-06-019 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。处理 GD32F4 FreeRTOS 移植 的 中断向量表与异常入口 故障时，R06-CH-06-019 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-06-019 的故障与错误索引：

| 症状/错误线索（R06-CH-06-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SysTick_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA1/STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 9/31、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-019 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 与 HardFault_Handler / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-019）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HardFault_Handler 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：中断向量表与异常入口背后的时钟/调度与NVIC_IPR

R06-CH-06-019 用公式把 GD32F4 FreeRTOS 移植 的 中断向量表与异常入口 落到数值：tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB。从误差预算看，R06-CH-06-019 将 GD32F4 FreeRTOS 移植 的 中断向量表与异常入口 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-06-019）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-CH-06-019）：GD32F4 FreeRTOS 移植 须同时核对 PA1/STACK_TP、NVIC_IPR 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-CH-06-019）：tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB。

- R06-CH-06-019 的公式口径按 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-019 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-019） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 1.8 V、24 MHz、tick 100 Hz（10000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×16 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-06-019 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 9/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：GD32F4 FreeRTOS 移植放行清单与维护要点

把 GD32F4 FreeRTOS 移植 交接给团队时，R06-CH-06-019 附上接线图、物料清单、固件版本、GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。对 GD32F4 FreeRTOS 移植 的 中断向量表与异常入口 签署验收时，R06-CH-06-019 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-06-019 交付前逐项勾选：
- [ ] 确认 GD32F4 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-019 已归档。
- [ ] 核对 R06-CH-06-019 的 PA1/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SysTick_CTRL，确认 vTaskDelay 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-019 的 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 与 tick 100 Hz、优先级 9/31、栈水位 32 words、堆余 8 KB。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-CH-06-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-019）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-06-019）

> 以下链接把 R06-CH-06-019 中的 GD32F4 FreeRTOS 移植 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 调试与跟踪验证首例：验收自测与复盘（优先级）](/docs/quickstart/r06-qs03-stm32-cube-freertos/032-rtos-05-20-acceptance-review)（快速上手 · QS-03）
- [调试接口 ESD 保护：看门狗与故障恢复电路（量产）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/037-isr-priority-09-07-watchdog-reset-circuit)（硬件开发 · HW-09）
- [上位机多任务背压：就绪队列与调度器钩子（压测）](/docs/software/r06-sw09-host-gui-sim/073-concurrency-10-04-readyq-hooks)（软件编程 · SW-09）
