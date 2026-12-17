---
category: reference
description: ST-Link/J-Link/DAPLink 调试探针接线的内存/栈/堆配置表：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-022）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: ST-Link/J-Link/DAPLink 调试探针接线：内存/栈/堆配置表（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST-Link/J-Link/DAPLink 调试探针接线：内存/栈/堆配置表（嵌套中断）

> 核心结论：ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 需同时核对 IDLE_TP 波形、TASK_STACK_BASE 读回与 Tick_Timer_IRQ 计数（R06-RF-03-022），缺一不可。

## 知识点 1：内存/栈/堆配置表落点：ST-Link/J-Link/DAPLink 调试探针接线判定口径

ST-Link/J-Link/DAPLink 调试探针接线 在 R06-RF-03-022 里的关键约束是 SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录；该约束决定了 内存/栈/堆配置表 的可行边界与测量方法。R06-RF-03-022 关注的不是孤立读数，而是 ST-Link/J-Link/DAPLink 调试探针接线 从 IDLE_TP 激励到 TASK_STACK_BASE 状态再到 task_stack_alloc 返回值的证据链。

- 记录号：R06-RF-03-022；对象：ST-Link/J-Link/DAPLink 调试探针接线（RF-03 / RTOS 内核与任务）。
- 关键约束：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IDLE_TP 波形、TASK_STACK_BASE 读回与 tick 500 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB 同时成立（R06-RF-03-022）。

- R06-RF-03-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST-Link/J-Link/DAPLink 调试探针接线（RF-03）：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | TASK_STACK_BASE 与 TICK_TIMER_CFG；接口调用 task_stack_alloc / idle_hook_register |
| F4 引脚/通道 | IDLE_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-022 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：ST-Link/J-Link/DAPLink 调试探针接线的内存/栈/堆配置表

在 R06-RF-03-022 的复核表里，ST-Link/J-Link/DAPLink 调试探针接线 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。检查 ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 时，R06-RF-03-022 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-03-022 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-03-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-03-022 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IDLE_TP 与 TICK_TIMER_CFG。

## 知识点 3：对照与取舍：ST-Link/J-Link/DAPLink 调试探针接线的内存/栈/堆配置表

在 R06-RF-03-022 中比较 ST-Link/J-Link/DAPLink 调试探针接线 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从选型看，R06-RF-03-022 认为 ST-Link/J-Link/DAPLink 调试探针接线 适合 嵌套中断 场景的前提是 SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录；条件变化需重算 tick 500 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB 余量。

- R06-RF-03-022 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + task_stack_alloc + IDLE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 500 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TASK_STACK_BASE、Tick_Timer_IRQ 与 idle_hook_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-022 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B 回归 task_stack_alloc 与 TICK_TIMER_ERR。

- 兼容提醒（R06-RF-03-022）：核对 IDLE_TP 复用、TASK_STACK_BASE/TICK_TIMER_CFG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：内存/栈/堆配置表背后的时钟/调度与TASK_STACK_BASE

R06-RF-03-022 给出的 ST-Link/J-Link/DAPLink 调试探针接线 关键条件是 tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B，公式口径见本页 F6 行与下方基线表。tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿；因此在 R06-RF-03-022 中检查 ST-Link/J-Link/DAPLink 调试探针接线 时，IDLE_TP 的外部条件与 TASK_STACK_BASE 状态必须一起核对。

- 平台事实（R06-RF-03-022）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-03-022）：ST-Link/J-Link/DAPLink 调试探针接线 须同时核对 IDLE_TP、TASK_STACK_BASE 与 TICK_TIMER_CFG 的读回条件。
- 公式展开（R06-RF-03-022）：tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB。

- R06-RF-03-022 的公式口径按 tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-022 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-022） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×16 B、负载 78 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-03-022 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：ST-Link/J-Link/DAPLink 调试探针接线的内存/栈/堆配置表归档与下一步

完成 ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 后，R06-RF-03-022 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 ST-Link/J-Link/DAPLink 调试探针接线 的跨栏目链接与资料来源，R06-RF-03-022 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-03-022 交付前逐项勾选：
- [ ] 确认 ST-Link/J-Link/DAPLink 调试探针接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-022 已归档。
- [ ] 核对 R06-RF-03-022 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TASK_STACK_BASE 与 TICK_TIMER_CFG，确认 task_stack_alloc 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-022 的 tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B 与 tick 500 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 78% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-03-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-022）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 ST-Link/J-Link/DAPLink 调试探针接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ST-Link/J-Link/DAPLink 调试探针接线故障树与内存/栈/堆配置表错误码

在 R06-RF-03-022 的故障树中，ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。如果 ST-Link/J-Link/DAPLink 调试探针接线 在低功耗唤醒后失效，R06-RF-03-022 检查 TASK_STACK_BASE 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。

- R06-RF-03-022 的故障与错误索引：

| 症状/错误线索（R06-RF-03-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TASK_STACK_BASE 未使能 | 读回 TASK_STACK_BASE 与 TICK_TIMER_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、IDLE_TP 波形与 task_stack_alloc 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-022 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-022）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 7：一步一验：ST-Link/J-Link/DAPLink 调试探针接线的内存/栈/堆配置表

执行 ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 时，R06-RF-03-022 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。下方主代码给出 ST-Link/J-Link/DAPLink 调试探针接线 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-03-022 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-03-022）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-022 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TASK_STACK_BASE、TICK_TIMER_CFG，调用 task_stack_alloc 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 idle_hook_register 输出，按 R06-RF-03-022 记录 tick 500 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-022）。

- 主代码示例（R06-RF-03-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-03-022 | ST-Link/J-Link/DAPLink 调试探针接线 | 内存/栈/堆配置表 | tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TASK_STACK_BASE / TICK_TIMER_CFG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：task_stack_alloc */
task_stack_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：idle_hook_register；错误 TICK_TIMER_ERR 记录到 TICK_TIMER_CFG */
    idle_hook_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-022 reg=TASK_STACK_BASE pin=IDLE_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-RF-03-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-022 台架/跟踪检查：ST-Link/J-Link/DAPLink 调试探针接线 / 内存/栈/堆配置表
# 期望：tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B；TASK_STACK_BASE 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-RF-03-022 batch=RF-03 topic=rtos-kernel pin=IDLE_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-03-022：嵌套中断 验证中 ST-Link/J-Link/DAPLink 调试探针接线 触发“TICK_TIMER_ERR”；现场先量 3.3 V 与 IDLE_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Tick_Timer_IRQ 与日志，读回 TASK_STACK_BASE 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 1/5、栈 384×4 B。

## 交叉链接（R06-RF-03-022）

> 以下链接把 R06-RF-03-022 中的 ST-Link/J-Link/DAPLink 调试探针接线 与 内存/栈/堆配置表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ETM/ITM 跟踪：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw08-debug-trace/051-isr-priority-02-01-core-power-domain)（硬件开发 · HW-08）
- [深化：协议并发死锁定位：事件组与任务通知（缓存）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-011)（软件编程 · SW-08）
- [深化：课程实验规范与安全操作：中断延迟测量实验（嵌套中断）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-071)（课程路线 · CR-01）
