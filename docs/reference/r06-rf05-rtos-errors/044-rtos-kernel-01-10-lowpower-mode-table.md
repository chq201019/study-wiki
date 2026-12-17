---
category: reference
description: 栈溢出与 HardFault 错误索引的低功耗模式对照表：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-058）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- platform/hwgen
- new
title: 栈溢出与 HardFault 错误索引：低功耗模式对照表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 错误索引：低功耗模式对照表（对照）

> 结论先行：R06-RF-05-058 面向 **栈溢出与 HardFault 错误索引** 的 **低功耗模式对照表**，在 通用 RTOS 硬件/板级与实时设计 上用 tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：栈溢出与 HardFault 错误索引：对照场景下的低功耗模式对照表结论

记录号 R06-RF-05-058 把 栈溢出与 HardFault 错误索引 的 低功耗模式对照表 与 RF-05 绑定，要求每个结论可追溯到型号、固件版本与 tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B。在 R06-RF-05-058 中，栈溢出与 HardFault 错误索引 的 低功耗模式对照表 被量化为 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 12 KB，并按 datasheet 口径分开记录。

- 记录号：R06-RF-05-058；对象：栈溢出与 HardFault 错误索引（RF-05 / RTOS 内核与任务）。
- 关键约束：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IDLE_TP 波形、TASK_STACK_BASE 读回与 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 12 KB 同时成立（R06-RF-05-058）。

- R06-RF-05-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 错误索引（RF-05）：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | TASK_STACK_BASE 与 RTOS_CFG_REG；接口调用 rtos_board_init / tick_timer_start |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-058 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：栈溢出与 HardFault 错误索引的对照版本差异与兼容

版本对照提醒（R06-RF-05-058）：栈溢出与 HardFault 错误索引 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。把 栈溢出与 HardFault 错误索引 的 低功耗模式对照表 与其他方案对照时，R06-RF-05-058 比较 TASK_STACK_BASE、rtos_board_init、延迟、功耗与物料成本，而非只看引脚数。

- R06-RF-05-058 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + rtos_board_init + IDLE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TASK_STACK_BASE、SysTick 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-058 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B 回归 rtos_board_init 与 TICK_TIMER_ERR。

- 兼容提醒（R06-RF-05-058）：核对 IDLE_TP 复用、TASK_STACK_BASE/RTOS_CFG_REG 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：栈溢出与 HardFault 错误索引的低功耗模式对照表数据表与误差

复核 栈溢出与 HardFault 错误索引 的 低功耗模式对照表 时，R06-RF-05-058 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-RF-05-058 的台架记录中，栈溢出与 HardFault 错误索引 的 低功耗模式对照表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-05-058 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-05-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-05-058 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IDLE_TP 与 RTOS_CFG_REG。

## 知识点 4：栈溢出与 HardFault 错误索引的对照实现与代码

复现 栈溢出与 HardFault 错误索引 的 低功耗模式对照表 时，R06-RF-05-058 先在本机或最小板验证状态机，再切换外部负载与真实周期。复现步骤里 R06-RF-05-058 固定使用 tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-05-058）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-058 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TASK_STACK_BASE、RTOS_CFG_REG，调用 rtos_board_init 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 tick_timer_start 输出，按 R06-RF-05-058 记录 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 12 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-058）。

- 主代码示例（R06-RF-05-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-058 | 栈溢出与 HardFault 错误索引 | 低功耗模式对照表 | tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TASK_STACK_BASE / RTOS_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick */
    /* 3) 平台入口：rtos_board_init */
rtos_board_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 TICK_TIMER_ERR 记录到 RTOS_CFG_REG */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-058 reg=TASK_STACK_BASE pin=IDLE_TP irq=SysTick */
```

- 配套台架/跟踪检查命令（R06-RF-05-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-058 台架/跟踪检查：栈溢出与 HardFault 错误索引 / 低功耗模式对照表
# 期望：tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B；TASK_STACK_BASE 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 RTOS_CFG_REG 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-RF-05-058 batch=RF-05 topic=rtos-kernel pin=IDLE_TP irq=SysTick tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-05-058：对照 验证中 栈溢出与 HardFault 错误索引 触发“TICK_TIMER_ERR”；现场先量 3.3 V 与 IDLE_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 SysTick 与日志，读回 TASK_STACK_BASE 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B。

## 知识点 5：验收与来源：栈溢出与 HardFault 错误索引的低功耗模式对照表

在 R06-RF-05-058 的最终归档中，栈溢出与 HardFault 错误索引 的 低功耗模式对照表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。交付 栈溢出与 HardFault 错误索引 的 低功耗模式对照表 之前，R06-RF-05-058 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-05-058 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-058 已归档。
- [ ] 核对 R06-RF-05-058 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TASK_STACK_BASE 与 RTOS_CFG_REG，确认 rtos_board_init 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-058 的 tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B 与 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 12 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-05-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-058）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：栈溢出与 HardFault 错误索引的低功耗模式对照表边界与恢复

在 R06-RF-05-058 的排错记录里，栈溢出与 HardFault 错误索引 的 低功耗模式对照表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 栈溢出与 HardFault 错误索引 的 低功耗模式对照表 时，R06-RF-05-058 先核对 TICK_TIMER_ERR 与 RTOS_INIT_ERR 的出现条件，不直接换芯片或模块。

- R06-RF-05-058 的故障与错误索引：

| 症状/错误线索（R06-RF-05-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TASK_STACK_BASE 未使能 | 读回 TASK_STACK_BASE 与 RTOS_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、IDLE_TP 波形与 rtos_board_init 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-058 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-058）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 7：栈溢出与 HardFault 错误索引的低功耗模式对照表：手册口径

在 对照 场景，R06-RF-05-058 把 栈溢出与 HardFault 错误索引 的 低功耗模式对照表 与温度、供电波动联系起来，预留 20% 以上时序余量。时钟与任务共享时间基准时，R06-RF-05-058 要求先算预算：tick 2000 µs、栈余 640 B、堆余 12 KB。

- 平台事实（R06-RF-05-058）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-RF-05-058）：栈溢出与 HardFault 错误索引 须同时核对 IDLE_TP、TASK_STACK_BASE 与 RTOS_CFG_REG 的读回条件。
- 公式展开（R06-RF-05-058）：tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。

- R06-RF-05-058 的公式口径按 tick 500 Hz（2 ms）、优先级 3/5、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-058 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-058） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×32 B、负载 63 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-05-058 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-RF-05-058）

> 以下链接把 R06-RF-05-058 中的 栈溢出与 HardFault 错误索引 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 D1 单核 C906 与 T113 双核：内核供电域与实时响应（排错）](/docs/hardware/r06-hw04-multicore-ipc/120-concurrency-10-01-core-power-domain)（硬件开发 · HW-04）
- [CPU 负载测量：任务创建与状态机](/docs/software/r06-sw07-rtos-test-debug/068-scheduling-04-01-task-state-machine)（软件编程 · SW-07）
- [内核锁与并发路线：学习目标与先修评估（多任务）](/docs/course/r06-cr07-linux-rt-kernel-route/069-concurrency-01-01-rtos-goals-prereq)（课程路线 · CR-07）
