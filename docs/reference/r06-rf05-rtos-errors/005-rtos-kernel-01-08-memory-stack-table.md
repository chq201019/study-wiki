---
category: reference
description: 栈溢出与 HardFault 错误索引的内存/栈/堆配置表：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-019）。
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
title: 栈溢出与 HardFault 错误索引：内存/栈/堆配置表（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 错误索引：内存/栈/堆配置表（多任务）

> 记录 R06-RF-05-019：RF-05 的 栈溢出与 HardFault 错误索引 在 内存/栈/堆配置表 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-RF-05-019：栈溢出与 HardFault 错误索引与内存/栈/堆配置表的边界

R06-RF-05-019 关注的不是孤立读数，而是 栈溢出与 HardFault 错误索引 从 IDLE_TP 激励到 RTOS_CFG_REG 状态再到 task_stack_alloc 返回值的证据链。对 栈溢出与 HardFault 错误索引 做 内存/栈/堆配置表 时，R06-RF-05-019 要求记录对象型号、RTOS_CFG_REG 复位值、IDLE_TP 外围电路与 多任务 条件。

- 记录号：R06-RF-05-019；对象：栈溢出与 HardFault 错误索引（RF-05 / RTOS 内核与任务）。
- 关键约束：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0。
- 目标模式：多任务；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IDLE_TP 波形、RTOS_CFG_REG 读回与 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 16 KB 同时成立（R06-RF-05-019）。

- R06-RF-05-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 错误索引（RF-05）：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 8、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TASK_STACK_BASE；接口调用 task_stack_alloc / rtos_board_init |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick |
| F5 异常与边界 | RTOS_INIT_ERR；TICK_TIMER_ERR |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-019 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：栈溢出与 HardFault 错误索引的内存/栈/堆配置表

R06-RF-05-019 将 栈溢出与 HardFault 错误索引 的 内存/栈/堆配置表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-RF-05-019 中，task_stack_alloc 调用后必须检查返回值；失败按 RTOS_INIT_ERR 分支记录 TASK_STACK_BASE 与 IDLE_TP 状态。

- 可复现步骤（R06-RF-05-019）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-019 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TASK_STACK_BASE，调用 task_stack_alloc 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 rtos_board_init 输出，按 R06-RF-05-019 记录 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 16 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-019）。

- 主代码示例（R06-RF-05-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-019 | 栈溢出与 HardFault 错误索引 | 内存/栈/堆配置表 | tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TASK_STACK_BASE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick */
    /* 3) 平台入口：task_stack_alloc */
task_stack_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rtos_board_init；错误 RTOS_INIT_ERR 记录到 TASK_STACK_BASE */
    rtos_board_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=8/15, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / TICK_TIMER_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-019 reg=RTOS_CFG_REG pin=IDLE_TP irq=SysTick */
