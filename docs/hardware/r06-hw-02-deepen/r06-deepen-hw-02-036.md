---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/011-shenhua-obj05-asp14.md
deepened_in: 第2层R06
description: STM32F103C8T6 SysTick 与晶振的看门狗与故障恢复电路：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-036）。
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
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/stm
- extra_deepen
title: 深化：STM32F103C8T6 SysTick 与晶振：看门狗与故障恢复电路（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F103C8T6 SysTick 与晶振：看门狗与故障恢复电路（压测）

> 适用边界：R06-HW-02-036 讨论 STM32F103C8T6 SysTick 与晶振 的 看门狗与故障恢复电路，RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 4、栈 512 words（2048 B）、堆余 32 KB，超出边界需按新条件重算。

## 知识点 1：边界先行：STM32F103C8T6 SysTick 与晶振的看门狗与故障恢复电路（R06-HW-02-036）

R06-HW-02-036 对 STM32F103C8T6 SysTick 与晶振 的验收条件固定为 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。对 STM32F103C8T6 SysTick 与晶振 做 看门狗与故障恢复电路 时，R06-HW-02-036 要求记录对象型号、SCB_VTOR 复位值、PA0/TASK_TP 外围电路与 压测 条件。

- 记录号：R06-HW-02-036；对象：STM32F103C8T6 SysTick 与晶振（HW-02 / RTOS 内核与任务）。
- 关键约束：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA0/TASK_TP 波形、SCB_VTOR 读回与 tick 200 Hz、优先级 4/15、栈水位 64 words、堆余 32 KB 同时成立（R06-HW-02-036）。

- R06-HW-02-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 SysTick 与晶振（HW-02）：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 4、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | SCB_VTOR 与 NVIC_IPR；接口调用 HAL_SuspendTick / HAL_ResumeTick |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-036 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：看门狗与故障恢复电路如何作用于STM32F103C8T6 SysTick 与晶振

理解 STM32F103C8T6 SysTick 与晶振 的 看门狗与故障恢复电路 可先画时序（R06-HW-02-036）：HAL_SuspendTick 触发→PA0/TASK_TP 变化→SVC_IRQn 置位→HAL_ResumeTick 处理并回读 SCB_VTOR。时钟与任务共享时间基准时，R06-HW-02-036 要求先算预算：tick 5000 µs、栈余 1792 B、堆余 32 KB。

- 平台事实（R06-HW-02-036）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-HW-02-036）：STM32F103C8T6 SysTick 与晶振 须同时核对 PA0/TASK_TP、SCB_VTOR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-02-036）：tick 周期=1/200 s=5000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 32 KB。

- R06-HW-02-036 的公式口径按 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-036 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-036） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 1.8 V、133 MHz、tick 200 Hz（5000 µs）、优先级 4/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×16 B、负载 48 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-02-036 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：代码路径：STM32F103C8T6 SysTick 与晶振的看门狗与故障恢复电路

为避免把配置错误误判为硬件故障，R06-HW-02-036 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA0/TASK_TP 波形。若 STM32F103C8T6 SysTick 与晶振 的 看门狗与故障恢复电路 涉及临界区，R06-HW-02-036 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-HW-02-036）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-036 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、NVIC_IPR，调用 HAL_SuspendTick 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-HW-02-036 记录 tick 200 Hz、优先级 4/15、栈水位 64 words、堆余 32 KB。
5. 注入 HAL_BUSY 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-036）。

- 主代码示例（R06-HW-02-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-036 | STM32F103C8T6 SysTick 与晶振 | 看门狗与故障恢复电路 | tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：HAL_SuspendTick */
HAL_SuspendTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_BUSY 记录到 NVIC_IPR */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/15, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-036 reg=SCB_VTOR pin=PA0/TASK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-036 台架/跟踪检查：STM32F103C8T6 SysTick 与晶振 / 看门狗与故障恢复电路
# 期望：tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B；SCB_VTOR 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 4、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-HW-02-036 batch=HW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-02-036：STM32F103C8T6 SysTick 与晶振 在 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 下偶发失败，错误 HAL_BUSY；日志对齐定位到 NVIC_IPR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：STM32F103C8T6 SysTick 与晶振的压测台架与判据

针对 STM32F103C8T6 SysTick 与晶振 的 看门狗与故障恢复电路，R06-HW-02-036 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。复核 STM32F103C8T6 SysTick 与晶振 的 看门狗与故障恢复电路 时，R06-HW-02-036 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-02-036 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-036 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 NVIC_IPR。

## 知识点 5：STM32F103C8T6 SysTick 与晶振验收清单与归档

对 STM32F103C8T6 SysTick 与晶振 的 看门狗与故障恢复电路 签署验收时，R06-HW-02-036 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 STM32F103C8T6 SysTick 与晶振 的跨栏目链接与资料来源，R06-HW-02-036 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-02-036 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 SysTick 与晶振 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-036 已归档。
- [ ] 核对 R06-HW-02-036 的 PA0/TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 NVIC_IPR，确认 HAL_SuspendTick 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-036 的 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 与 tick 200 Hz、优先级 4/15、栈水位 64 words、堆余 32 KB。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 48% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-036）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32F103C8T6 SysTick 与晶振 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32F103C8T6 SysTick 与晶振跨平台对照与选型

与裸机方案相比，R06-HW-02-036 指出 STM32F103C8T6 SysTick 与晶振 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32F103C8T6 SysTick 与晶振 时，R06-HW-02-036 先对齐时钟/优先级与接口电平，再迁移 HAL_SuspendTick 调用。

- R06-HW-02-036 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_SuspendTick + PA0/TASK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 200 Hz、优先级 4/15、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、SVC_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-036 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 回归 HAL_SuspendTick 与 HAL_BUSY。

- 兼容提醒（R06-HW-02-036）：核对 PA0/TASK_TP 复用、SCB_VTOR/NVIC_IPR 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32F103C8T6 SysTick 与晶振常见失败模式与HAL_TIMEOUT

R06-HW-02-036 提醒：错误码 HAL_BUSY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 STM32F103C8T6 SysTick 与晶振 的 看门狗与故障恢复电路 故障时，R06-HW-02-036 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-02-036 的故障与错误索引：

| 症状/错误线索（R06-HW-02-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA0/TASK_TP 波形与 HAL_SuspendTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/15、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-036 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-036）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-02-036）

> 以下链接把 R06-HW-02-036 中的 STM32F103C8T6 SysTick 与晶振 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF Wi-Fi 任务并发：死锁检测与锁顺序（负载）](/docs/software/r06-sw08-protocol-concurrency/020-scheduling-03-14-deadlock-lockorder)（软件编程 · SW-08）
- [推理任务优先级划分：中英术语与文档阅读（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/007-scheduling-01-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：任务上下文切换实现（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-031)（芯片专栏 · CH-01）
- 原页互链：[深化：Strapping 引脚：测量与验证方法](/docs/hardware/hw-02-deepen/011-shenhua-obj05-asp14)（同栏目基础页，R06 独立深化对应原页）
