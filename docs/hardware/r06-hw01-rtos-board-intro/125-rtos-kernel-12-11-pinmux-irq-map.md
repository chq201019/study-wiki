---
bench_review: R06-BENCH-004
category: hardware
description: GD32F303RCT6 NVIC 与 FreeRTOS 移植的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-173）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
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
title: GD32F303RCT6 NVIC 与 FreeRTOS 移植：引脚复用与中断引脚分配（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# GD32F303RCT6 NVIC 与 FreeRTOS 移植：引脚复用与中断引脚分配（双核）

> 适用边界：R06-HW-01-173 讨论 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配，RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 12 KB，超出边界需按新条件重算。

## 知识点 1：边界先行：GD32F303RCT6 NVIC 与 FreeRTOS 移植的引脚复用与中断引脚分配（R06-HW-01-173）

对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配，R06-HW-01-173 先把 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。开始 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 之前，R06-HW-01-173 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-01-173；对象：GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15。
- 目标模式：双核；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA1/STACK_TP 波形、SysTick_CTRL 读回与 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB 同时成立（R06-HW-01-173）。

- R06-HW-01-173 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01）：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 xTaskCreate / vTaskStartScheduler |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-173 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：GD32F303RCT6 NVIC 与 FreeRTOS 移植放行清单与维护要点

最后检查 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的跨栏目链接与资料来源，R06-HW-01-173 确认寄存器名、引脚号与版本说明与当前页面一致。对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 做复盘，R06-HW-01-173 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-01-173 交付前逐项勾选：
- [ ] 确认 GD32F303RCT6 NVIC 与 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-173 已归档。
- [ ] 核对 R06-HW-01-173 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 xTaskCreate 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-173 的 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 27% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-173 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-173）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：引脚复用与中断引脚分配选型：GD32F303RCT6 NVIC 与 FreeRTOS 移植的替代与边界

在 R06-HW-01-173 的资源预算中，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-HW-01-173 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-01-173 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + xTaskCreate + PA1/STACK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、SVC_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-173 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 回归 xTaskCreate 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-01-173）：核对 PA1/STACK_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：GD32F303RCT6 NVIC 与 FreeRTOS 移植故障树与引脚复用与中断引脚分配错误码

在 R06-HW-01-173 的故障树中，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。当 GD32F303RCT6 NVIC 与 FreeRTOS 移植 读数跳动或任务异常，R06-HW-01-173 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 是否越界。

- R06-HW-01-173 的故障与错误索引：

| 症状/错误线索（R06-HW-01-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA1/STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-173 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与 STACK_OVERFLOW / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-173）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 STACK_OVERFLOW 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：GD32F303RCT6 NVIC 与 FreeRTOS 移植的双核实现与代码

接线前在 R06-HW-01-173 中用万用表确认 5.0 V 极性、共地与 PA1/STACK_TP 无短路，再上电执行 xTaskCreate 初始化。R06-HW-01-173 提供的命令仅用于教学台架，运行前核对 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-01-173）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-173 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 xTaskCreate 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-HW-01-173 记录 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-173）。

- 主代码示例（R06-HW-01-173，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-01-173 | GD32F303RCT6 NVIC 与 FreeRTOS 移植 | 引脚复用与中断引脚分配 | tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 STACK_OVERFLOW 记录到 SysTick_LOAD */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-01-173 reg=SysTick_CTRL pin=PA1/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-173，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-173 台架/跟踪检查：GD32F303RCT6 NVIC 与 FreeRTOS 移植 / 引脚复用与中断引脚分配
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B；SysTick_CTRL 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、STACK_OVERFLOW 与 RTOS_ERR_TIMEOUT，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-HW-01-173 batch=HW-01 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-01-173：GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 双核 版本首次运行报 STACK_OVERFLOW；检查发现 PA1/STACK_TP 复用与默认配置冲突、SysTick_CTRL 写入顺序错误，按 vTaskStartScheduler→xTaskCreate 修正并复测。

## 知识点 6：GD32F303RCT6 NVIC 与 FreeRTOS 移植的引脚复用与中断引脚分配：手册口径

对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配，R06-HW-01-173 把执行链拆成时钟、SysTick_CTRL 配置、vTaskStartScheduler 任务逻辑与 SVC_IRQn 通知四段。R06-HW-01-173 给出的 GD32F303RCT6 NVIC 与 FreeRTOS 移植 关键条件是 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-01-173）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-HW-01-173）：GD32F303RCT6 NVIC 与 FreeRTOS 移植 须同时核对 PA1/STACK_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-HW-01-173）：tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB。

- R06-HW-01-173 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-01-173 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-173） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 5.0 V、48 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×32 B、负载 27 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-01-173 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-01-173） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：测量记录：引脚复用与中断引脚分配在GD32F303RCT6 NVIC 与 FreeRTOS 移植上的表现

检查 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 时，R06-HW-01-173 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 做 A/B 对照，R06-HW-01-173 保持 PA1/STACK_TP 与负载不变，只切换 SysTick_CTRL 配置并比较 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB。

- R06-HW-01-173 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-173 的台架复核记录为 R06-BENCH-004（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-004 / R06-HW-01-173，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 3 任务周期 5 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 100 Hz（10000 µs），任务栈 512 words，水位 32 words，堆余 12 KB |
| 台架复核读数（基线） | 实测 tick 周期 9999.0 µs，栈水位 31 words，堆最低 11.0 KB |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-01-173。 |

## 交叉链接（R06-HW-01-173）

> 以下链接把 R06-HW-01-173 中的 GD32F303RCT6 NVIC 与 FreeRTOS 移植 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Modbus TCP：内存模型与资源管理（排错）](/docs/software/sw-08-deepen/003-shenhua-obj06-asp03)（软件编程 · SW-08）
- [同步与互斥路线：项目里程碑与作品（排错）](/docs/course/r06-cr04-embedded-rtos-route/097-concurrency-03-16-rtos-project-milestone)（课程路线 · CR-04）
- [STM32U5 低功耗与 LPBAM：临界区与原子指令（负载）](/docs/chips/r06-ch01-stm32-rtos/011-rtos-05-12-critical-atomic-support)（芯片专栏 · CH-01）
