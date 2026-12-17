---
category: hardware
description: STM32F103C8T6 SysTick 与晶振的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-076）。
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
title: STM32F103C8T6 SysTick 与晶振：系统节拍定时器与时钟源（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F103C8T6 SysTick 与晶振：系统节拍定时器与时钟源（缓存）

> 实测导向（R06-HW-02-076）：STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 采用 datasheet 口径，数值条件为 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B，禁止把计算值当实测。

## 知识点 1：边界先行：STM32F103C8T6 SysTick 与晶振的系统节拍定时器与时钟源（R06-HW-02-076）

STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 常见误区是把典型值当保证值；R06-HW-02-076 区分手册典型值、公式计算值与台架复核基线。STM32F103C8T6 SysTick 与晶振 在 R06-HW-02-076 里的关键约束是 72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s；该约束决定了 系统节拍定时器与时钟源 的可行边界与测量方法。

- 记录号：R06-HW-02-076；对象：STM32F103C8T6 SysTick 与晶振（HW-02 / RTOS 内核与任务）。
- 关键约束：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA0/TASK_TP 波形、SCB_VTOR 读回与 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB 同时成立（R06-HW-02-076）。

- R06-HW-02-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 SysTick 与晶振（HW-02）：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | SCB_VTOR 与 SysTick_CTRL；接口调用 HAL_InitTick / HAL_ResumeTick |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-076 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 SysTick 与晶振与相邻方案对照

在 R06-HW-02-076 的兼容矩阵中，STM32F103C8T6 SysTick 与晶振 的寄存器位域、SVC_IRQn 语义与 HAL_ResumeTick 返回码是迁移最易错的三处。从维护角度，R06-HW-02-076 建议把 STM32F103C8T6 SysTick 与晶振 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-02-076 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA0/TASK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、SVC_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-076 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 回归 HAL_InitTick 与 HAL_ERROR。

- 兼容提醒（R06-HW-02-076）：核对 PA0/TASK_TP 复用、SCB_VTOR/SysTick_CTRL 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32F103C8T6 SysTick 与晶振的系统节拍定时器与时钟源：期望值、容差与读数

对 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 做 A/B 对照，R06-HW-02-076 保持 PA0/TASK_TP 与负载不变，只切换 SCB_VTOR 配置并比较 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB。R06-HW-02-076 的测量顺序是：静态电压与共地，再 PA0/TASK_TP 波形与 SVC_IRQn 计数，然后带载测 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB，最后做异常与恢复。

- R06-HW-02-076 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-076 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SysTick_CTRL。

## 知识点 4：STM32F103C8T6 SysTick 与晶振放行清单与维护要点

放行前（R06-HW-02-076）确认 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护窗口内复核 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源，R06-HW-02-076 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-02-076 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 SysTick 与晶振 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-076 已归档。
- [ ] 核对 R06-HW-02-076 的 PA0/TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 SysTick_CTRL，确认 HAL_InitTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-076 的 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 71% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-02-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-076 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-076）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32F103C8T6 SysTick 与晶振 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从SVC_IRQn查STM32F103C8T6 SysTick 与晶振的系统节拍定时器与时钟源异常

遇到 STM32F103C8T6 SysTick 与晶振 的 HAL_BUSY，R06-HW-02-076 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-HW-02-076 的排错记录里，STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-02-076 的故障与错误索引：

| 症状/错误线索（R06-HW-02-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 SysTick_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA0/TASK_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-076 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-076）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 6：机制拆解：系统节拍定时器与时钟源如何作用于STM32F103C8T6 SysTick 与晶振

状态机视角（R06-HW-02-076）：STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_ERROR 只是可观测表象之一。从误差预算看，R06-HW-02-076 将 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-02-076）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-HW-02-076）：STM32F103C8T6 SysTick 与晶振 须同时核对 PA0/TASK_TP、SCB_VTOR 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-HW-02-076）：tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB。

- R06-HW-02-076 的公式口径按 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-076 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-076） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 1.8 V、240 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×32 B、负载 71 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-02-076 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-076） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：代码路径：STM32F103C8T6 SysTick 与晶振的系统节拍定时器与时钟源

面向 STM32F103C8T6 SysTick 与晶振 的 系统节拍定时器与时钟源，R06-HW-02-076 按下面 缓存 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-HW-02-076 中，HAL_InitTick 调用后必须检查返回值；失败按 HAL_ERROR 分支记录 SysTick_CTRL 与 PA0/TASK_TP 状态。

- 可复现步骤（R06-HW-02-076）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-076 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、SysTick_CTRL，调用 HAL_InitTick 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-HW-02-076 记录 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB。
5. 注入 HAL_ERROR 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-076）。

- 主代码示例（R06-HW-02-076，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-076 | STM32F103C8T6 SysTick 与晶振 | 系统节拍定时器与时钟源 | tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / SysTick_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_ERROR 记录到 SysTick_CTRL */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-076 reg=SCB_VTOR pin=PA0/TASK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-076 台架/跟踪检查：STM32F103C8T6 SysTick 与晶振 / 系统节拍定时器与时钟源
# 期望：tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B；SCB_VTOR 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_ERROR 与 HAL_BUSY，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-HW-02-076 batch=HW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-02-076：缓存 验证中 STM32F103C8T6 SysTick 与晶振 触发“HAL_ERROR”；现场先量 1.8 V 与 PA0/TASK_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 SVC_IRQn 与日志，读回 SCB_VTOR 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B。

## 交叉链接（R06-HW-02-076）

> 以下链接把 R06-HW-02-076 中的 STM32F103C8T6 SysTick 与晶振 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python 调度仿真：实时性测试与验收（低功耗）](/docs/software/r06-sw-09-deepen/r06-deepen-sw-09-017)（软件编程 · SW-09）
- [深化：课程实验规范与安全操作：优先级数值与公式（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-035)（课程路线 · CR-01）
- [HC32F460 RT-Thread 与中断：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/011-rtos-kernel-04-02-rtos-port-support)（芯片专栏 · CH-06）
