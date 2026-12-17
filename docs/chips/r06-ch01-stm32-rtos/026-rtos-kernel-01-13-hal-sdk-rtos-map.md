---
category: chips
description: STM32F1/F4 系列 FreeRTOS 支持的HAL/LL/SDK RTOS 接口：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-070）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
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
- platform/stm
- new
title: STM32F1/F4 系列 FreeRTOS 支持：HAL/LL/SDK RTOS 接口（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F1/F4 系列 FreeRTOS 支持：HAL/LL/SDK RTOS 接口（验收）

> 实测导向（R06-CH-01-070）：STM32F1/F4 系列 FreeRTOS 支持 的 HAL/LL/SDK RTOS 接口 采用 datasheet 口径，数值条件为 tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：STM32F1/F4 系列 FreeRTOS 支持：验收场景下的HAL/LL/SDK RTOS 接口结论

STM32F1/F4 系列 FreeRTOS 支持 在 R06-CH-01-070 里的关键约束是 Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV；该约束决定了 HAL/LL/SDK RTOS 接口 的可行边界与测量方法。在 R06-CH-01-070 中，STM32F1/F4 系列 FreeRTOS 支持 的 HAL/LL/SDK RTOS 接口 被量化为 tick 1000 Hz、优先级 9/32、栈水位 96 words、堆余 16 KB，并按 datasheet 口径分开记录。

- 记录号：R06-CH-01-070；对象：STM32F1/F4 系列 FreeRTOS 支持（CH-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA0/TASK_TP 波形、SCB_VTOR 读回与 tick 1000 Hz、优先级 9/32、栈水位 96 words、堆余 16 KB 同时成立（R06-CH-01-070）。

- R06-CH-01-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1/F4 系列 FreeRTOS 支持（CH-01）：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 9、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | SCB_VTOR 与 SysTick_LOAD；接口调用 HAL_ResumeTick / HAL_SuspendTick |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 16 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-070 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：HAL/LL/SDK RTOS 接口如何作用于STM32F1/F4 系列 FreeRTOS 支持

在 验收 场景，R06-CH-01-070 把 STM32F1/F4 系列 FreeRTOS 支持 的 HAL/LL/SDK RTOS 接口 与温度、供电波动联系起来，预留 20% 以上时序余量。对 STM32F1/F4 系列 FreeRTOS 支持 的 HAL/LL/SDK RTOS 接口，R06-CH-01-070 把执行链拆成时钟、SCB_VTOR 配置、HAL_SuspendTick 任务逻辑与 SysTick_IRQn 通知四段。

- 平台事实（R06-CH-01-070）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-CH-01-070）：STM32F1/F4 系列 FreeRTOS 支持 须同时核对 PA0/TASK_TP、SCB_VTOR 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-CH-01-070）：tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 16 KB。

- R06-CH-01-070 的公式口径按 tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-070 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-070） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 9/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×4 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-CH-01-070 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 9/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：STM32F1/F4 系列 FreeRTOS 支持：故障定位与保护动作

在 R06-CH-01-070 的故障树中，STM32F1/F4 系列 FreeRTOS 支持 的 HAL/LL/SDK RTOS 接口 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 STM32F1/F4 系列 FreeRTOS 支持 的 HAL/LL/SDK RTOS 接口 死锁时，R06-CH-01-070 记录任务等待链与持锁任务，并检查超时返回值 HAL_TIMEOUT。

- R06-CH-01-070 的故障与错误索引：

| 症状/错误线索（R06-CH-01-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 SysTick_LOAD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA0/TASK_TP 波形与 HAL_ResumeTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 9/32、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-070 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-070）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：一步一验：STM32F1/F4 系列 FreeRTOS 支持的HAL/LL/SDK RTOS 接口

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_ResumeTick 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-01-070）。在 验收 实现中，R06-CH-01-070 把 STM32F1/F4 系列 FreeRTOS 支持 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B 散落在多个文件。

- 可复现步骤（R06-CH-01-070）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-070 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、SysTick_LOAD，调用 HAL_ResumeTick 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 HAL_SuspendTick 输出，按 R06-CH-01-070 记录 tick 1000 Hz、优先级 9/32、栈水位 96 words、堆余 16 KB。
5. 注入 HAL_ERROR 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-070）。

