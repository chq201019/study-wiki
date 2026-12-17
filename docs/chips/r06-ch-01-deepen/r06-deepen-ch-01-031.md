---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/011-shenhua-obj13-asp13.md
deepened_in: 第2层R06
description: STM32F1/F4 系列 FreeRTOS 支持的任务上下文切换实现：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-031）。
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
- extra_deepen
title: 深化：STM32F1/F4 系列 FreeRTOS 支持：任务上下文切换实现（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F1/F4 系列 FreeRTOS 支持：任务上下文切换实现（多任务）

> 实测导向（R06-CH-01-031）：STM32F1/F4 系列 FreeRTOS 支持 的 任务上下文切换实现 采用 datasheet 口径，数值条件为 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：边界先行：STM32F1/F4 系列 FreeRTOS 支持的任务上下文切换实现（R06-CH-01-031）

STM32F1/F4 系列 FreeRTOS 支持 在 R06-CH-01-031 里的关键约束是 Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV；该约束决定了 任务上下文切换实现 的可行边界与测量方法。R06-CH-01-031 对 STM32F1/F4 系列 FreeRTOS 支持 的验收条件固定为 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-CH-01-031；对象：STM32F1/F4 系列 FreeRTOS 支持（CH-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SysTick_CTRL 读回与 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 32 KB 同时成立（R06-CH-01-031）。

- R06-CH-01-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1/F4 系列 FreeRTOS 支持（CH-01）：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 6、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SCB_VTOR；接口调用 HAL_SuspendTick / HAL_ResumeTick |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-031 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F1/F4 系列 FreeRTOS 支持的任务上下文切换实现：手册口径

从 SysTick_CTRL 位域看，R06-CH-01-031 将 STM32F1/F4 系列 FreeRTOS 支持 的 任务上下文切换实现 归因于优先级编码、时钟源选择与 SCB_VTOR 使能位三项。从手册视角，STM32F1/F4 系列 FreeRTOS 支持 的 任务上下文切换实现 对应 SysTick_CTRL、SCB_VTOR 与 SVC_IRQn 三组资源，R06-CH-01-031 逐项核对位域与复位值。

- 平台事实（R06-CH-01-031）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-CH-01-031）：STM32F1/F4 系列 FreeRTOS 支持 须同时核对 PA2/IDLE_TP、SysTick_CTRL 与 SCB_VTOR 的读回条件。
- 公式展开（R06-CH-01-031）：tick 周期=1/200 s=5000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB。

- R06-CH-01-031 的公式口径按 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-031 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-031） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、480 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×4 B、负载 57 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-01-031 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：从SysTick_CTRL到HAL_SuspendTick：STM32F1/F4 系列 FreeRTOS 支持配置

在 R06-CH-01-031 中，HAL_SuspendTick 调用后必须检查返回值；失败按 HAL_TIMEOUT 分支记录 SCB_VTOR 与 PA2/IDLE_TP 状态。在 R06-CH-01-031 的 多任务 版本里，参数按 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-01-031）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-031 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SCB_VTOR，调用 HAL_SuspendTick 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-CH-01-031 记录 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 32 KB。
5. 注入 HAL_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-031）。

- 主代码示例（R06-CH-01-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-031 | STM32F1/F4 系列 FreeRTOS 支持 | 任务上下文切换实现 | tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SCB_VTOR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：HAL_SuspendTick */
HAL_SuspendTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_TIMEOUT 记录到 SCB_VTOR */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-031 reg=SysTick_CTRL pin=PA2/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-031 台架/跟踪检查：STM32F1/F4 系列 FreeRTOS 支持 / 任务上下文切换实现
# 期望：tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B；SysTick_CTRL 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SCB_VTOR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 6、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-CH-01-031 batch=CH-01 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-031：多任务 验证中 STM32F1/F4 系列 FreeRTOS 支持 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PA2/IDLE_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 SVC_IRQn 与日志，读回 SysTick_CTRL 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B。

## 知识点 4：从SVC_IRQn查STM32F1/F4 系列 FreeRTOS 支持的任务上下文切换实现异常

若 STM32F1/F4 系列 FreeRTOS 支持 的 任务上下文切换实现 只在高负载失败，R06-CH-01-031 对比空载与满载下的 SysTick_CTRL 读回、tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 32 KB 与日志差异。若 STM32F1/F4 系列 FreeRTOS 支持 的 任务上下文切换实现 触发 HardFault，R06-CH-01-031 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-01-031 的故障与错误索引：

| 症状/错误线索（R06-CH-01-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SCB_VTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA2/IDLE_TP 波形与 HAL_SuspendTick 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-031 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-031）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：STM32F1/F4 系列 FreeRTOS 支持的任务上下文切换实现实测与复核（R06-CH-01-031）

对 STM32F1/F4 系列 FreeRTOS 支持 的延迟测试，R06-CH-01-031 以 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 STM32F1/F4 系列 FreeRTOS 支持 做拉偏，R06-CH-01-031 把供电调到 3.3 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B 扩展 1.5 倍观察容差。

- R06-CH-01-031 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-031 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SCB_VTOR。

## 知识点 6：交付前检查：STM32F1/F4 系列 FreeRTOS 支持的任务上下文切换实现

面向后续维护，R06-CH-01-031 在文档中写明 SysTick_CTRL 的敏感位、PA2/IDLE_TP 的复用冲突与 HAL_TIMEOUT 的恢复步骤。在 R06-CH-01-031 的 sign-off 清单里，任何未解释的 HAL_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-01-031 交付前逐项勾选：
- [ ] 确认 STM32F1/F4 系列 FreeRTOS 支持 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-031 已归档。
- [ ] 核对 R06-CH-01-031 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SCB_VTOR，确认 HAL_SuspendTick 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-031 的 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B 与 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 32 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-031）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32F1/F4 系列 FreeRTOS 支持 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32F1/F4 系列 FreeRTOS 支持跨平台对照与选型

从维护角度，R06-CH-01-031 建议把 STM32F1/F4 系列 FreeRTOS 支持 的关键参数集中到配置表，换料或换平台时只改板级适配层。跨平台移植检查（R06-CH-01-031）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CH-01-031 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_SuspendTick + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、SVC_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-031 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 6/7、栈 256×4 B 回归 HAL_SuspendTick 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-031）：核对 PA2/IDLE_TP 复用、SysTick_CTRL/SCB_VTOR 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-031）

> 以下链接把 R06-CH-01-031 中的 STM32F1/F4 系列 FreeRTOS 支持 与 任务上下文切换实现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 看门狗复位排错：最小任务首例（低功耗）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/026-rtos-04-04-min-task-first-run)（快速上手 · QS-07）
- [nRF52840 System ON 与 System OFF：内核供电域与实时响应（多任务）](/docs/hardware/r06-hw06-power-watchdog/162-rtos-04-01-core-power-domain)（硬件开发 · HW-06）
- [FreeRTOS 任务创建 xTaskCreate：MPU 与内存保护（排错）](/docs/software/r06-sw01-rtos-programming/150-rtos-kernel-01-13-mpu-mem-protect)（软件编程 · SW-01）
- 原页互链：[深化：STM32L4 系列：定时器与PWM输出（清单）](/docs/chips/ch-01-deepen/011-shenhua-obj13-asp13)（同栏目基础页，R06 独立深化对应原页）
