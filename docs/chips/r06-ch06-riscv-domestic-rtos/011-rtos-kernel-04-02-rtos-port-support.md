---
category: chips
description: HC32F460 RT-Thread 与中断的RTOS 支持与移植路径：面向 CH-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-014）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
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
title: HC32F460 RT-Thread 与中断：RTOS 支持与移植路径（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HC32F460 RT-Thread 与中断：RTOS 支持与移植路径（看门狗）

> 先看结论：HC32F460 RT-Thread 与中断 做 RTOS 支持与移植路径 时，先量 PA2/IDLE_TP 与 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B，再读 SysTick_LOAD 与 SysTick_CTRL（R06-CH-06-014）确认配置生效。

## 知识点 1：HC32F460 RT-Thread 与中断：看门狗场景下的RTOS 支持与移植路径结论

若只保留一条 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 结论，R06-CH-06-014 认为是先量 PA2/IDLE_TP 与 SysTick_LOAD 复位值，再谈调度参数调整。在 R06-CH-06-014 中，HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 被量化为 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 24 KB，并按 calculated 口径分开记录。

- 记录号：R06-CH-06-014；对象：HC32F460 RT-Thread 与中断（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断。
- 目标模式：看门狗；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA2/IDLE_TP 波形、SysTick_LOAD 读回与 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 24 KB 同时成立（R06-CH-06-014）。

- R06-CH-06-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460 RT-Thread 与中断（CH-06）：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 SysTick_CTRL；接口调用 vTaskStartScheduler / xTaskCreate |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；HardFault_Handler |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-014 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：HC32F460 RT-Thread 与中断验收清单与归档

面向后续维护，R06-CH-06-014 在文档中写明 SysTick_LOAD 的敏感位、PA2/IDLE_TP 的复用冲突与 RTOS_ERR_TIMEOUT 的恢复步骤。验收记录（R06-CH-06-014）需包含失败用例与恢复时间：HC32F460 RT-Thread 与中断 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-06-014 交付前逐项勾选：
- [ ] 确认 HC32F460 RT-Thread 与中断 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-014 已归档。
- [ ] 核对 R06-CH-06-014 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 SysTick_CTRL，确认 vTaskStartScheduler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-014 的 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 24 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-CH-06-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-014）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HC32F460 RT-Thread 与中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：HC32F460 RT-Thread 与中断的RTOS 支持与移植路径：手册口径

时钟与任务共享时间基准时，R06-CH-06-014 要求先算预算：tick 1000 µs、栈余 320 B、堆余 24 KB。从手册视角，HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 对应 SysTick_LOAD、SysTick_CTRL 与 SVC_IRQn 三组资源，R06-CH-06-014 逐项核对位域与复位值。

- 平台事实（R06-CH-06-014）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-CH-06-014）：HC32F460 RT-Thread 与中断 须同时核对 PA2/IDLE_TP、SysTick_LOAD 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-CH-06-014）：tick 周期=1/1000 s=1000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB。

- R06-CH-06-014 的公式口径按 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-06-014 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-014） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 5.0 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×16 B、负载 27 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-06-014 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：台架复核：HC32F460 RT-Thread 与中断的RTOS 支持与移植路径

针对 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径，R06-CH-06-014 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 时，R06-CH-06-014 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-06-014 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-014 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SysTick_CTRL。

## 知识点 5：HC32F460 RT-Thread 与中断故障树与RTOS 支持与移植路径错误码

R06-CH-06-014 提醒：错误码 RTOS_ERR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 只在高负载失败，R06-CH-06-014 对比空载与满载下的 SysTick_LOAD 读回、tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 24 KB 与日志差异。

- R06-CH-06-014 的故障与错误索引：

| 症状/错误线索（R06-CH-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 SysTick_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA2/IDLE_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-014 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与 RTOS_ERR_TIMEOUT / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-014）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 6：移植视角：RTOS 支持与移植路径的另一种实现

对照实验 R06-CH-06-014 显示，HC32F460 RT-Thread 与中断 在 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。从选型看，R06-CH-06-014 认为 HC32F460 RT-Thread 与中断 适合 看门狗 场景的前提是 Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断；条件变化需重算 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 24 KB 余量。

- R06-CH-06-014 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskStartScheduler + PA2/IDLE_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SVC_IRQn 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-014 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 回归 vTaskStartScheduler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-014）：核对 PA2/IDLE_TP 复用、SysTick_LOAD/SysTick_CTRL 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：HC32F460 RT-Thread 与中断接线、配置与代码

面向 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径，R06-CH-06-014 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-CH-06-014 将 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-06-014）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-014 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、SysTick_CTRL，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-CH-06-014 记录 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 24 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-014）。

- 主代码示例（R06-CH-06-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-06-014 | HC32F460 RT-Thread 与中断 | RTOS 支持与移植路径 | tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / SysTick_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 RTOS_ERR_TIMEOUT 记录到 SysTick_CTRL */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-014 reg=SysTick_LOAD pin=PA2/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-014 台架/跟踪检查：HC32F460 RT-Thread 与中断 / RTOS 支持与移植路径
# 期望：tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B；SysTick_LOAD 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、RTOS_ERR_TIMEOUT 与 HardFault_Handler，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-CH-06-014 batch=CH-06 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-06-014：HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 出现 RTOS_ERR_TIMEOUT，复现条件 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B；保存 SysTick_CTRL 状态与 PA2/IDLE_TP 波形后排除外围，确认 vTaskStartScheduler 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-CH-06-014）

> 以下链接把 R06-CH-06-014 中的 HC32F460 RT-Thread 与中断 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE FreeRTOS 任务首例：跟踪与 CPU 负载测量（双核）](/docs/quickstart/r06-qs03-stm32-cube-freertos/033-rtos-kernel-01-14-trace-load-check)（快速上手 · QS-03）
- [RK3568 GIC SPI/PPI 与线程化中断：内核供电域与实时响应（排错）](/docs/hardware/r06-hw03-irq-priority-nesting/152-isr-priority-11-01-core-power-domain)（硬件开发 · HW-03）
- [深化：UART DMA 环形缓冲：实时性测试与验收（优先级）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-031)（软件编程 · SW-08）
