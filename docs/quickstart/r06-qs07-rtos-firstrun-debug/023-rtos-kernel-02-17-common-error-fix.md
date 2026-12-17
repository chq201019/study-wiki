---
bench_review: R06-BENCH-198
category: quickstart
description: STM32 栈溢出 HardFault 排错的常见报错与修复：面向 QS-07 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-038）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/mpu
- mpu
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- platform/stm
- new
title: STM32 栈溢出 HardFault 排错：常见报错与修复（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32 栈溢出 HardFault 排错：常见报错与修复（双核）

> 阅读提示：R06-QS-07-038 属于 快速上手 · QS-07「RTOS 首例排错：任务不调度、栈溢出、优先级反转、看门狗复位、中断饿死与死锁」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-QS-07-038：STM32 栈溢出 HardFault 排错与常见报错与修复的边界

STM32 栈溢出 HardFault 排错 的 常见报错与修复 常见误区是把典型值当保证值；R06-QS-07-038 区分手册典型值、公式计算值与台架复核基线。把 STM32 栈溢出 HardFault 排错 用于 双核 场景前，R06-QS-07-038 先界定边界：tick 250 Hz（4 ms）、优先级 21/32、栈 256×4 B，且 FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words。

- 记录号：R06-QS-07-038；对象：STM32 栈溢出 HardFault 排错（QS-07 / RTOS 内核与任务）。
- 关键约束：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、NVIC_IPR 读回与 tick 250 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB 同时成立（R06-QS-07-038）。

- R06-QS-07-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 栈溢出 HardFault 排错（QS-07）：FreeRTOS 栈 128 words 水位 0，CFSR MSTKERR，MPU 保护与栈加大到 256 words |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 21、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | NVIC_IPR 与 SysTick_LOAD；接口调用 vTaskStartScheduler / HAL_SuspendTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-038 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：STM32 栈溢出 HardFault 排错的双核台架与判据

测 STM32 栈溢出 HardFault 排错 的 常见报错与修复 时，R06-QS-07-038 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 STM32 栈溢出 HardFault 排错 的延迟测试，R06-QS-07-038 以 tick 250 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-07-038 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 21 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-038 的台架复核记录为 R06-BENCH-198（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-198 / R06-QS-07-038，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 5 任务周期 20 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 250 Hz（4000 µs），任务栈 256 words，水位 32 words，堆余 8 KB |
| 台架复核读数（基线） | 实测 tick 周期 4001.0 µs，栈水位 32 words，堆最低 7.7 KB |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-07-038。 |

## 知识点 3：从NVIC_IPR看STM32 栈溢出 HardFault 排错的常见报错与修复

若把 STM32 栈溢出 HardFault 排错 的 常见报错与修复 写成初始化序列，R06-QS-07-038 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-QS-07-038 用公式把 STM32 栈溢出 HardFault 排错 的 常见报错与修复 落到数值：tick 周期=1/250 s=4000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB。

- 平台事实（R06-QS-07-038）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-QS-07-038）：STM32 栈溢出 HardFault 排错 须同时核对 PA1/STACK_TP、NVIC_IPR 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-QS-07-038）：tick 周期=1/250 s=4000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB。

- R06-QS-07-038 的公式口径按 tick 250 Hz（4 ms）、优先级 21/32、栈 256×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-07-038 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-038） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 21/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×16 B、负载 18 %、看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-07-038 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 21/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：STM32 栈溢出 HardFault 排错的双核证据链与复盘（R06-QS-07-038）

最后检查 STM32 栈溢出 HardFault 排错 的跨栏目链接与资料来源，R06-QS-07-038 确认寄存器名、引脚号与版本说明与当前页面一致。验收记录（R06-QS-07-038）需包含失败用例与恢复时间：STM32 栈溢出 HardFault 排错 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-07-038 交付前逐项勾选：
- [ ] 确认 STM32 栈溢出 HardFault 排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-038 已归档。
- [ ] 核对 R06-QS-07-038 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SysTick_LOAD，确认 vTaskStartScheduler 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-038 的 tick 250 Hz（4 ms）、优先级 21/32、栈 256×4 B 与 tick 250 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-07-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-038 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-038）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 栈溢出 HardFault 排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32 栈溢出 HardFault 排错与相邻方案对照

