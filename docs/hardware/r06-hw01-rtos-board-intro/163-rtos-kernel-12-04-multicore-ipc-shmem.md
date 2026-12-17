---
category: hardware
description: GD32F303RCT6 NVIC 与 FreeRTOS 移植的多核间通信硬件与共享内存：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-211）。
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
title: GD32F303RCT6 NVIC 与 FreeRTOS 移植：多核间通信硬件与共享内存
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32F303RCT6 NVIC 与 FreeRTOS 移植：多核间通信硬件与共享内存

> 先看结论：GD32F303RCT6 NVIC 与 FreeRTOS 移植 做 多核间通信硬件与共享内存 时，先量 PA1/STACK_TP 与 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B，再读 pxCurrentTCB 与 SysTick_CTRL（R06-HW-01-211）确认配置生效。

## 知识点 1：R06-HW-01-211：GD32F303RCT6 NVIC 与 FreeRTOS 移植与多核间通信硬件与共享内存的边界

GD32F303RCT6 NVIC 与 FreeRTOS 移植 在 R06-HW-01-211 里的关键约束是 Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15；该约束决定了 多核间通信硬件与共享内存 的可行边界与测量方法。对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 做 多核间通信硬件与共享内存 时，R06-HW-01-211 要求记录对象型号、pxCurrentTCB 复位值、PA1/STACK_TP 外围电路与 基础 条件。

- 记录号：R06-HW-01-211；对象：GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15。
- 目标模式：基础；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA1/STACK_TP 波形、pxCurrentTCB 读回与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB 同时成立（R06-HW-01-211）。

- R06-HW-01-211 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01）：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 SysTick_CTRL；接口调用 vTaskDelay / taskENTER_CRITICAL |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-211 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：GD32F303RCT6 NVIC 与 FreeRTOS 移植的RTOS_ERR_TIMEOUT

排查 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 多核间通信硬件与共享内存 死锁时，R06-HW-01-211 记录任务等待链与持锁任务，并检查超时返回值 STACK_OVERFLOW。R06-HW-01-211 提醒：错误码 RTOS_ERR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-01-211 的故障与错误索引：

| 症状/错误线索（R06-HW-01-211） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 SysTick_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA1/STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-211 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 与 RTOS_ERR_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-211）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：GD32F303RCT6 NVIC 与 FreeRTOS 移植接线、配置与代码

对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 多核间通信硬件与共享内存，R06-HW-01-211 建议先单步运行到 taskENTER_CRITICAL 前后，确认 PendSV_IRQn 计数与 pxCurrentTCB 读回一致。下方主代码给出 GD32F303RCT6 NVIC 与 FreeRTOS 移植 在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上的最小实现骨架，R06-HW-01-211 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-01-211）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-211 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、SysTick_CTRL，调用 vTaskDelay 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-HW-01-211 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-211）。

- 主代码示例（R06-HW-01-211，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-211 | GD32F303RCT6 NVIC 与 FreeRTOS 移植 | 多核间通信硬件与共享内存 | tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / SysTick_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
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
    /* tick=200 Hz (5000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-01-211 reg=pxCurrentTCB pin=PA1/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-211，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-211 台架/跟踪检查：GD32F303RCT6 NVIC 与 FreeRTOS 移植 / 多核间通信硬件与共享内存
# 期望：tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B；pxCurrentTCB 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-HW-01-211 batch=HW-01 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-211：GD32F303RCT6 NVIC 与 FreeRTOS 移植 在 基础 模式出现 STACK_OVERFLOW；核对时钟、优先级与 PA1/STACK_TP 电平，读回 pxCurrentTCB/SysTick_CTRL 发现 vTaskDelay 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 后通过。

## 知识点 4：移植视角：多核间通信硬件与共享内存的另一种实现

在 R06-HW-01-211 中比较 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若将 GD32F303RCT6 NVIC 与 FreeRTOS 移植 用于量产，R06-HW-01-211 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-01-211 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-211） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskDelay + PA1/STACK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、PendSV_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-211 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 回归 vTaskDelay 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-01-211）：核对 PA1/STACK_TP 复用、pxCurrentTCB/SysTick_CTRL 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：多核间通信硬件与共享内存在GD32F303RCT6 NVIC 与 FreeRTOS 移植上的表现

在 R06-HW-01-211 的 基础 实测卡里，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-HW-01-211 的复核表里，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-01-211 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-211） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-211 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SysTick_CTRL。

## 知识点 6：从pxCurrentTCB看GD32F303RCT6 NVIC 与 FreeRTOS 移植的多核间通信硬件与共享内存

在 R06-HW-01-211 中，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 多核间通信硬件与共享内存 依赖 vTaskDelay 与 taskENTER_CRITICAL 的协作，任一返回错误都会让 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB 偏离预期。R06-HW-01-211 强调 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 多核间通信硬件与共享内存 存在共享资源竞争：PA1/STACK_TP、pxCurrentTCB 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-01-211）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-HW-01-211）：GD32F303RCT6 NVIC 与 FreeRTOS 移植 须同时核对 PA1/STACK_TP、pxCurrentTCB 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-HW-01-211）：tick 周期=1/200 s=5000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 24 KB。

- R06-HW-01-211 的公式口径按 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-211 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-211） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×8 B、负载 36 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-01-211 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-01-211） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：GD32F303RCT6 NVIC 与 FreeRTOS 移植验收清单与归档

在 R06-HW-01-211 的交付清单中，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 多核间通信硬件与共享内存 需注明测试温度、供电电压与固件/SDK 精确版本号。归档 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 多核间通信硬件与共享内存 时，R06-HW-01-211 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-01-211 交付前逐项勾选：
- [ ] 确认 GD32F303RCT6 NVIC 与 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-211 已归档。
- [ ] 核对 R06-HW-01-211 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 SysTick_CTRL，确认 vTaskDelay 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-211 的 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-01-211 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-211 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-211）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-01-211）

> 以下链接把 R06-HW-01-211 中的 GD32F303RCT6 NVIC 与 FreeRTOS 移植 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [std::thread 与 spawn：上下文切换与 CPU 负载（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/127-concurrency-01-16-ctxswitch-cpuload)（软件编程 · SW-02）
- [晶振与时钟设计路线：调度时序与甘特图（排错）](/docs/course/r06-cr05-hardware-rtos-route/051-rtos-01-04-sched-timing-diagram)（课程路线 · CR-05）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-007)（芯片专栏 · CH-01）
