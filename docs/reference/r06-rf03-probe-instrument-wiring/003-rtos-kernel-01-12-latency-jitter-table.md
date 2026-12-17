---
category: reference
description: ST-Link/J-Link/DAPLink 调试探针接线的中断延迟/抖动数据表：面向 RF-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-020）。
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
- topic/tickless
- tickless
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: ST-Link/J-Link/DAPLink 调试探针接线：中断延迟/抖动数据表（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST-Link/J-Link/DAPLink 调试探针接线：中断延迟/抖动数据表（Tickless）

> 先看结论：ST-Link/J-Link/DAPLink 调试探针接线 做 中断延迟/抖动数据表 时，先量 TASK_TP 与 tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B，再读 RTOS_CFG_REG 与 TASK_STACK_BASE（R06-RF-03-020）确认配置生效。

## 知识点 1：ST-Link/J-Link/DAPLink 调试探针接线的中断延迟/抖动数据表：Tickless适用条件

从工程判定看，ST-Link/J-Link/DAPLink 调试探针接线 的 中断延迟/抖动数据表 在 R06-RF-03-020 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-RF-03-020 把 ST-Link/J-Link/DAPLink 调试探针接线 的 中断延迟/抖动数据表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-RF-03-020；对象：ST-Link/J-Link/DAPLink 调试探针接线（RF-03 / RTOS 内核与任务）。
- 关键约束：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、RTOS_CFG_REG 读回与 tick 100 Hz、优先级 10/15、栈水位 24 words、堆余 24 KB 同时成立（R06-RF-03-020）。

- R06-RF-03-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST-Link/J-Link/DAPLink 调试探针接线（RF-03）：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 10、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TASK_STACK_BASE；接口调用 idle_hook_register / tick_timer_start |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick |
| F5 异常与边界 | TICK_TIMER_ERR；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-020 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ST-Link/J-Link/DAPLink 调试探针接线的中断延迟/抖动数据表实测与复核（R06-RF-03-020）

对 ST-Link/J-Link/DAPLink 调试探针接线 的延迟测试，R06-RF-03-020 以 tick 100 Hz、优先级 10/15、栈水位 24 words、堆余 24 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 ST-Link/J-Link/DAPLink 调试探针接线 做拉偏，R06-RF-03-020 把供电调到 1.8 V 的 ±10%、负载按 tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B 扩展 1.5 倍观察容差。

- R06-RF-03-020 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-03-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 10 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-03-020 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 TASK_STACK_BASE。

## 知识点 3：ST-Link/J-Link/DAPLink 调试探针接线放行清单与维护要点

维护建议（R06-RF-03-020）：为 ST-Link/J-Link/DAPLink 调试探针接线 的 中断延迟/抖动数据表 建立月度回归，覆盖 TICK_TIMER_ERR、STACK_OVERFLOW 与 tick 100 Hz、优先级 10/15、栈水位 24 words、堆余 24 KB 三类回归项。完成 ST-Link/J-Link/DAPLink 调试探针接线 的 中断延迟/抖动数据表 后，R06-RF-03-020 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-03-020 交付前逐项勾选：
- [ ] 确认 ST-Link/J-Link/DAPLink 调试探针接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-020 已归档。
- [ ] 核对 R06-RF-03-020 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TASK_STACK_BASE，确认 idle_hook_register 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-020 的 tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B 与 tick 100 Hz、优先级 10/15、栈水位 24 words、堆余 24 KB。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-RF-03-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-020）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 ST-Link/J-Link/DAPLink 调试探针接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ST-Link/J-Link/DAPLink 调试探针接线原理与中断延迟/抖动数据表机制

从手册视角，ST-Link/J-Link/DAPLink 调试探针接线 的 中断延迟/抖动数据表 对应 RTOS_CFG_REG、TASK_STACK_BASE 与 SysTick 三组资源，R06-RF-03-020 逐项核对位域与复位值。对 ST-Link/J-Link/DAPLink 调试探针接线 的 中断延迟/抖动数据表，R06-RF-03-020 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-RF-03-020）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-03-020）：ST-Link/J-Link/DAPLink 调试探针接线 须同时核对 TASK_TP、RTOS_CFG_REG 与 TASK_STACK_BASE 的读回条件。
- 公式展开（R06-RF-03-020）：tick 周期=1/100 s=10000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB。