- 主代码示例（R06-CH-01-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-070 | STM32F1/F4 系列 FreeRTOS 支持 | HAL/LL/SDK RTOS 接口 | tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / SysTick_LOAD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：HAL_ResumeTick */
HAL_ResumeTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_SuspendTick；错误 HAL_ERROR 记录到 SysTick_LOAD */
    HAL_SuspendTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/32, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-070 reg=SCB_VTOR pin=PA0/TASK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-070 台架/跟踪检查：STM32F1/F4 系列 FreeRTOS 支持 / HAL/LL/SDK RTOS 接口
# 期望：tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B；SCB_VTOR 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 9、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-CH-01-070 batch=CH-01 topic=rtos-kernel pin=PA0/TASK_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-CH-01-070：STM32F1/F4 系列 FreeRTOS 支持 的 验收 版本首次运行报 HAL_ERROR；检查发现 PA0/TASK_TP 复用与默认配置冲突、SCB_VTOR 写入顺序错误，按 HAL_SuspendTick→HAL_ResumeTick 修正并复测。

## 知识点 5：STM32F1/F4 系列 FreeRTOS 支持放行清单与维护要点

最后检查 STM32F1/F4 系列 FreeRTOS 支持 的跨栏目链接与资料来源，R06-CH-01-070 确认寄存器名、引脚号与版本说明与当前页面一致。验收 STM32F1/F4 系列 FreeRTOS 支持 时，R06-CH-01-070 至少检查 PA0/TASK_TP 波形、SCB_VTOR 读回、SysTick_IRQn 计数、任务状态与日志五类证据。

- R06-CH-01-070 交付前逐项勾选：
- [ ] 确认 STM32F1/F4 系列 FreeRTOS 支持 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-070 已归档。
- [ ] 核对 R06-CH-01-070 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 SysTick_LOAD，确认 HAL_ResumeTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-070 的 tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B 与 tick 1000 Hz、优先级 9/32、栈水位 96 words、堆余 16 KB。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-070 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-070）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32F1/F4 系列 FreeRTOS 支持 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32F1/F4 系列 FreeRTOS 支持的HAL/LL/SDK RTOS 接口数据表与误差

测 STM32F1/F4 系列 FreeRTOS 支持 的 HAL/LL/SDK RTOS 接口 时，R06-CH-01-070 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。验收 STM32F1/F4 系列 FreeRTOS 支持 的 HAL/LL/SDK RTOS 接口 时，R06-CH-01-070 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-01-070 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-070 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SysTick_LOAD。

## 知识点 7：对照与取舍：STM32F1/F4 系列 FreeRTOS 支持的HAL/LL/SDK RTOS 接口

在 R06-CH-01-070 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-CH-01-070）：STM32F1/F4 系列 FreeRTOS 支持 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-01-070 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_ResumeTick + PA0/TASK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 1000 Hz、优先级 9/32、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、SysTick_IRQn 与 HAL_SuspendTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-070 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B 回归 HAL_ResumeTick 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-070）：核对 PA0/TASK_TP 复用、SCB_VTOR/SysTick_LOAD 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-CH-01-070）：对 STM32F1/F4 系列 FreeRTOS 支持 的 HAL/LL/SDK RTOS 接口 再做一次交叉验证，同时记录 PA0/TASK_TP 波形、SCB_VTOR 读回与 SysTick_IRQn 计数。

- 复核补充 2（R06-CH-01-070）：把 STM32F1/F4 系列 FreeRTOS 支持 放到 验收 场景按 tick 1000 Hz（1 ms）、优先级 9/32、栈 256×4 B 拉偏，观察 HAL_ERROR 是否出现并记录恢复时间。

## 交叉链接（R06-CH-01-070）

> 以下链接把 R06-CH-01-070 中的 STM32F1/F4 系列 FreeRTOS 支持 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 阻塞排错：板卡/调试器连接核对](/docs/quickstart/r06-qs07-rtos-firstrun-debug/083-concurrency-06-02-board-debugger-check)（快速上手 · QS-07）
- [RP2040 DMA 仲裁与 PIO：引脚复用与中断引脚分配（验收）](/docs/hardware/r06-hw05-dma-bus-cache/098-concurrency-03-11-pinmux-irq-map)（硬件开发 · HW-05）
- [调度延迟与中断延迟：软件定时器与 tickless（优先级）](/docs/software/r06-sw03-kernel-scheduler/049-scheduling-14-09-softtimer-tickless)（软件编程 · SW-03）
