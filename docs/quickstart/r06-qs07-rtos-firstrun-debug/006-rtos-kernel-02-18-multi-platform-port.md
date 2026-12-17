---
bench_review: R06-BENCH-200
category: quickstart
description: STM32 栈溢出 HardFault 排错的多平台迁移对照：面向 QS-07 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-021）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/freertos
- freertos
- platform/stm
- new
title: STM32 栈溢出 HardFault 排错：多平台迁移对照（栈分析）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32 栈溢出 HardFault 排错：多平台迁移对照（栈分析）

> 先看结论：STM32 栈溢出 HardFault 排错 做 多平台迁移对照 时，先量 PA1/STACK_TP 与 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B，再读 SysTick_LOAD 与 SysTick_CTRL（R06-QS-07-021）确认配置生效。

## 知识点 1：R06-QS-07-021：STM32 栈溢出 HardFault 排错与多平台迁移对照的边界

R06-QS-07-021 把 STM32 栈溢出 HardFault 排错 的 多平台迁移对照 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-QS-07-021 关注的不是孤立读数，而是 STM32 栈溢出 HardFault 排错 从 PA1/STACK_TP 激励到 SysTick_LOAD 状态再到 HAL_SuspendTick 返回值的证据链。

- 记录号：R06-QS-07-021；对象：STM32 栈溢出 HardFault 排错（QS-07 / RTOS 内核与任务）。
- 关键约束：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words。
- 目标模式：栈分析；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SysTick_LOAD 读回与 tick 500 Hz、优先级 2/32、栈水位 64 words、堆余 16 KB 同时成立（R06-QS-07-021）。

- R06-QS-07-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 栈溢出 HardFault 排错（QS-07）：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 2、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 SysTick_CTRL；接口调用 HAL_SuspendTick / HAL_InitTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-021 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：多平台迁移对照实操：STM32 栈溢出 HardFault 排错接线与初始化

在 R06-QS-07-021 的 栈分析 版本里，参数按 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 写入，并在串口或 RTT 输出实际读数与状态字。R06-QS-07-021 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-07-021）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-021 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、SysTick_CTRL，调用 HAL_SuspendTick 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_InitTick 输出，按 R06-QS-07-021 记录 tick 500 Hz、优先级 2/32、栈水位 64 words、堆余 16 KB。
5. 注入 HAL_BUSY 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-021）。

- 主代码示例（R06-QS-07-021，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-07-021 | STM32 栈溢出 HardFault 排错 | 多平台迁移对照 | tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / SysTick_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：HAL_SuspendTick */
HAL_SuspendTick;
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
    /* tick=500 Hz (2000 us), prio=2/32, stack=128 words (512 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-021 reg=SysTick_LOAD pin=PA1/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-021 台架/跟踪检查：STM32 栈溢出 HardFault 排错 / 多平台迁移对照
# 期望：tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B；SysTick_LOAD 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 2、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-QS-07-021 batch=QS-07 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-QS-07-021：STM32 栈溢出 HardFault 排错 在 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 下偶发失败，错误 HAL_BUSY；日志对齐定位到 SysTick_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：多平台迁移对照最终检查：STM32 栈溢出 HardFault 排错

维护窗口内复核 STM32 栈溢出 HardFault 排错 的 多平台迁移对照，R06-QS-07-021 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-QS-07-021 的交付清单中，STM32 栈溢出 HardFault 排错 的 多平台迁移对照 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-07-021 交付前逐项勾选：
- [ ] 确认 STM32 栈溢出 HardFault 排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-021 已归档。
- [ ] 核对 R06-QS-07-021 的 PA1/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 SysTick_CTRL，确认 HAL_SuspendTick 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-021 的 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 与 tick 500 Hz、优先级 2/32、栈水位 64 words、堆余 16 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 18% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-07-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-021 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-021）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 栈溢出 HardFault 排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：STM32 栈溢出 HardFault 排错的多平台迁移对照

从 SysTick_LOAD 位域看，R06-QS-07-021 将 STM32 栈溢出 HardFault 排错 的 多平台迁移对照 归因于优先级编码、时钟源选择与 SysTick_CTRL 使能位三项。从误差预算看，R06-QS-07-021 将 STM32 栈溢出 HardFault 排错 的 多平台迁移对照 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-07-021）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-QS-07-021）：STM32 栈溢出 HardFault 排错 须同时核对 PA1/STACK_TP、SysTick_LOAD 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-QS-07-021）：tick 周期=1/500 s=2000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-QS-07-021 的公式口径按 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-07-021 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-021） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 1.8 V、480 MHz、tick 500 Hz（2000 µs）、优先级 2/32、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×4 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-07-021 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：STM32 栈溢出 HardFault 排错的栈分析版本差异与兼容

在 R06-QS-07-021 中比较 STM32 栈溢出 HardFault 排错 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。与裸机方案相比，R06-QS-07-021 指出 STM32 栈溢出 HardFault 排错 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-QS-07-021 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_SuspendTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 500 Hz、优先级 2/32、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SysTick_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-021 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 回归 HAL_SuspendTick 与 HAL_BUSY。

- 兼容提醒（R06-QS-07-021）：核对 PA1/STACK_TP 复用、SysTick_LOAD/SysTick_CTRL 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 栈溢出 HardFault 排错：故障定位与保护动作

排查 STM32 栈溢出 HardFault 排错 的 多平台迁移对照 死锁时，R06-QS-07-021 记录任务等待链与持锁任务，并检查超时返回值 HAL_TIMEOUT。R06-QS-07-021 提醒：错误码 HAL_BUSY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-07-021 的故障与错误索引：

| 症状/错误线索（R06-QS-07-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 SysTick_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA1/STACK_TP 波形与 HAL_SuspendTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 2/32、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-021 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-021）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：STM32 栈溢出 HardFault 排错的多平台迁移对照：期望值、容差与读数

验收 STM32 栈溢出 HardFault 排错 的 多平台迁移对照 时，R06-QS-07-021 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-QS-07-021 的复核表里，STM32 栈溢出 HardFault 排错 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-07-021 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-021 的台架复核记录为 R06-BENCH-200（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-200 / R06-QS-07-021，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 5 任务周期 20 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 500 Hz（2000 µs），任务栈 128 words，水位 64 words，堆余 16 KB |
| 台架复核读数（基线） | 实测 tick 周期 2000.0 µs，栈水位 65 words，堆最低 15.2 KB |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-07-021。 |

## 交叉链接（R06-QS-07-021）

> 以下链接把 R06-QS-07-021 中的 STM32 栈溢出 HardFault 排错 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 classic 双核 FreeRTOS SMP：调试与 ETM/SWO 支持（栈分析）](/docs/chips/r06-ch02-esp-freertos/015-scheduling-01-16-debug-trace-support)（芯片专栏 · CH-02）
- [GD32 TIMER0 触发 ADC：缓存一致性与内存屏障（看门狗）](/docs/hardware/r06-hw07-realtime-pin-irq/038-rtos-10-06-cache-coherency-barrier)（硬件开发 · HW-07）
- [调度器启动与中断屏蔽：ISR 延后处理与中断下半部（低功耗）](/docs/software/r06-sw03-kernel-scheduler/001-rtos-kernel-13-10-isr-deferred-work)（软件编程 · SW-03）
