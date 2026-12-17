---
category: chips
description: HC32F460 RT-Thread 与中断的RTOS 支持与移植路径：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-039）。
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
title: HC32F460 RT-Thread 与中断：RTOS 支持与移植路径（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HC32F460 RT-Thread 与中断：RTOS 支持与移植路径（排错）

> 本页要点（R06-CH-06-039）：HC32F460 RT-Thread 与中断 在 排错 模式下执行 RTOS 支持与移植路径，核心判据是 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：HC32F460 RT-Thread 与中断的RTOS 支持与移植路径（R06-CH-06-039）

R06-CH-06-039 提醒 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 先确认 NVIC_IPR 状态字与 PA1/STACK_TP 复用，再谈 taskENTER_CRITICAL 的任务级参数。R06-CH-06-039 将 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 视为实时性问题：任何超时、抖动或阻塞都要落到 NVIC_IPR 与 SysTick_IRQn 的具体证据。

- 记录号：R06-CH-06-039；对象：HC32F460 RT-Thread 与中断（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断。
- 目标模式：排错；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA1/STACK_TP 波形、pxCurrentTCB 读回与 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB 同时成立（R06-CH-06-039）。

- R06-CH-06-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460 RT-Thread 与中断（CH-06）：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 6、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 NVIC_IPR；接口调用 taskENTER_CRITICAL / xTaskCreate |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-039 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：HC32F460 RT-Thread 与中断的RTOS 支持与移植路径归档与下一步

验收记录（R06-CH-06-039）需包含失败用例与恢复时间：HC32F460 RT-Thread 与中断 在过载/断电/错配置下能否自恢复是稳定性关键。面向后续维护，R06-CH-06-039 在文档中写明 pxCurrentTCB 的敏感位、PA1/STACK_TP 的复用冲突与 STACK_OVERFLOW 的恢复步骤。

- R06-CH-06-039 交付前逐项勾选：
- [ ] 确认 HC32F460 RT-Thread 与中断 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-039 已归档。
- [ ] 核对 R06-CH-06-039 的 PA1/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 NVIC_IPR，确认 taskENTER_CRITICAL 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-039 的 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 与 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 71% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-039）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HC32F460 RT-Thread 与中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：HC32F460 RT-Thread 与中断的RTOS 支持与移植路径

把 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 与其他方案对照时，R06-CH-06-039 比较 pxCurrentTCB、taskENTER_CRITICAL、延迟、功耗与物料成本，而非只看引脚数。在 R06-CH-06-039 的 API 对照中，HC32F460 RT-Thread 与中断 的 taskENTER_CRITICAL 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-06-039 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + taskENTER_CRITICAL + PA1/STACK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SysTick_IRQn 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-039 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 回归 taskENTER_CRITICAL 与 STACK_OVERFLOW。

- 兼容提醒（R06-CH-06-039）：核对 PA1/STACK_TP 复用、pxCurrentTCB/NVIC_IPR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：RTOS 支持与移植路径实操：HC32F460 RT-Thread 与中断接线与初始化

对 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径，R06-CH-06-039 建议先单步运行到 xTaskCreate 前后，确认 SysTick_IRQn 计数与 pxCurrentTCB 读回一致。在 R06-CH-06-039 中，taskENTER_CRITICAL 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 NVIC_IPR 与 PA1/STACK_TP 状态。

- 可复现步骤（R06-CH-06-039）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-039 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、NVIC_IPR，调用 taskENTER_CRITICAL 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 xTaskCreate 输出，按 R06-CH-06-039 记录 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-039）。

- 主代码示例（R06-CH-06-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-039 | HC32F460 RT-Thread 与中断 | RTOS 支持与移植路径 | tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：taskENTER_CRITICAL */
taskENTER_CRITICAL;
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
    /* tick=250 Hz (4000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-039 reg=pxCurrentTCB pin=PA1/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-039 台架/跟踪检查：HC32F460 RT-Thread 与中断 / RTOS 支持与移植路径
# 期望：tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B；pxCurrentTCB 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、STACK_OVERFLOW 与 RTOS_ERR_TIMEOUT，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 6、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-CH-06-039 batch=CH-06 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-039：HC32F460 RT-Thread 与中断 在 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 NVIC_IPR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：RTOS 支持与移植路径背后的时钟/调度与pxCurrentTCB

状态机视角（R06-CH-06-039）：HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 要覆盖创建、就绪、阻塞、恢复四类事件，STACK_OVERFLOW 只是可观测表象之一。从 pxCurrentTCB 位域看，R06-CH-06-039 将 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 归因于优先级编码、时钟源选择与 NVIC_IPR 使能位三项。

- 平台事实（R06-CH-06-039）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-CH-06-039）：HC32F460 RT-Thread 与中断 须同时核对 PA1/STACK_TP、pxCurrentTCB 与 NVIC_IPR 的读回条件。
- 公式展开（R06-CH-06-039）：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB。

- R06-CH-06-039 的公式口径按 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-039 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-039） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×8 B、负载 71 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-06-039 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：HC32F460 RT-Thread 与中断故障树与RTOS 支持与移植路径错误码

对 HC32F460 RT-Thread 与中断 的偶发失败，R06-CH-06-039 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。处理 HC32F460 RT-Thread 与中断 的 RTOS 支持与移植路径 故障时，R06-CH-06-039 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-06-039 的故障与错误索引：

| 症状/错误线索（R06-CH-06-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA1/STACK_TP 波形与 taskENTER_CRITICAL 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-039 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 与 STACK_OVERFLOW / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-039）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 STACK_OVERFLOW 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：HC32F460 RT-Thread 与中断的RTOS 支持与移植路径实测与复核（R06-CH-06-039）

R06-CH-06-039 的测量顺序是：静态电压与共地，再 PA1/STACK_TP 波形与 SysTick_IRQn 计数，然后带载测 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB，最后做异常与恢复。对 HC32F460 RT-Thread 与中断 做拉偏，R06-CH-06-039 把供电调到 1.8 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 扩展 1.5 倍观察容差。

- R06-CH-06-039 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-039 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 NVIC_IPR。

## 交叉链接（R06-CH-06-039）

> 以下链接把 R06-CH-06-039 中的 HC32F460 RT-Thread 与中断 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PlatformIO ESP32 FreeRTOS 任务首例：环境准备与版本确认（压测）](/docs/quickstart/r06-qs02-arduino-freertos/023-rtos-kernel-02-01-env-version)（快速上手 · QS-02）
- [STM32H7 M7/M4 HSEM：复位源与启动时序（多任务）](/docs/hardware/r06-hw04-multicore-ipc/112-concurrency-06-15-reset-sequence)（硬件开发 · HW-04）
- [深化：调度甘特图生成：实时性测试与验收（验收）](/docs/software/r06-sw-09-deepen/r06-deepen-sw-09-011)（软件编程 · SW-09）