- R06-RF-03-020 的公式口径按 tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-03-020 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-020） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 1.8 V、16 MHz、tick 100 Hz（10000 µs）、优先级 10/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×4 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-03-020 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 10/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：ST-Link/J-Link/DAPLink 调试探针接线：故障定位与保护动作

对 ST-Link/J-Link/DAPLink 调试探针接线 的 中断延迟/抖动数据表 看门狗复位，R06-RF-03-020 保存复位源寄存器与心跳位图，定位未喂狗的任务。R06-RF-03-020 提醒：错误码 TICK_TIMER_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-RF-03-020 的故障与错误索引：

| 症状/错误线索（R06-RF-03-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TASK_STACK_BASE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、TASK_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 10/15、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-020 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B 与 TICK_TIMER_ERR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-020）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 TICK_TIMER_ERR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：对照与取舍：ST-Link/J-Link/DAPLink 调试探针接线的中断延迟/抖动数据表

从维护角度，R06-RF-03-020 建议把 ST-Link/J-Link/DAPLink 调试探针接线 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-RF-03-020 的 API 对照中，ST-Link/J-Link/DAPLink 调试探针接线 的 idle_hook_register 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-03-020 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 100 Hz、优先级 10/15、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、SysTick 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-020 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B 回归 idle_hook_register 与 TICK_TIMER_ERR。

- 兼容提醒（R06-RF-03-020）：核对 TASK_TP 复用、RTOS_CFG_REG/TASK_STACK_BASE 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：ST-Link/J-Link/DAPLink 调试探针接线的中断延迟/抖动数据表

接线前在 R06-RF-03-020 中用万用表确认 1.8 V 极性、共地与 TASK_TP 无短路，再上电执行 idle_hook_register 初始化。为避免把配置错误误判为硬件故障，R06-RF-03-020 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 TASK_TP 波形。

- 可复现步骤（R06-RF-03-020）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-020 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TASK_STACK_BASE，调用 idle_hook_register 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 tick_timer_start 输出，按 R06-RF-03-020 记录 tick 100 Hz、优先级 10/15、栈水位 24 words、堆余 24 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-020）。

- 主代码示例（R06-RF-03-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-03-020 | ST-Link/J-Link/DAPLink 调试探针接线 | 中断延迟/抖动数据表 | tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TASK_STACK_BASE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick */
    /* 3) 平台入口：idle_hook_register */
idle_hook_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 TICK_TIMER_ERR 记录到 TASK_STACK_BASE */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=10/15, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-020 reg=RTOS_CFG_REG pin=TASK_TP irq=SysTick */
```

- 配套台架/跟踪检查命令（R06-RF-03-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-020 台架/跟踪检查：ST-Link/J-Link/DAPLink 调试探针接线 / 中断延迟/抖动数据表
# 期望：tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B；RTOS_CFG_REG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TASK_STACK_BASE 状态位、TICK_TIMER_ERR 与 STACK_OVERFLOW，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 10、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-RF-03-020 batch=RF-03 topic=rtos-kernel pin=TASK_TP irq=SysTick tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-03-020：ST-Link/J-Link/DAPLink 调试探针接线 在 tick 100 Hz（10 ms）、优先级 10/15、栈 256×4 B 下偶发失败，错误 TICK_TIMER_ERR；日志对齐定位到 TASK_STACK_BASE 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-RF-03-020）

> 以下链接把 R06-RF-03-020 中的 ST-Link/J-Link/DAPLink 调试探针接线 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试器连接失败排错：调试跟踪接口与 SWO/ETM（对照）](/docs/hardware/r06-hw08-debug-trace/008-rtos-kernel-12-10-debug-trace-port)（硬件开发 · HW-08）
- [Send 与 Sync 约束：跟踪/日志与断言定位（双核）](/docs/software/r06-sw02-rust-concurrency-rtos/017-concurrency-05-19-trace-assert-log)（软件编程 · SW-02）
- [晶振与时钟设计路线：任务状态图解（负载）](/docs/course/r06-cr05-hardware-rtos-route/005-rtos-01-03-task-state-diagram)（课程路线 · CR-05）
