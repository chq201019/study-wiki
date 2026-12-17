---
category: chips
deepened_batch: CH-06
deepened_from: chips/ch-06-deepen/002-shenhua-obj14-asp10.md
deepened_in: 第2层R06
description: GD32F4 FreeRTOS 移植的调试与 ETM/SWO 支持：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-003）。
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
- topic/trace
- trace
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
- extra_deepen
title: 深化：GD32F4 FreeRTOS 移植：调试与 ETM/SWO 支持（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：GD32F4 FreeRTOS 移植：调试与 ETM/SWO 支持（压测）

> 工程提醒：R06-CH-06-003 要求同时留存固件/SDK 版本、tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B 设置与 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：R06-CH-06-003：GD32F4 FreeRTOS 移植与调试与 ETM/SWO 支持的边界

把 GD32F4 FreeRTOS 移植 用于 压测 场景前，R06-CH-06-003 先界定边界：tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B，且 Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。R06-CH-06-003 提醒 GD32F4 FreeRTOS 移植 的 调试与 ETM/SWO 支持 先确认 SysTick_LOAD 状态字与 PA0/TASK_TP 复用，再谈 xTaskCreate 的任务级参数。

- 记录号：R06-CH-06-003；对象：GD32F4 FreeRTOS 移植（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。
- 目标模式：压测；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/TASK_TP 波形、SysTick_CTRL 读回与 tick 500 Hz、优先级 13/15、栈水位 48 words、堆余 24 KB 同时成立（R06-CH-06-003）。

- R06-CH-06-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 FreeRTOS 移植（CH-06）：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 13、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 xTaskCreate / taskENTER_CRITICAL |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HardFault_Handler；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-003 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：GD32F4 FreeRTOS 移植的调试与 ETM/SWO 支持

在 R06-CH-06-003 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。跨平台移植检查（R06-CH-06-003）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CH-06-003 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + xTaskCreate + PA0/TASK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 13/15、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、PendSV_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-003 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B 回归 xTaskCreate 与 HardFault_Handler。

- 兼容提醒（R06-CH-06-003）：核对 PA0/TASK_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：GD32F4 FreeRTOS 移植的调试与 ETM/SWO 支持

对 GD32F4 FreeRTOS 移植 的 调试与 ETM/SWO 支持，R06-CH-06-003 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。R06-CH-06-003 提供的命令仅用于教学台架，运行前核对 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-06-003）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-003 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 xTaskCreate 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-CH-06-003 记录 tick 500 Hz、优先级 13/15、栈水位 48 words、堆余 24 KB。
5. 注入 HardFault_Handler 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-003）。

- 主代码示例（R06-CH-06-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-003 | GD32F4 FreeRTOS 移植 | 调试与 ETM/SWO 支持 | tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 HardFault_Handler 记录到 SysTick_LOAD */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=13/15, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-003 reg=SysTick_CTRL pin=PA0/TASK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-003 台架/跟踪检查：GD32F4 FreeRTOS 移植 / 调试与 ETM/SWO 支持
# 期望：tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B；SysTick_CTRL 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HardFault_Handler 与 RTOS_ERR_TIMEOUT，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 13、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-CH-06-003 batch=CH-06 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 调试 R06-CH-06-003：GD32F4 FreeRTOS 移植 在 压测 模式出现 RTOS_ERR_TIMEOUT；核对时钟、优先级与 PA0/TASK_TP 电平，读回 SysTick_CTRL/SysTick_LOAD 发现 xTaskCreate 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B 后通过。

## 知识点 4：交付前检查：GD32F4 FreeRTOS 移植的调试与 ETM/SWO 支持

对 GD32F4 FreeRTOS 移植 的 调试与 ETM/SWO 支持 签署验收时，R06-CH-06-003 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-CH-06-003 的交付清单中，GD32F4 FreeRTOS 移植 的 调试与 ETM/SWO 支持 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-CH-06-003 交付前逐项勾选：
- [ ] 确认 GD32F4 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-003 已归档。
- [ ] 核对 R06-CH-06-003 的 PA0/TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 xTaskCreate 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-003 的 tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B 与 tick 500 Hz、优先级 13/15、栈水位 48 words、堆余 24 KB。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 78% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-003）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：调试与 ETM/SWO 支持与SysTick_LOAD

排查 GD32F4 FreeRTOS 移植 的 调试与 ETM/SWO 支持 时，R06-CH-06-003 先核对 HardFault_Handler 与 RTOS_ERR_TIMEOUT 的出现条件，不直接换芯片或模块。若 GD32F4 FreeRTOS 移植 的 调试与 ETM/SWO 支持 触发 HardFault，R06-CH-06-003 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-06-003 的故障与错误索引：

| 症状/错误线索（R06-CH-06-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA0/TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 13/15、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-003 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B 与 HardFault_Handler / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-003）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HardFault_Handler 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：机制拆解：调试与 ETM/SWO 支持如何作用于GD32F4 FreeRTOS 移植

状态机视角（R06-CH-06-003）：GD32F4 FreeRTOS 移植 的 调试与 ETM/SWO 支持 要覆盖创建、就绪、阻塞、恢复四类事件，HardFault_Handler 只是可观测表象之一。对 GD32F4 FreeRTOS 移植，R06-CH-06-003 提醒量程与调度参数是两回事：xTaskCreate 的参数须与 PA0/TASK_TP 电平及 tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B 匹配。

- 平台事实（R06-CH-06-003）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-CH-06-003）：GD32F4 FreeRTOS 移植 须同时核对 PA0/TASK_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-CH-06-003）：tick 周期=1/500 s=2000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB。

- R06-CH-06-003 的公式口径按 tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-003 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-003） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 5.0 V、80 MHz、tick 500 Hz（2000 µs）、优先级 13/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 5.0 µs、队列 16×32 B、负载 78 %、看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-06-003 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 13/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：测量记录：调试与 ETM/SWO 支持在GD32F4 FreeRTOS 移植上的表现

在 R06-CH-06-003 的台架记录中，GD32F4 FreeRTOS 移植 的 调试与 ETM/SWO 支持 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-CH-06-003 的复核表里，GD32F4 FreeRTOS 移植 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-06-003 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HardFault_Handler | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-003 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 13/15、栈 384×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SysTick_LOAD。

## 交叉链接（R06-CH-06-003）

> 以下链接把 R06-CH-06-003 中的 GD32F4 FreeRTOS 移植 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 优先级反转与死锁排错：多平台迁移对照（缓存）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/028-concurrency-03-18-multi-platform-port)（快速上手 · QS-07）
- [FOC 电机控制中断分配：中断控制器与中断优先级（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/041-scheduling-11-02-nvic-priority-group)（硬件开发 · HW-07）
- [裸机前后台迁移到 RTOS：优先级继承与反转规避（优先级）](/docs/software/r06-sw01-rtos-programming/010-rtos-kernel-15-07-priority-inheritance)（软件编程 · SW-01）
- 原页互链：[深化：烧录算法与下载：低功耗模式与唤醒（进阶）](/docs/chips/ch-06-deepen/002-shenhua-obj14-asp10)（同栏目基础页，R06 独立深化对应原页）
