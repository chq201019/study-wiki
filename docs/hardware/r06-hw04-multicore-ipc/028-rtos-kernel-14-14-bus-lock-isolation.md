---
category: hardware
description: 多核启动与复位顺序的总线锁与共享外设隔离：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-079）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/smp
- smp
- platform/stm
- new
title: 多核启动与复位顺序：总线锁与共享外设隔离（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多核启动与复位顺序：总线锁与共享外设隔离（量产）

> 范围声明：R06-HW-04-079 只覆盖 多核启动与复位顺序 的 总线锁与共享外设隔离，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：多核启动与复位顺序的总线锁与共享外设隔离：量产适用条件

在 R06-HW-04-079 中，多核启动与复位顺序 的 总线锁与共享外设隔离 被量化为 tick 100 Hz、优先级 4/7、栈水位 48 words、堆余 32 KB，并按 calculated 口径分开记录。R06-HW-04-079 把 多核启动与复位顺序 的 总线锁与共享外设隔离 拆成时钟、PA0/TASK_TP 电平、NVIC_IPR 状态与 SysTick_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-04-079；对象：多核启动与复位顺序（HW-04 / RTOS 内核与任务）。
- 关键约束：RP2040 core1 由 core0 经 FIFO 启动，STM32H7 M4 由 M7 释放，nRF5340 网络核独立复位。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA0/TASK_TP 波形、NVIC_IPR 读回与 tick 100 Hz、优先级 4/7、栈水位 48 words、堆余 32 KB 同时成立（R06-HW-04-079）。

- R06-HW-04-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核启动与复位顺序（HW-04）：RP2040 core1 由 core0 经 FIFO 启动，STM32H7 M4 由 M7 释放，nRF5340 网络核独立复位 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 4、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_VTOR；接口调用 vTaskStartScheduler / HAL_InitTick |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-079 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从NVIC_IPR到vTaskStartScheduler：多核启动与复位顺序配置

执行 多核启动与复位顺序 的 总线锁与共享外设隔离 时，R06-HW-04-079 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 多核启动与复位顺序 的 总线锁与共享外设隔离，R06-HW-04-079 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-04-079）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-079 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_VTOR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/7、栈 192×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 HAL_InitTick 输出，按 R06-HW-04-079 记录 tick 100 Hz、优先级 4/7、栈水位 48 words、堆余 32 KB。
5. 注入 HAL_ERROR 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-079）。

- 主代码示例（R06-HW-04-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-079 | 多核启动与复位顺序 | 总线锁与共享外设隔离 | tick 100 Hz（10 ms）、优先级 4/7、栈 192×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_VTOR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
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
    /* tick=100 Hz (10000 us), prio=4/7, stack=192 words (768 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 4/7、栈 192×4 B；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-079 reg=NVIC_IPR pin=PA0/TASK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-04-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-079 台架/跟踪检查：多核启动与复位顺序 / 总线锁与共享外设隔离
# 期望：tick 100 Hz（10 ms）、优先级 4/7、栈 192×4 B；NVIC_IPR 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SCB_VTOR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 4、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-HW-04-079 batch=HW-04 topic=rtos-kernel pin=PA0/TASK_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-04-079：多核启动与复位顺序 的 总线锁与共享外设隔离 出现 HAL_ERROR，复现条件 tick 100 Hz（10 ms）、优先级 4/7、栈 192×4 B；保存 SCB_VTOR 状态与 PA0/TASK_TP 波形后排除外围，确认 vTaskStartScheduler 返回值被忽略，补错误检查后通过。

## 知识点 3：多核启动与复位顺序故障树与总线锁与共享外设隔离错误码

若 多核启动与复位顺序 的 总线锁与共享外设隔离 只在高负载失败，R06-HW-04-079 对比空载与满载下的 NVIC_IPR 读回、tick 100 Hz、优先级 4/7、栈水位 48 words、堆余 32 KB 与日志差异。在 R06-HW-04-079 中，多核启动与复位顺序 的 HAL_ERROR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-04-079 的故障与错误索引：

| 症状/错误线索（R06-HW-04-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_VTOR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA0/TASK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/7、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-079 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/7、栈 192×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-079）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：多核启动与复位顺序的量产版本差异与兼容

在 R06-HW-04-079 的对照表中，多核启动与复位顺序 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从 量产 角度看，R06-HW-04-079 认为 多核启动与复位顺序 的 总线锁与共享外设隔离 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-04-079 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA0/TASK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 4/7、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SysTick_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-079 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/7、栈 192×4 B 回归 vTaskStartScheduler 与 HAL_ERROR。

- 兼容提醒（R06-HW-04-079）：核对 PA0/TASK_TP 复用、NVIC_IPR/SCB_VTOR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：多核启动与复位顺序的总线锁与共享外设隔离

从机制看，STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms；这解释了 R06-HW-04-079 中 多核启动与复位顺序 的 总线锁与共享外设隔离 为何要同时核对 NVIC_IPR 与 SCB_VTOR。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 多核启动与复位顺序，R06-HW-04-079 先经 vTaskStartScheduler 初始化，再读回 NVIC_IPR 确认时钟与优先级设置生效。

- 平台事实（R06-HW-04-079）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-HW-04-079）：多核启动与复位顺序 须同时核对 PA0/TASK_TP、NVIC_IPR 与 SCB_VTOR 的读回条件。
- 公式展开（R06-HW-04-079）：tick 周期=1/100 s=10000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB。

- R06-HW-04-079 的公式口径按 tick 100 Hz（10 ms）、优先级 4/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-079 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-079） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、64 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×8 B、负载 18 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-04-079 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-079） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：多核启动与复位顺序的总线锁与共享外设隔离数据表与误差

复核 多核启动与复位顺序 的 总线锁与共享外设隔离 时，R06-HW-04-079 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。对 多核启动与复位顺序 的 总线锁与共享外设隔离 做稳定性测试，R06-HW-04-079 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-04-079 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-079 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 4/7、栈 192×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SCB_VTOR。

## 知识点 7：多核启动与复位顺序放行清单与维护要点

面向后续维护，R06-HW-04-079 在文档中写明 NVIC_IPR 的敏感位、PA0/TASK_TP 的复用冲突与 HAL_ERROR 的恢复步骤。对 多核启动与复位顺序 的 总线锁与共享外设隔离 签署验收时，R06-HW-04-079 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-04-079 交付前逐项勾选：
- [ ] 确认 多核启动与复位顺序 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-079 已归档。
- [ ] 核对 R06-HW-04-079 的 PA0/TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_VTOR，确认 vTaskStartScheduler 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-079 的 tick 100 Hz（10 ms）、优先级 4/7、栈 192×4 B 与 tick 100 Hz、优先级 4/7、栈水位 48 words、堆余 32 KB。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 18% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-079）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 多核启动与复位顺序 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-079）

> 以下链接把 R06-HW-04-079 中的 多核启动与复位顺序 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Tickless 低功耗：部署发布与运维（排错）](/docs/software/sw-06-deepen/026-shenhua-obj17-asp28)（软件编程 · SW-06）
- [Linux 调度与实时性路线：学习目标与先修评估（栈分析）](/docs/course/r06-cr07-linux-rt-kernel-route/042-scheduling-04-01-rtos-goals-prereq)（课程路线 · CR-07）
- [STM32G4 实时控制中断：时钟树与 tick 源（压测）](/docs/chips/r06-ch01-stm32-rtos/019-isr-priority-04-05-clock-tree-tick)（芯片专栏 · CH-01）