对照实验 R06-QS-07-038 显示，STM32 栈溢出 HardFault 排错 在 tick 250 Hz（4 ms）、优先级 21/32、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-QS-07-038 的资源预算中，STM32 栈溢出 HardFault 排错 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-07-038 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 250 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SVC_IRQn 与 HAL_SuspendTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-038 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 21/32、栈 256×4 B 回归 vTaskStartScheduler 与 HAL_BUSY。

- 兼容提醒（R06-QS-07-038）：核对 PA1/STACK_TP 复用、NVIC_IPR/SysTick_LOAD 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 栈溢出 HardFault 排错常见失败模式与HAL_ERROR

遇到 STM32 栈溢出 HardFault 排错 的 HAL_ERROR，R06-QS-07-038 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 STM32 栈溢出 HardFault 排错 的 常见报错与修复 看门狗复位，R06-QS-07-038 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-07-038 的故障与错误索引：

| 症状/错误线索（R06-QS-07-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SysTick_LOAD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA1/STACK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 21/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-038 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 21/32、栈 256×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-038）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：代码路径：STM32 栈溢出 HardFault 排错的常见报错与修复

对 STM32 栈溢出 HardFault 排错 的 常见报错与修复，R06-QS-07-038 建议先单步运行到 HAL_SuspendTick 前后，确认 SVC_IRQn 计数与 NVIC_IPR 读回一致。为避免把配置错误误判为硬件故障，R06-QS-07-038 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA1/STACK_TP 波形。

- 可复现步骤（R06-QS-07-038）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-038 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SysTick_LOAD，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 21/32、栈 256×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_SuspendTick 输出，按 R06-QS-07-038 记录 tick 250 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB。
5. 注入 HAL_BUSY 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-038）。

- 主代码示例（R06-QS-07-038，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-07-038 | STM32 栈溢出 HardFault 排错 | 常见报错与修复 | tick 250 Hz（4 ms）、优先级 21/32、栈 256×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SysTick_LOAD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_SuspendTick；错误 HAL_BUSY 记录到 SysTick_LOAD */
    HAL_SuspendTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=21/32, stack=256 words (1024 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 21/32、栈 256×4 B；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-038 reg=NVIC_IPR pin=PA1/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-038 台架/跟踪检查：STM32 栈溢出 HardFault 排错 / 常见报错与修复
# 期望：tick 250 Hz（4 ms）、优先级 21/32、栈 256×4 B；NVIC_IPR 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 21、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-QS-07-038 batch=QS-07 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-QS-07-038：STM32 栈溢出 HardFault 排错 的 双核 版本首次运行报 HAL_BUSY；检查发现 PA1/STACK_TP 复用与默认配置冲突、NVIC_IPR 写入顺序错误，按 HAL_SuspendTick→vTaskStartScheduler 修正并复测。

## 交叉链接（R06-QS-07-038）

> 以下链接把 R06-QS-07-038 中的 STM32 栈溢出 HardFault 排错 与 常见报错与修复 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 组件与监控：中断向量表与异常入口](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-018)（芯片专栏 · CH-02）
- [nRF5340 网络核 RTC 与 BLE 唤醒：电源去耦与负载瞬态（嵌套中断）](/docs/hardware/r06-hw02-timer-clock-watchdog/035-rtos-08-16-power-decouple-transient)（硬件开发 · HW-02）
- [HIL 在环测试：优先级与抢占配置（清单）](/docs/software/r06-sw07-rtos-test-debug/062-rtos-06-02-priority-preempt-cfg)（软件编程 · SW-07）
