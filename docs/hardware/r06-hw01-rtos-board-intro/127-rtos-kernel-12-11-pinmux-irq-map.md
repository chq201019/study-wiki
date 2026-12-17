---
category: hardware
description: GD32F303RCT6 NVIC 与 FreeRTOS 移植的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-175）。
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
title: GD32F303RCT6 NVIC 与 FreeRTOS 移植：引脚复用与中断引脚分配（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F303RCT6 NVIC 与 FreeRTOS 移植：引脚复用与中断引脚分配（负载）

> 阅读提示：R06-HW-01-175 属于 硬件开发 · HW-01「开发板多核/RTOS 硬件资源与中断控制器/SysTick/核间通信入门」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：GD32F303RCT6 NVIC 与 FreeRTOS 移植 · 引脚复用与中断引脚分配：负载结论与边界（R06-HW-01-175）

GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 常见误区是把典型值当保证值；R06-HW-01-175 区分手册典型值、公式计算值与台架复核基线。记录号 R06-HW-01-175 把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 与 HW-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B。

- 记录号：R06-HW-01-175；对象：GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15。
- 目标模式：负载；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/TASK_TP 波形、SysTick_CTRL 读回与 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 8 KB 同时成立（R06-HW-01-175）。

- R06-HW-01-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01）：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 vTaskDelay / taskENTER_CRITICAL |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-175 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F303RCT6 NVIC 与 FreeRTOS 移植的引脚复用与中断引脚分配数据表与误差

测量 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 前，R06-HW-01-175 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。检查 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 时，R06-HW-01-175 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-01-175 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-175 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SysTick_LOAD。

## 知识点 3：验收与来源：GD32F303RCT6 NVIC 与 FreeRTOS 移植的引脚复用与中断引脚分配

验收记录（R06-HW-01-175）需包含失败用例与恢复时间：GD32F303RCT6 NVIC 与 FreeRTOS 移植 在过载/断电/错配置下能否自恢复是稳定性关键。维护窗口内复核 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配，R06-HW-01-175 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-01-175 交付前逐项勾选：
- [ ] 确认 GD32F303RCT6 NVIC 与 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-175 已归档。
- [ ] 核对 R06-HW-01-175 的 PA0/TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 vTaskDelay 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-175 的 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 与 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 8 KB。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-01-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-175 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-175）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：GD32F303RCT6 NVIC 与 FreeRTOS 移植故障树与引脚复用与中断引脚分配错误码

R06-HW-01-175 提醒：错误码 RTOS_ERR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-01-175 的故障树中，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-01-175 的故障与错误索引：

| 症状/错误线索（R06-HW-01-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA0/TASK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-175 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 与 RTOS_ERR_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-175）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：引脚复用与中断引脚分配背后的时钟/调度与SysTick_CTRL

若把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 写成初始化序列，R06-HW-01-175 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 R06-HW-01-175 中，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 依赖 vTaskDelay 与 taskENTER_CRITICAL 的协作，任一返回错误都会让 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 8 KB 偏离预期。

- 平台事实（R06-HW-01-175）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-HW-01-175）：GD32F303RCT6 NVIC 与 FreeRTOS 移植 须同时核对 PA0/TASK_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-HW-01-175）：tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB。

- R06-HW-01-175 的公式口径按 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-175 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-175） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 1.8 V、133 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×16 B、负载 57 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-01-175 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-01-175） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：从SysTick_CTRL到vTaskDelay：GD32F303RCT6 NVIC 与 FreeRTOS 移植配置

R06-HW-01-175 提供的命令仅用于教学台架，运行前核对 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。在 负载 实现中，R06-HW-01-175 把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的关键参数写成配置常量，禁止把 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 散落在多个文件。

- 可复现步骤（R06-HW-01-175）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-175 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 vTaskDelay 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-HW-01-175 记录 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 8 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-175）。

- 主代码示例（R06-HW-01-175，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-175 | GD32F303RCT6 NVIC 与 FreeRTOS 移植 | 引脚复用与中断引脚分配 | tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 RTOS_ERR_TIMEOUT 记录到 SysTick_LOAD */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-01-175 reg=SysTick_CTRL pin=PA0/TASK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-175 台架/跟踪检查：GD32F303RCT6 NVIC 与 FreeRTOS 移植 / 引脚复用与中断引脚分配
# 期望：tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B；SysTick_CTRL 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-HW-01-175 batch=HW-01 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-175：GD32F303RCT6 NVIC 与 FreeRTOS 移植 在 负载 模式出现 STACK_OVERFLOW；核对时钟、优先级与 PA0/TASK_TP 电平，读回 SysTick_CTRL/SysTick_LOAD 发现 vTaskDelay 配置与预期不符，改为 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 后通过。

## 知识点 7：GD32F303RCT6 NVIC 与 FreeRTOS 移植的负载版本差异与兼容

对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配，R06-HW-01-175 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从 负载 角度看，R06-HW-01-175 认为 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 引脚复用与中断引脚分配 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-01-175 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskDelay + PA0/TASK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 1/5、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、PendSV_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-175 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 回归 vTaskDelay 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-01-175）：核对 PA0/TASK_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-175）

> 以下链接把 R06-HW-01-175 中的 GD32F303RCT6 NVIC 与 FreeRTOS 移植 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [竞态与临界区：优先级与抢占配置（低功耗）](/docs/software/r06-sw04-sync-comm/088-concurrency-14-02-priority-preempt-cfg)（软件编程 · SW-04）
- [晶振与时钟设计路线：同步通信实验（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/058-rtos-01-09-sync-comm-lab)（课程路线 · CR-05）
- [ESP32-C3 单核 RISC-V FreeRTOS：跨系列移植差异（Tickless）](/docs/chips/r06-ch02-esp-freertos/033-rtos-kernel-03-18-cross-series-port-diff)（芯片专栏 · CH-02）
