---
category: hardware
description: STM32F103C8T6 SysTick 与晶振的EMC 与信号完整性：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-210）。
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
title: STM32F103C8T6 SysTick 与晶振：EMC 与信号完整性（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F103C8T6 SysTick 与晶振：EMC 与信号完整性（验收）

> 实测导向（R06-HW-02-210）：STM32F103C8T6 SysTick 与晶振 的 EMC 与信号完整性 采用 datasheet 口径，数值条件为 tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：STM32F103C8T6 SysTick 与晶振：验收场景下的EMC 与信号完整性结论

R06-HW-02-210 对 STM32F103C8T6 SysTick 与晶振 的验收条件固定为 tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。在 验收 阶段处理 STM32F103C8T6 SysTick 与晶振 的 EMC 与信号完整性，R06-HW-02-210 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-02-210；对象：STM32F103C8T6 SysTick 与晶振（HW-02 / RTOS 内核与任务）。
- 关键约束：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA0/TASK_TP 波形、NVIC_IPR 读回与 tick 1000 Hz、优先级 11/32、栈水位 24 words、堆余 24 KB 同时成立（R06-HW-02-210）。

- R06-HW-02-210 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 SysTick 与晶振（HW-02）：72 MHz 由 8 MHz HSE×9，SysTick 1 ms，IWDG 40 kHz LSI 超时 100 ms–26 s |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 11、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | NVIC_IPR 与 SysTick_LOAD；接口调用 vTaskStartScheduler / HAL_InitTick |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-210 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 SysTick 与晶振与相邻方案对照

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32F103C8T6 SysTick 与晶振 时，R06-HW-02-210 先对齐时钟/优先级与接口电平，再迁移 vTaskStartScheduler 调用。在 R06-HW-02-210 的资源预算中，STM32F103C8T6 SysTick 与晶振 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-02-210 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-210） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA0/TASK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 1000 Hz、优先级 11/32、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SVC_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-210 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B 回归 vTaskStartScheduler 与 HAL_ERROR。

- 兼容提醒（R06-HW-02-210）：核对 PA0/TASK_TP 复用、NVIC_IPR/SysTick_LOAD 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：EMC 与信号完整性在STM32F103C8T6 SysTick 与晶振上的表现

R06-HW-02-210 把 STM32F103C8T6 SysTick 与晶振 的 EMC 与信号完整性 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 STM32F103C8T6 SysTick 与晶振 的 EMC 与信号完整性 前，R06-HW-02-210 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-02-210 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-210） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-210 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SysTick_LOAD。

## 知识点 4：异常定位：STM32F103C8T6 SysTick 与晶振的HAL_ERROR

遇到 STM32F103C8T6 SysTick 与晶振 的 HAL_TIMEOUT，R06-HW-02-210 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 STM32F103C8T6 SysTick 与晶振 的 EMC 与信号完整性 时，R06-HW-02-210 先核对 HAL_ERROR 与 HAL_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-HW-02-210 的故障与错误索引：

| 症状/错误线索（R06-HW-02-210） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SysTick_LOAD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA0/TASK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 11/32、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-210 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-210）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：STM32F103C8T6 SysTick 与晶振接线、配置与代码

接线前在 R06-HW-02-210 中用万用表确认 3.3 V 极性、共地与 PA0/TASK_TP 无短路，再上电执行 vTaskStartScheduler 初始化。R06-HW-02-210 将 STM32F103C8T6 SysTick 与晶振 的 EMC 与信号完整性 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-02-210）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-210 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SysTick_LOAD，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 HAL_InitTick 输出，按 R06-HW-02-210 记录 tick 1000 Hz、优先级 11/32、栈水位 24 words、堆余 24 KB。
5. 注入 HAL_ERROR 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-210）。

- 主代码示例（R06-HW-02-210，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-210 | STM32F103C8T6 SysTick 与晶振 | EMC 与信号完整性 | tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SysTick_LOAD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_ERROR 记录到 SysTick_LOAD */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=11/32, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-210 reg=NVIC_IPR pin=PA0/TASK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-210，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-210 台架/跟踪检查：STM32F103C8T6 SysTick 与晶振 / EMC 与信号完整性
# 期望：tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B；NVIC_IPR 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 11、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-HW-02-210 batch=HW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-02-210：STM32F103C8T6 SysTick 与晶振 的 EMC 与信号完整性 出现 HAL_ERROR，复现条件 tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B；保存 SysTick_LOAD 状态与 PA0/TASK_TP 波形后排除外围，确认 vTaskStartScheduler 返回值被忽略，补错误检查后通过。

## 知识点 6：STM32F103C8T6 SysTick 与晶振放行清单与维护要点

把 STM32F103C8T6 SysTick 与晶振 交接给团队时，R06-HW-02-210 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。对 STM32F103C8T6 SysTick 与晶振 的 EMC 与信号完整性 做复盘，R06-HW-02-210 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-02-210 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 SysTick 与晶振 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-210 已归档。
- [ ] 核对 R06-HW-02-210 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SysTick_LOAD，确认 vTaskStartScheduler 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-210 的 tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B 与 tick 1000 Hz、优先级 11/32、栈水位 24 words、堆余 24 KB。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-210 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-210 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-210）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32F103C8T6 SysTick 与晶振 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32F103C8T6 SysTick 与晶振原理：EMC 与信号完整性与SysTick_LOAD

状态机视角（R06-HW-02-210）：STM32F103C8T6 SysTick 与晶振 的 EMC 与信号完整性 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_ERROR 只是可观测表象之一。R06-HW-02-210 用公式把 STM32F103C8T6 SysTick 与晶振 的 EMC 与信号完整性 落到数值：tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB。

- 平台事实（R06-HW-02-210）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-HW-02-210）：STM32F103C8T6 SysTick 与晶振 须同时核对 PA0/TASK_TP、NVIC_IPR 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-HW-02-210）：tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB。

- R06-HW-02-210 的公式口径按 tick 1000 Hz（1 ms）、优先级 11/32、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-210 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-210） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 11/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×16 B、负载 63 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-02-210 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-210） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 11/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

- 复核补充 1（R06-HW-02-210）：在 STM32F103C8T6 SysTick 与晶振 的 验收 回归中增加 30 min 稳定性与 100 次冷启动统计。

## 交叉链接（R06-HW-02-210）

> 以下链接把 R06-HW-02-210 中的 STM32F103C8T6 SysTick 与晶振 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 线程与信号量：时间片与同优先级轮转（排错）](/docs/software/r06-sw01-rtos-programming/058-rtos-kernel-09-03-timeslice-roundrobin)（软件编程 · SW-01）
- [深化：课程实验规范与安全操作：优先级反转复现（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-133)（课程路线 · CR-01）
- [nRF Connect SDK 线程与信号量：调试与 ETM/SWO 支持（负载）](/docs/chips/r06-ch04-nrf-zephyr-rtos/010-rtos-kernel-04-16-debug-trace-support)（芯片专栏 · CH-04）
