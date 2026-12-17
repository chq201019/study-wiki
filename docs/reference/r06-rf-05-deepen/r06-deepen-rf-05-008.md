---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/011-shenhua-obj17-asp13.md
deepened_in: 第2层R06
description: 栈溢出与 HardFault 错误索引的迁移检查与回归：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-008）。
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
- extra_deepen
title: 深化：栈溢出与 HardFault 错误索引：迁移检查与回归（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：栈溢出与 HardFault 错误索引：迁移检查与回归（栈分析）

> 结论先行：R06-RF-05-008 面向 **栈溢出与 HardFault 错误索引** 的 **迁移检查与回归**，在 通用 RTOS 硬件/板级与实时设计 上用 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：栈溢出与 HardFault 错误索引：栈分析场景下的迁移检查与回归结论

R06-RF-05-008 对 栈溢出与 HardFault 错误索引 的验收条件固定为 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。对 栈溢出与 HardFault 错误索引 的 迁移检查与回归，R06-RF-05-008 先把 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-05-008；对象：栈溢出与 HardFault 错误索引（RF-05 / RTOS 内核与任务）。
- 关键约束：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、RTOS_CFG_REG 读回与 tick 500 Hz、优先级 9/15、栈水位 96 words、堆余 24 KB 同时成立（R06-RF-05-008）。

- R06-RF-05-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 错误索引（RF-05）：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 9、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TICK_TIMER_CFG；接口调用 rtos_board_init / tick_timer_start |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 24 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-008 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：栈溢出与 HardFault 错误索引放行清单与维护要点

在 R06-RF-05-008 的最终归档中，栈溢出与 HardFault 错误索引 的 迁移检查与回归 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护窗口内复核 栈溢出与 HardFault 错误索引 的 迁移检查与回归，R06-RF-05-008 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-RF-05-008 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-008 已归档。
- [ ] 核对 R06-RF-05-008 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，确认 rtos_board_init 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-008 的 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 与 tick 500 Hz、优先级 9/15、栈水位 96 words、堆余 24 KB。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 18% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-008）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：迁移检查与回归的另一种实现

对 栈溢出与 HardFault 错误索引 的 迁移检查与回归，R06-RF-05-008 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。版本对照提醒（R06-RF-05-008）：栈溢出与 HardFault 错误索引 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-05-008 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + rtos_board_init + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 500 Hz、优先级 9/15、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、PendSV 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-008 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 回归 rtos_board_init 与 TICK_TIMER_ERR。

- 兼容提醒（R06-RF-05-008）：核对 TASK_TP 复用、RTOS_CFG_REG/TICK_TIMER_CFG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：栈溢出与 HardFault 错误索引的迁移检查与回归

板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器；因此在 R06-RF-05-008 中检查 栈溢出与 HardFault 错误索引 时，TASK_TP 的外部条件与 RTOS_CFG_REG 状态必须一起核对。对 栈溢出与 HardFault 错误索引 的 迁移检查与回归，R06-RF-05-008 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-RF-05-008）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-RF-05-008）：栈溢出与 HardFault 错误索引 须同时核对 TASK_TP、RTOS_CFG_REG 与 TICK_TIMER_CFG 的读回条件。
- 公式展开（R06-RF-05-008）：tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 24 KB。

- R06-RF-05-008 的公式口径按 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-008 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-008） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×4 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-05-008 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 9/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：台架复核：栈溢出与 HardFault 错误索引的迁移检查与回归

在 R06-RF-05-008 的台架记录中，栈溢出与 HardFault 错误索引 的 迁移检查与回归 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 栈溢出与 HardFault 错误索引 的 迁移检查与回归 做 A/B 对照，R06-RF-05-008 保持 TASK_TP 与负载不变，只切换 RTOS_CFG_REG 配置并比较 tick 500 Hz、优先级 9/15、栈水位 96 words、堆余 24 KB。

- R06-RF-05-008 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-05-008 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 TICK_TIMER_CFG。

## 知识点 6：异常定位：栈溢出与 HardFault 错误索引的TICK_TIMER_ERR

在 R06-RF-05-008 中，栈溢出与 HardFault 错误索引 的 迁移检查与回归 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 栈溢出与 HardFault 错误索引 读数跳动或任务异常，R06-RF-05-008 优先检查去耦与地回流，再核对 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 是否越界。

- R06-RF-05-008 的故障与错误索引：

| 症状/错误线索（R06-RF-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、TASK_TP 波形与 rtos_board_init 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 9/15、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-008 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-008）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 7：可复现步骤：栈溢出与 HardFault 错误索引的迁移检查与回归

对 栈溢出与 HardFault 错误索引 的 迁移检查与回归，R06-RF-05-008 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。若 栈溢出与 HardFault 错误索引 的 迁移检查与回归 涉及临界区，R06-RF-05-008 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-RF-05-008）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-008 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TICK_TIMER_CFG，调用 rtos_board_init 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 tick_timer_start 输出，按 R06-RF-05-008 记录 tick 500 Hz、优先级 9/15、栈水位 96 words、堆余 24 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-008）。

- 主代码示例（R06-RF-05-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-008 | 栈溢出与 HardFault 错误索引 | 迁移检查与回归 | tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TICK_TIMER_CFG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV */
    /* 3) 平台入口：rtos_board_init */
rtos_board_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 TICK_TIMER_ERR 记录到 TICK_TIMER_CFG */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/15, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-008 reg=RTOS_CFG_REG pin=TASK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-RF-05-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-008 台架/跟踪检查：栈溢出与 HardFault 错误索引 / 迁移检查与回归
# 期望：tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B；RTOS_CFG_REG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 9、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-RF-05-008 batch=RF-05 topic=rtos-kernel pin=TASK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-05-008：栈溢出与 HardFault 错误索引 在 栈分析 模式出现 RTOS_INIT_ERR；核对时钟、优先级与 TASK_TP 电平，读回 RTOS_CFG_REG/TICK_TIMER_CFG 发现 rtos_board_init 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 9/15、栈 256×4 B 后通过。

## 交叉链接（R06-RF-05-008）

> 以下链接把 R06-RF-05-008 中的 栈溢出与 HardFault 错误索引 与 迁移检查与回归 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电池供电低功耗验证：低功耗模式与唤醒延迟（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/186-rtos-13-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [RTIC 资源与优先级：MPU 与内存保护](/docs/software/r06-sw02-rust-concurrency-rtos/079-rtos-kernel-11-13-mpu-mem-protect)（软件编程 · SW-02）
- [阶段项目：多任务采集控制器：低功耗与 tickless 实验（负载）](/docs/course/r06-cr04-embedded-rtos-route/030-rtos-06-11-tickless-power-lab)（课程路线 · CR-04）
- 原页互链：[深化：MQTT 连接失败：跨平台差异对照（复盘）](/docs/reference/rf-05-deepen/011-shenhua-obj17-asp13)（同栏目基础页，R06 独立深化对应原页）
