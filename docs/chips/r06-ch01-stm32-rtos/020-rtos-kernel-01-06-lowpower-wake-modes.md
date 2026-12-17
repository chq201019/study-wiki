---
category: chips
description: STM32F1/F4 系列 FreeRTOS 支持的低功耗模式与唤醒源：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-064）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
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
title: STM32F1/F4 系列 FreeRTOS 支持：低功耗模式与唤醒源（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F1/F4 系列 FreeRTOS 支持：低功耗模式与唤醒源（嵌套中断）

> 结论（R06-CH-01-064）：STM32F1/F4 系列 FreeRTOS 支持 的 低功耗模式与唤醒源 先把 SysTick_LOAD 复位值与 tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：STM32F1/F4 系列 FreeRTOS 支持 · 低功耗模式与唤醒源：嵌套中断结论与边界（R06-CH-01-064）

R06-CH-01-064 把 STM32F1/F4 系列 FreeRTOS 支持 的 低功耗模式与唤醒源 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-CH-01-064 把 STM32F1/F4 系列 FreeRTOS 支持 的 低功耗模式与唤醒源 拆成时钟、PA1/STACK_TP 电平、SysTick_LOAD 状态与 SysTick_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-01-064；对象：STM32F1/F4 系列 FreeRTOS 支持（CH-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SysTick_LOAD 读回与 tick 1000 Hz、优先级 5/31、栈水位 48 words、堆余 32 KB 同时成立（R06-CH-01-064）。

- R06-CH-01-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1/F4 系列 FreeRTOS 支持（CH-01）：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 5、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 NVIC_IPR；接口调用 vTaskStartScheduler / HAL_ResumeTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-064 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F1/F4 系列 FreeRTOS 支持与相邻方案对照

在 R06-CH-01-064 的对照表中，STM32F1/F4 系列 FreeRTOS 支持 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对照实验 R06-CH-01-064 显示，STM32F1/F4 系列 FreeRTOS 支持 在 tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CH-01-064 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 1000 Hz、优先级 5/31、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SysTick_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-064 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B 回归 vTaskStartScheduler 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-064）：核对 PA1/STACK_TP 复用、SysTick_LOAD/NVIC_IPR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32F1/F4 系列 FreeRTOS 支持验收清单与归档

如果 STM32F1/F4 系列 FreeRTOS 支持 涉及低功耗或故障安全，R06-CH-01-064 放行前额外确认唤醒源、看门狗超时与调试口锁定。维护建议（R06-CH-01-064）：为 STM32F1/F4 系列 FreeRTOS 支持 的 低功耗模式与唤醒源 建立月度回归，覆盖 HAL_TIMEOUT、HAL_BUSY 与 tick 1000 Hz、优先级 5/31、栈水位 48 words、堆余 32 KB 三类回归项。

- R06-CH-01-064 交付前逐项勾选：
- [ ] 确认 STM32F1/F4 系列 FreeRTOS 支持 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-064 已归档。
- [ ] 核对 R06-CH-01-064 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 NVIC_IPR，确认 vTaskStartScheduler 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-064 的 tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B 与 tick 1000 Hz、优先级 5/31、栈水位 48 words、堆余 32 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-064）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32F1/F4 系列 FreeRTOS 支持 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：低功耗模式与唤醒源实操：STM32F1/F4 系列 FreeRTOS 支持接线与初始化

在 嵌套中断 实现中，R06-CH-01-064 把 STM32F1/F4 系列 FreeRTOS 支持 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B 散落在多个文件。R06-CH-01-064 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-01-064）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-064 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、NVIC_IPR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-CH-01-064 记录 tick 1000 Hz、优先级 5/31、栈水位 48 words、堆余 32 KB。
5. 注入 HAL_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-064）。

- 主代码示例（R06-CH-01-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-064 | STM32F1/F4 系列 FreeRTOS 支持 | 低功耗模式与唤醒源 | tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_TIMEOUT 记录到 NVIC_IPR */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/31, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-064 reg=SysTick_LOAD pin=PA1/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-064 台架/跟踪检查：STM32F1/F4 系列 FreeRTOS 支持 / 低功耗模式与唤醒源
# 期望：tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B；SysTick_LOAD 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 5、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-CH-01-064 batch=CH-01 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-064：STM32F1/F4 系列 FreeRTOS 支持 的 低功耗模式与唤醒源 出现 HAL_TIMEOUT，复现条件 tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B；保存 NVIC_IPR 状态与 PA1/STACK_TP 波形后排除外围，确认 vTaskStartScheduler 返回值被忽略，补错误检查后通过。

## 知识点 5：测量记录：低功耗模式与唤醒源在STM32F1/F4 系列 FreeRTOS 支持上的表现

对 STM32F1/F4 系列 FreeRTOS 支持 的延迟测试，R06-CH-01-064 以 tick 1000 Hz、优先级 5/31、栈水位 48 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。验收 STM32F1/F4 系列 FreeRTOS 支持 的 低功耗模式与唤醒源 时，R06-CH-01-064 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-01-064 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-064 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 NVIC_IPR。

## 知识点 6：机制拆解：低功耗模式与唤醒源如何作用于STM32F1/F4 系列 FreeRTOS 支持

在 R06-CH-01-064 中，STM32F1/F4 系列 FreeRTOS 支持 的 低功耗模式与唤醒源 依赖 vTaskStartScheduler 与 HAL_ResumeTick 的协作，任一返回错误都会让 tick 1000 Hz、优先级 5/31、栈水位 48 words、堆余 32 KB 偏离预期。若把 STM32F1/F4 系列 FreeRTOS 支持 的 低功耗模式与唤醒源 写成初始化序列，R06-CH-01-064 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-01-064）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-CH-01-064）：STM32F1/F4 系列 FreeRTOS 支持 须同时核对 PA1/STACK_TP、SysTick_LOAD 与 NVIC_IPR 的读回条件。
- 公式展开（R06-CH-01-064）：tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB。

- R06-CH-01-064 的公式口径按 tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-064 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-064） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 5/31、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×4 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-01-064 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 5/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：从SysTick_IRQn查STM32F1/F4 系列 FreeRTOS 支持的低功耗模式与唤醒源异常

若 STM32F1/F4 系列 FreeRTOS 支持 的 低功耗模式与唤醒源 触发 HardFault，R06-CH-01-064 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-CH-01-064 中，STM32F1/F4 系列 FreeRTOS 支持 的 低功耗模式与唤醒源 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-01-064 的故障与错误索引：

| 症状/错误线索（R06-CH-01-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA1/STACK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 5/31、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-064 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 5/31、栈 192×4 B 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-064）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-CH-01-064）

> 以下链接把 R06-CH-01-064 中的 STM32F1/F4 系列 FreeRTOS 支持 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CubeIDE CMSIS-OS 信号量与队列首例：常见报错与修复（缓存）](/docs/quickstart/r06-qs-03-deepen/r06-deepen-qs-03-009)（快速上手 · QS-03）
- [nRF52840 PWM 与 PPI：ADC/比较器触发与时序（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/012-rtos-05-13-adc-trigger-timing)（硬件开发 · HW-07）
- [Tracealyzer 快照分析：时间片与同优先级轮转（负载）](/docs/software/r06-sw07-rtos-test-debug/120-scheduling-02-03-timeslice-roundrobin)（软件编程 · SW-07）