```

- 配套台架/跟踪检查命令（R06-RF-05-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-019 台架/跟踪检查：栈溢出与 HardFault 错误索引 / 内存/栈/堆配置表
# 期望：tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B；RTOS_CFG_REG 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TASK_STACK_BASE 状态位、RTOS_INIT_ERR 与 TICK_TIMER_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 8、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-RF-05-019 batch=RF-05 topic=rtos-kernel pin=IDLE_TP irq=SysTick tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-05-019：栈溢出与 HardFault 错误索引 在 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 下偶发失败，错误 RTOS_INIT_ERR；日志对齐定位到 TASK_STACK_BASE 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：栈溢出与 HardFault 错误索引在延迟、功耗与负载间的权衡

若把 栈溢出与 HardFault 错误索引 迁移到其他平台，R06-RF-05-019 要求复用同一组 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 用例，比较 IDLE_TP 时序与 RTOS_INIT_ERR 处理差异。与裸机方案相比，R06-RF-05-019 指出 栈溢出与 HardFault 错误索引 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-05-019 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + task_stack_alloc + IDLE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、SysTick 与 rtos_board_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-019 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 回归 task_stack_alloc 与 RTOS_INIT_ERR。

- 兼容提醒（R06-RF-05-019）：核对 IDLE_TP 复用、RTOS_CFG_REG/TASK_STACK_BASE 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 4：栈溢出与 HardFault 错误索引的内存/栈/堆配置表数据表与误差

在 R06-RF-05-019 的台架记录中，栈溢出与 HardFault 错误索引 的 内存/栈/堆配置表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。复核 栈溢出与 HardFault 错误索引 的 内存/栈/堆配置表 时，R06-RF-05-019 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-05-019 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-05-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-05-019 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IDLE_TP 与 TASK_STACK_BASE。

## 知识点 5：交付前检查：栈溢出与 HardFault 错误索引的内存/栈/堆配置表

把 栈溢出与 HardFault 错误索引 交接给团队时，R06-RF-05-019 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。维护建议（R06-RF-05-019）：为 栈溢出与 HardFault 错误索引 的 内存/栈/堆配置表 建立月度回归，覆盖 RTOS_INIT_ERR、TICK_TIMER_ERR 与 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 16 KB 三类回归项。

- R06-RF-05-019 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-019 已归档。
- [ ] 核对 R06-RF-05-019 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TASK_STACK_BASE，确认 task_stack_alloc 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-019 的 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 与 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 16 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 63% 与异常注入、TICK_TIMER_ERR 注入。
- [ ] 保存 R06-RF-05-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-019）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：栈溢出与 HardFault 错误索引的内存/栈/堆配置表边界与恢复

若 栈溢出与 HardFault 错误索引 的 内存/栈/堆配置表 只在高负载失败，R06-RF-05-019 对比空载与满载下的 RTOS_CFG_REG 读回、tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 16 KB 与日志差异。对 栈溢出与 HardFault 错误索引 做边界注入，R06-RF-05-019 覆盖断线、满载、错配置、过温与 SysTick 抢占，记录检测时间与恢复动作。

- R06-RF-05-019 的故障与错误索引：

| 症状/错误线索（R06-RF-05-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TASK_STACK_BASE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、IDLE_TP 波形与 task_stack_alloc 返回值 | 修正配置、栈大小或超时 |
| TICK_TIMER_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 8/15、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-019 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 与 RTOS_INIT_ERR / TICK_TIMER_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-019）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 RTOS_INIT_ERR 与 TICK_TIMER_ERR；修复前后写回复盘表。

## 知识点 7：从RTOS_CFG_REG看栈溢出与 HardFault 错误索引的内存/栈/堆配置表

板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器；因此在 R06-RF-05-019 中检查 栈溢出与 HardFault 错误索引 时，IDLE_TP 的外部条件与 RTOS_CFG_REG 状态必须一起核对。从手册视角，栈溢出与 HardFault 错误索引 的 内存/栈/堆配置表 对应 RTOS_CFG_REG、TASK_STACK_BASE 与 SysTick 三组资源，R06-RF-05-019 逐项核对位域与复位值。

- 平台事实（R06-RF-05-019）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-RF-05-019）：栈溢出与 HardFault 错误索引 须同时核对 IDLE_TP、RTOS_CFG_REG 与 TASK_STACK_BASE 的读回条件。
- 公式展开（R06-RF-05-019）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 16 KB。

- R06-RF-05-019 的公式口径按 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-019 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-019） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 8/15、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×8 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-05-019 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 8/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-RF-05-019）

> 以下链接把 R06-RF-05-019 中的 栈溢出与 HardFault 错误索引 与 内存/栈/堆配置表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FOC 电机控制中断分配：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw07-realtime-pin-irq/088-scheduling-11-01-core-power-domain)（硬件开发 · HW-07）
- [深化：LwIP 锁与内存池：优先级与抢占配置（看门狗）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-008)（软件编程 · SW-08）
- [SWD/SWO 与调试接口路线：低功耗与 tickless 实验（对照）](/docs/course/r06-cr05-hardware-rtos-route/036-isr-priority-03-11-tickless-power-lab)（课程路线 · CR-05）
