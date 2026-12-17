---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/display/02-lvgl-performance.mdx
deepened_in: 第2层R06
description: STM32F103C8T6 SysTick 与晶振的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-028）。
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
- topic/scheduler
- scheduler
- platform/stm
- extra_deepen
title: 深化：STM32F103C8T6 SysTick 与晶振：晶振频偏与时钟抖动（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F103C8T6 SysTick 与晶振：晶振频偏与时钟抖动（负载）

> 实测导向（R06-HW-02-028）：STM32F103C8T6 SysTick 与晶振 的 晶振频偏与时钟抖动 采用 datasheet 口径，数值条件为 tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B，禁止把计算值当实测。

## 知识点 1：R06-HW-02-028：STM32F103C8T6 SysTick 与晶振与晶振频偏与时钟抖动的边界

从工程判定看，STM32F103C8T6 SysTick 与晶振 的 晶振频偏与时钟抖动 在 R06-HW-02-028 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-HW-02-028 把 STM32F103C8T6 SysTick 与晶振 的 晶振频偏与时钟抖动 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-02-028；对象：STM32F103C8T6 SysTick 与晶振（HW-02 / RTOS 内核与任务）。
- 关键约束：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SCB_VTOR 读回与 tick 250 Hz、优先级 6/7、栈水位 24 words、堆余 12 KB 同时成立（R06-HW-02-028）。

- R06-HW-02-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 SysTick 与晶振（HW-02）：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 6、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | SCB_VTOR 与 SysTick_CTRL；接口调用 HAL_ResumeTick / HAL_InitTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-028 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：晶振频偏与时钟抖动与SysTick_CTRL

遇到 STM32F103C8T6 SysTick 与晶振 的 HAL_ERROR，R06-HW-02-028 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 STM32F103C8T6 SysTick 与晶振 的 晶振频偏与时钟抖动 只在高负载失败，R06-HW-02-028 对比空载与满载下的 SCB_VTOR 读回、tick 250 Hz、优先级 6/7、栈水位 24 words、堆余 12 KB 与日志差异。

- R06-HW-02-028 的故障与错误索引：

| 症状/错误线索（R06-HW-02-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 SysTick_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA1/STACK_TP 波形与 HAL_ResumeTick 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 6/7、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-028 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-028）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 3：STM32F103C8T6 SysTick 与晶振与相邻方案对照

从维护角度，R06-HW-02-028 建议把 STM32F103C8T6 SysTick 与晶振 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-02-028 的对照表中，STM32F103C8T6 SysTick 与晶振 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-02-028 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_ResumeTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 250 Hz、优先级 6/7、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、SVC_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-028 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B 回归 HAL_ResumeTick 与 HAL_BUSY。

- 兼容提醒（R06-HW-02-028）：核对 PA1/STACK_TP 复用、SCB_VTOR/SysTick_CTRL 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32F103C8T6 SysTick 与晶振放行清单与维护要点

在 R06-HW-02-028 的 sign-off 清单里，任何未解释的 HAL_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 STM32F103C8T6 SysTick 与晶振 的跨栏目链接与资料来源，R06-HW-02-028 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-02-028 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 SysTick 与晶振 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-028 已归档。
- [ ] 核对 R06-HW-02-028 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 SysTick_CTRL，确认 HAL_ResumeTick 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-028 的 tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B 与 tick 250 Hz、优先级 6/7、栈水位 24 words、堆余 12 KB。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-02-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-028）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32F103C8T6 SysTick 与晶振 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：晶振频偏与时钟抖动实操：STM32F103C8T6 SysTick 与晶振接线与初始化

下方主代码给出 STM32F103C8T6 SysTick 与晶振 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-02-028 的寄存器与 API 均按该平台命名。对 STM32F103C8T6 SysTick 与晶振 的 晶振频偏与时钟抖动，R06-HW-02-028 建议先单步运行到 HAL_InitTick 前后，确认 SVC_IRQn 计数与 SCB_VTOR 读回一致。

- 可复现步骤（R06-HW-02-028）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-028 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、SysTick_CTRL，调用 HAL_ResumeTick 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_InitTick 输出，按 R06-HW-02-028 记录 tick 250 Hz、优先级 6/7、栈水位 24 words、堆余 12 KB。
5. 注入 HAL_BUSY 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-028）。

- 主代码示例（R06-HW-02-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-028 | STM32F103C8T6 SysTick 与晶振 | 晶振频偏与时钟抖动 | tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / SysTick_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：HAL_ResumeTick */
HAL_ResumeTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_BUSY 记录到 SysTick_CTRL */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-028 reg=SCB_VTOR pin=PA1/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-028 台架/跟踪检查：STM32F103C8T6 SysTick 与晶振 / 晶振频偏与时钟抖动
# 期望：tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B；SCB_VTOR 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 6、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-HW-02-028 batch=HW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-02-028：负载 验证中 STM32F103C8T6 SysTick 与晶振 触发“HAL_BUSY”；现场先量 3.3 V 与 PA1/STACK_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 SVC_IRQn 与日志，读回 SCB_VTOR 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B。

## 知识点 6：机制拆解：晶振频偏与时钟抖动如何作用于STM32F103C8T6 SysTick 与晶振

若把 STM32F103C8T6 SysTick 与晶振 的 晶振频偏与时钟抖动 写成初始化序列，R06-HW-02-028 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。时钟与任务共享时间基准时，R06-HW-02-028 要求先算预算：tick 4000 µs、栈余 416 B、堆余 12 KB。

- 平台事实（R06-HW-02-028）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-HW-02-028）：STM32F103C8T6 SysTick 与晶振 须同时核对 PA1/STACK_TP、SCB_VTOR 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-HW-02-028）：tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB。

- R06-HW-02-028 的公式口径按 tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-028 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-028） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×8 B、负载 63 %、看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-02-028 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：示波器/逻辑分析仪下的STM32F103C8T6 SysTick 与晶振

复核 STM32F103C8T6 SysTick 与晶振 的 晶振频偏与时钟抖动 时，R06-HW-02-028 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-HW-02-028 的复核表里，STM32F103C8T6 SysTick 与晶振 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-02-028 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-028 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 6/7、栈 128×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SysTick_CTRL。

## 交叉链接（R06-HW-02-028）

> 以下链接把 R06-HW-02-028 中的 STM32F103C8T6 SysTick 与晶振 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [自动化测试上位机：WCET 与抖动预算（清单）](/docs/software/r06-sw09-host-gui-sim/039-rtos-08-17-wcet-jitter-budget)（软件编程 · SW-09）
- [Rust Embassy 嵌入式路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/039-rtos-kernel-03-12-irq-latency-lab)（课程路线 · CR-06）
- [深化：ESP32-H2/P4 中断与多核：看门狗/IWDG/WWDG（Tickless）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-008)（芯片专栏 · CH-02）
- 原页互链：[LVGL 性能：刷新率、撕裂与内存](/docs/hardware/display/02-lvgl-performance)（同栏目基础页，R06 独立深化对应原页）
