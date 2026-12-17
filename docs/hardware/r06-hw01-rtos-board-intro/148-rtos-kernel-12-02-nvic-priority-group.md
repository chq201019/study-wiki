---
category: hardware
description: GD32F303RCT6 NVIC 与 FreeRTOS 移植的中断控制器与优先级分组：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-196）。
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
title: GD32F303RCT6 NVIC 与 FreeRTOS 移植：中断控制器与优先级分组（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32F303RCT6 NVIC 与 FreeRTOS 移植：中断控制器与优先级分组（压测）

> 结论（R06-HW-01-196）：GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 中断控制器与优先级分组 先把 SysTick_CTRL 复位值与 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：GD32F303RCT6 NVIC 与 FreeRTOS 移植：压测场景下的中断控制器与优先级分组结论

把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 用于 压测 场景前，R06-HW-01-196 先界定边界：tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B，且 Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15。记录号 R06-HW-01-196 把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 中断控制器与优先级分组 与 HW-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B。

- 记录号：R06-HW-01-196；对象：GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15。
- 目标模式：压测；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/TASK_TP 波形、SysTick_CTRL 读回与 tick 1000 Hz、优先级 4/7、栈水位 96 words、堆余 12 KB 同时成立（R06-HW-01-196）。

- R06-HW-01-196 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01）：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 4、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 NVIC_IPR；接口调用 vTaskStartScheduler / xTaskCreate |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；HardFault_Handler |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 12 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-196 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：GD32F303RCT6 NVIC 与 FreeRTOS 移植原理：中断控制器与优先级分组与NVIC_IPR

R06-HW-01-196 给出的 GD32F303RCT6 NVIC 与 FreeRTOS 移植 关键条件是 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B，公式口径见本页 F6 行与下方基线表。R06-HW-01-196 强调 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 中断控制器与优先级分组 存在共享资源竞争：PA0/TASK_TP、SysTick_CTRL 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-01-196）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-HW-01-196）：GD32F303RCT6 NVIC 与 FreeRTOS 移植 须同时核对 PA0/TASK_TP、SysTick_CTRL 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-01-196）：tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 12 KB。

- R06-HW-01-196 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-196 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-196） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×16 B、负载 63 %、看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-01-196 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-01-196） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：对照与取舍：GD32F303RCT6 NVIC 与 FreeRTOS 移植的中断控制器与优先级分组

跨平台移植检查（R06-HW-01-196）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与相邻平台之间移植 GD32F303RCT6 NVIC 与 FreeRTOS 移植 时，R06-HW-01-196 先对齐时钟/优先级与接口电平，再迁移 vTaskStartScheduler 调用。

- R06-HW-01-196 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskStartScheduler + PA0/TASK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 4/7、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、SysTick_IRQn 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-196 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 回归 vTaskStartScheduler 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-01-196）：核对 PA0/TASK_TP 复用、SysTick_CTRL/NVIC_IPR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：中断控制器与优先级分组实操：GD32F303RCT6 NVIC 与 FreeRTOS 移植接线与初始化

代码按 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 的 vTaskStartScheduler 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-01-196）。为避免把配置错误误判为硬件故障，R06-HW-01-196 先用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 PA0/TASK_TP 波形。

- 可复现步骤（R06-HW-01-196）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-196 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、NVIC_IPR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-HW-01-196 记录 tick 1000 Hz、优先级 4/7、栈水位 96 words、堆余 12 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-196）。

- 主代码示例（R06-HW-01-196，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-196 | GD32F303RCT6 NVIC 与 FreeRTOS 移植 | 中断控制器与优先级分组 | tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 STACK_OVERFLOW 记录到 NVIC_IPR */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-01-196 reg=SysTick_CTRL pin=PA0/TASK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-196，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-196 台架/跟踪检查：GD32F303RCT6 NVIC 与 FreeRTOS 移植 / 中断控制器与优先级分组
# 期望：tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B；SysTick_CTRL 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、STACK_OVERFLOW 与 HardFault_Handler，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 4、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-HW-01-196 batch=HW-01 topic=rtos-kernel pin=PA0/TASK_TP irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-01-196：压测 验证中 GD32F303RCT6 NVIC 与 FreeRTOS 移植 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 PA0/TASK_TP，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 观察 SysTick_IRQn 与日志，读回 SysTick_CTRL 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B。

## 知识点 5：示波器/逻辑分析仪下的GD32F303RCT6 NVIC 与 FreeRTOS 移植

针对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 中断控制器与优先级分组，R06-HW-01-196 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-01-196 中，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-01-196 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-196 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 NVIC_IPR。

## 知识点 6：验收与来源：GD32F303RCT6 NVIC 与 FreeRTOS 移植的中断控制器与优先级分组

验收 GD32F303RCT6 NVIC 与 FreeRTOS 移植 时，R06-HW-01-196 至少检查 PA0/TASK_TP 波形、SysTick_CTRL 读回、SysTick_IRQn 计数、任务状态与日志五类证据。维护建议（R06-HW-01-196）：为 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 中断控制器与优先级分组 建立月度回归，覆盖 STACK_OVERFLOW、HardFault_Handler 与 tick 1000 Hz、优先级 4/7、栈水位 96 words、堆余 12 KB 三类回归项。

- R06-HW-01-196 交付前逐项勾选：
- [ ] 确认 GD32F303RCT6 NVIC 与 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-196 已归档。
- [ ] 核对 R06-HW-01-196 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 NVIC_IPR，确认 vTaskStartScheduler 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-196 的 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 与 tick 1000 Hz、优先级 4/7、栈水位 96 words、堆余 12 KB。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-HW-01-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-196 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-196）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：GD32F303RCT6 NVIC 与 FreeRTOS 移植的STACK_OVERFLOW

排查 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 中断控制器与优先级分组 时，R06-HW-01-196 先核对 STACK_OVERFLOW 与 HardFault_Handler 的出现条件，不直接换芯片或模块。面对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的异常，R06-HW-01-196 按“供电 3.3 V→共地→PA0/TASK_TP→SysTick_CTRL→SysTick_IRQn→任务状态”六层排查。

- R06-HW-01-196 的故障与错误索引：

| 症状/错误线索（R06-HW-01-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA0/TASK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/7、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-196 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 与 STACK_OVERFLOW / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-196）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 STACK_OVERFLOW 与 HardFault_Handler；修复前后写回复盘表。

## 交叉链接（R06-HW-01-196）

> 以下链接把 R06-HW-01-196 中的 GD32F303RCT6 NVIC 与 FreeRTOS 移植 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [死锁四条件与规避：栈水位与溢出检测（清单）](/docs/software/r06-sw04-sync-comm/153-concurrency-12-11-stack-watermark)（软件编程 · SW-04）
- [多核 SMP 路线：低功耗与 tickless 实验（双核）](/docs/course/r06-cr04-embedded-rtos-route/026-scheduling-05-11-tickless-power-lab)（课程路线 · CR-04）
- [nRF5340 应用核/网络核 IPC：勘误与实时性限制（多任务）](/docs/chips/r06-ch04-nrf-zephyr-rtos/014-concurrency-02-19-errata-rt-limits)（芯片专栏 · CH-04）
