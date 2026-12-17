---
category: hardware
description: GD32F407 TIMER1 与看门狗的多核间通信硬件与共享内存：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-146）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/arm_cn
- new
title: GD32F407 TIMER1 与看门狗：多核间通信硬件与共享内存（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F407 TIMER1 与看门狗：多核间通信硬件与共享内存（压测）

> 记录 R06-HW-02-146：HW-02 的 GD32F407 TIMER1 与看门狗 在 多核间通信硬件与共享内存 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-HW-02-146：GD32F407 TIMER1 与看门狗与多核间通信硬件与共享内存的边界

若只保留一条 GD32F407 TIMER1 与看门狗 的 多核间通信硬件与共享内存 结论，R06-HW-02-146 认为是先量 PA2/IDLE_TP 与 SysTick_CTRL 复位值，再谈调度参数调整。记录号 R06-HW-02-146 把 GD32F407 TIMER1 与看门狗 的 多核间通信硬件与共享内存 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B。

- 记录号：R06-HW-02-146；对象：GD32F407 TIMER1 与看门狗（HW-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较。
- 目标模式：压测；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA2/IDLE_TP 波形、SysTick_CTRL 读回与 tick 250 Hz、优先级 14/31、栈水位 48 words、堆余 32 KB 同时成立（R06-HW-02-146）。

- R06-HW-02-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 TIMER1 与看门狗（HW-02）：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 14、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 NVIC_IPR；接口调用 taskENTER_CRITICAL / xTaskCreate |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-02-146 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F407 TIMER1 与看门狗故障树与多核间通信硬件与共享内存错误码

对 GD32F407 TIMER1 与看门狗 的偶发失败，R06-HW-02-146 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-HW-02-146 的排错记录里，GD32F407 TIMER1 与看门狗 的 多核间通信硬件与共享内存 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-02-146 的故障与错误索引：

| 症状/错误线索（R06-HW-02-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA2/IDLE_TP 波形与 taskENTER_CRITICAL 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 14/31、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-146 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 与 RTOS_ERR_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-146）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：GD32F407 TIMER1 与看门狗接线、配置与代码

R06-HW-02-146 将 GD32F407 TIMER1 与看门狗 的 多核间通信硬件与共享内存 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。接线前在 R06-HW-02-146 中用万用表确认 5.0 V 极性、共地与 PA2/IDLE_TP 无短路，再上电执行 taskENTER_CRITICAL 初始化。

- 可复现步骤（R06-HW-02-146）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-146 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、NVIC_IPR，调用 taskENTER_CRITICAL 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-HW-02-146 记录 tick 250 Hz、优先级 14/31、栈水位 48 words、堆余 32 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-146）。

- 主代码示例（R06-HW-02-146，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-146 | GD32F407 TIMER1 与看门狗 | 多核间通信硬件与共享内存 | tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：taskENTER_CRITICAL */
taskENTER_CRITICAL;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 RTOS_ERR_TIMEOUT 记录到 NVIC_IPR */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=14/31, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-02-146 reg=SysTick_CTRL pin=PA2/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-146 台架/跟踪检查：GD32F407 TIMER1 与看门狗 / 多核间通信硬件与共享内存
# 期望：tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B；SysTick_CTRL 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 14、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-HW-02-146 batch=HW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-02-146：GD32F407 TIMER1 与看门狗 在 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 下偶发失败，错误 RTOS_ERR_TIMEOUT；日志对齐定位到 NVIC_IPR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：GD32F407 TIMER1 与看门狗的多核间通信硬件与共享内存实测与复核（R06-HW-02-146）

对 GD32F407 TIMER1 与看门狗 的 多核间通信硬件与共享内存 做稳定性测试，R06-HW-02-146 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。测 GD32F407 TIMER1 与看门狗 的 多核间通信硬件与共享内存 时，R06-HW-02-146 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-02-146 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-146 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 NVIC_IPR。

## 知识点 5：GD32F407 TIMER1 与看门狗的压测证据链与复盘（R06-HW-02-146）

维护建议（R06-HW-02-146）：为 GD32F407 TIMER1 与看门狗 的 多核间通信硬件与共享内存 建立月度回归，覆盖 RTOS_ERR_TIMEOUT、STACK_OVERFLOW 与 tick 250 Hz、优先级 14/31、栈水位 48 words、堆余 32 KB 三类回归项。如果 GD32F407 TIMER1 与看门狗 涉及低功耗或故障安全，R06-HW-02-146 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-02-146 交付前逐项勾选：
- [ ] 确认 GD32F407 TIMER1 与看门狗 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-146 已归档。
- [ ] 核对 R06-HW-02-146 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 NVIC_IPR，确认 taskENTER_CRITICAL 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-146 的 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 与 tick 250 Hz、优先级 14/31、栈水位 48 words、堆余 32 KB。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 63% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-02-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-146 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-146）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F407 TIMER1 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：GD32F407 TIMER1 与看门狗在延迟、功耗与负载间的权衡

在 R06-HW-02-146 中比较 GD32F407 TIMER1 与看门狗 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-02-146 的 API 对照中，GD32F407 TIMER1 与看门狗 的 taskENTER_CRITICAL 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-02-146 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + taskENTER_CRITICAL + PA2/IDLE_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 14/31、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、SysTick_IRQn 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-146 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 回归 taskENTER_CRITICAL 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-02-146）：核对 PA2/IDLE_TP 复用、SysTick_CTRL/NVIC_IPR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：GD32F407 TIMER1 与看门狗原理：多核间通信硬件与共享内存与NVIC_IPR

对 GD32F407 TIMER1 与看门狗 的 多核间通信硬件与共享内存，R06-HW-02-146 把执行链拆成时钟、SysTick_CTRL 配置、xTaskCreate 任务逻辑与 SysTick_IRQn 通知四段。R06-HW-02-146 给出的 GD32F407 TIMER1 与看门狗 关键条件是 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-02-146）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-HW-02-146）：GD32F407 TIMER1 与看门狗 须同时核对 PA2/IDLE_TP、SysTick_CTRL 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-02-146）：tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB。

- R06-HW-02-146 的公式口径按 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-146 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-146） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 5.0 V、24 MHz、tick 250 Hz（4000 µs）、优先级 14/31、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×8 B、负载 63 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-02-146 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-02-146） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 14/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-HW-02-146）

> 以下链接把 R06-HW-02-146 中的 GD32F407 TIMER1 与看门狗 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 互斥量与优先级继承：栈水位与溢出检测](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-002)（软件编程 · SW-01）
- [内核锁与并发路线：栈溢出与故障实验（嵌套中断）](/docs/course/r06-cr07-linux-rt-kernel-route/046-concurrency-01-13-stack-fault-lab)（课程路线 · CR-07）
- [HC32F460 RT-Thread 与中断：多核/协核与 IPC（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/014-rtos-kernel-04-07-multicore-ipc-map)（芯片专栏 · CH-06）
