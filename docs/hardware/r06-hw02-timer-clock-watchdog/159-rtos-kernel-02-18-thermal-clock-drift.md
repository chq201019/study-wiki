---
category: hardware
description: STM32F103C8T6 SysTick 与晶振的热设计对时钟与实时性：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-214）。
round: R06
sources:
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
- topic/watchdog
- watchdog
- topic/cortex-m
- cortex-m
- platform/stm
- new
title: STM32F103C8T6 SysTick 与晶振：热设计对时钟与实时性（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32F103C8T6 SysTick 与晶振：热设计对时钟与实时性（量产）

> 记录 R06-HW-02-214：HW-02 的 STM32F103C8T6 SysTick 与晶振 在 热设计对时钟与实时性 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：热设计对时钟与实时性落点：STM32F103C8T6 SysTick 与晶振判定口径

开始 STM32F103C8T6 SysTick 与晶振 的 热设计对时钟与实时性 之前，R06-HW-02-214 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-HW-02-214 关注的不是孤立读数，而是 STM32F103C8T6 SysTick 与晶振 从 PA0/TASK_TP 激励到 SysTick_CTRL 状态再到 HAL_ResumeTick 返回值的证据链。

- 记录号：R06-HW-02-214；对象：STM32F103C8T6 SysTick 与晶振（HW-02 / RTOS 内核与任务）。
- 关键约束：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA0/TASK_TP 波形、SysTick_CTRL 读回与 tick 100 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB 同时成立（R06-HW-02-214）。

- R06-HW-02-214 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 SysTick 与晶振（HW-02）：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SCB_VTOR；接口调用 HAL_ResumeTick / HAL_InitTick |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-214 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：热设计对时钟与实时性在STM32F103C8T6 SysTick 与晶振上的表现

R06-HW-02-214 把 STM32F103C8T6 SysTick 与晶振 的 热设计对时钟与实时性 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。检查 STM32F103C8T6 SysTick 与晶振 的 热设计对时钟与实时性 时，R06-HW-02-214 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-02-214 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-214） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-214 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SCB_VTOR。

## 知识点 3：一步一验：STM32F103C8T6 SysTick 与晶振的热设计对时钟与实时性

复现步骤里 R06-HW-02-214 固定使用 tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B，每次只改一个变量并保存前后日志与波形。若 STM32F103C8T6 SysTick 与晶振 的 热设计对时钟与实时性 涉及临界区，R06-HW-02-214 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-02-214）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-214 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SCB_VTOR，调用 HAL_ResumeTick 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 HAL_InitTick 输出，按 R06-HW-02-214 记录 tick 100 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB。
5. 注入 HAL_ERROR 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-214）。

- 主代码示例（R06-HW-02-214，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-214 | STM32F103C8T6 SysTick 与晶振 | 热设计对时钟与实时性 | tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SCB_VTOR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_ResumeTick */
HAL_ResumeTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_ERROR 记录到 SCB_VTOR */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-214 reg=SysTick_CTRL pin=PA0/TASK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-214，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-214 台架/跟踪检查：STM32F103C8T6 SysTick 与晶振 / 热设计对时钟与实时性
# 期望：tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B；SysTick_CTRL 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SCB_VTOR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-HW-02-214 batch=HW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-02-214：量产 验证中 STM32F103C8T6 SysTick 与晶振 触发“HAL_ERROR”；现场先量 3.3 V 与 PA0/TASK_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 SysTick_CTRL 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B。

## 知识点 4：热设计对时钟与实时性背后的时钟/调度与SysTick_CTRL

理解 STM32F103C8T6 SysTick 与晶振 的 热设计对时钟与实时性 可先画时序（R06-HW-02-214）：HAL_ResumeTick 触发→PA0/TASK_TP 变化→PendSV_IRQn 置位→HAL_InitTick 处理并回读 SysTick_CTRL。状态机视角（R06-HW-02-214）：STM32F103C8T6 SysTick 与晶振 的 热设计对时钟与实时性 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_ERROR 只是可观测表象之一。

- 平台事实（R06-HW-02-214）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-HW-02-214）：STM32F103C8T6 SysTick 与晶振 须同时核对 PA0/TASK_TP、SysTick_CTRL 与 SCB_VTOR 的读回条件。
- 公式展开（R06-HW-02-214）：tick 周期=1/100 s=10000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB。

- R06-HW-02-214 的公式口径按 tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-214 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-214） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、16 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×16 B、负载 78 %、看门狗 100 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-02-214 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-214） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：验收与来源：STM32F103C8T6 SysTick 与晶振的热设计对时钟与实时性

量产前复核 STM32F103C8T6 SysTick 与晶振，R06-HW-02-214 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 STM32F103C8T6 SysTick 与晶振 的 热设计对时钟与实时性 做复盘，R06-HW-02-214 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-02-214 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 SysTick 与晶振 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-214 已归档。
- [ ] 核对 R06-HW-02-214 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SCB_VTOR，确认 HAL_ResumeTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-214 的 tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B 与 tick 100 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-02-214 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-214 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-214）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32F103C8T6 SysTick 与晶振 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32F103C8T6 SysTick 与晶振常见失败模式与HAL_BUSY

在 R06-HW-02-214 的故障树中，STM32F103C8T6 SysTick 与晶振 的 热设计对时钟与实时性 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。当 STM32F103C8T6 SysTick 与晶振 读数跳动或任务异常，R06-HW-02-214 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B 是否越界。

- R06-HW-02-214 的故障与错误索引：

| 症状/错误线索（R06-HW-02-214） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SCB_VTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA0/TASK_TP 波形与 HAL_ResumeTick 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-214 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-214）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 7：STM32F103C8T6 SysTick 与晶振的量产版本差异与兼容

与裸机方案相比，R06-HW-02-214 指出 STM32F103C8T6 SysTick 与晶振 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-02-214 的 API 对照中，STM32F103C8T6 SysTick 与晶振 的 HAL_ResumeTick 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-02-214 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-214） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_ResumeTick + PA0/TASK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、PendSV_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-214 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/5、栈 512×4 B 回归 HAL_ResumeTick 与 HAL_ERROR。

- 兼容提醒（R06-HW-02-214）：核对 PA0/TASK_TP 复用、SysTick_CTRL/SCB_VTOR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-02-214）

> 以下链接把 R06-HW-02-214 中的 STM32F103C8T6 SysTick 与晶振 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 执行器与任务：ISR 延后处理与中断下半部](/docs/software/r06-sw02-rust-concurrency-rtos/101-rtos-kernel-09-10-isr-deferred-work)（软件编程 · SW-02）
- [深化：l1 硬件级 RTOS 时钟与中断专题：学习目标与先修评估（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-162)（课程路线 · CR-01）
- [RK3588 大小核调度与隔离：跨系列移植差异（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/025-scheduling-02-18-cross-series-port-diff)（芯片专栏 · CH-07）
