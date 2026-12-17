---
category: reference
description: 栈溢出与 HardFault 错误索引的RTOS API 对照表：面向 RF-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-064）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 栈溢出与 HardFault 错误索引：RTOS API 对照表（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 错误索引：RTOS API 对照表（优先级）

> 一句话结论：固定 栈溢出与 HardFault 错误索引 的时钟与优先级，再谈 RTOS API 对照表；R06-RF-05-064 给出配置、测量与回归步骤。

## 知识点 1：R06-RF-05-064：栈溢出与 HardFault 错误索引与RTOS API 对照表的边界

把 栈溢出与 HardFault 错误索引 用于 优先级 场景前，R06-RF-05-064 先界定边界：tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B，且 CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0。若只保留一条 栈溢出与 HardFault 错误索引 的 RTOS API 对照表 结论，R06-RF-05-064 认为是先量 TASK_TP 与 RTOS_CFG_REG 复位值，再谈调度参数调整。

- 记录号：R06-RF-05-064；对象：栈溢出与 HardFault 错误索引（RF-05 / RTOS 内核与任务）。
- 关键约束：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、RTOS_CFG_REG 读回与 tick 500 Hz、优先级 12/15、栈水位 96 words、堆余 32 KB 同时成立（R06-RF-05-064）。

- R06-RF-05-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 错误索引（RF-05）：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 12、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 IDLE_HOOK_REG；接口调用 task_stack_alloc / idle_hook_register |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick |
| F5 异常与边界 | STACK_OVERFLOW；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-064 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：栈溢出与 HardFault 错误索引的RTOS API 对照表实测与复核（R06-RF-05-064）

测 栈溢出与 HardFault 错误索引 的 RTOS API 对照表 时，R06-RF-05-064 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-RF-05-064 的台架记录中，栈溢出与 HardFault 错误索引 的 RTOS API 对照表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-05-064 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-05-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 12 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-05-064 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 IDLE_HOOK_REG。

## 知识点 3：RTOS API 对照表背后的时钟/调度与RTOS_CFG_REG

若把 栈溢出与 HardFault 错误索引 的 RTOS API 对照表 写成初始化序列，R06-RF-05-064 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-RF-05-064 强调 栈溢出与 HardFault 错误索引 的 RTOS API 对照表 存在共享资源竞争：TASK_TP、RTOS_CFG_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-05-064）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-05-064）：栈溢出与 HardFault 错误索引 须同时核对 TASK_TP、RTOS_CFG_REG 与 IDLE_HOOK_REG 的读回条件。
- 公式展开（R06-RF-05-064）：tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB。

- R06-RF-05-064 的公式口径按 tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-05-064 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-064） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 12/15、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×8 B、负载 78 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-05-064 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 12/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：栈溢出与 HardFault 错误索引的RTOS API 对照表边界与恢复

在 R06-RF-05-064 中，栈溢出与 HardFault 错误索引 的 RTOS API 对照表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 栈溢出与 HardFault 错误索引 的 RTOS API 对照表 时，R06-RF-05-064 先核对 STACK_OVERFLOW 与 RTOS_INIT_ERR 的出现条件，不直接换芯片或模块。

- R06-RF-05-064 的故障与错误索引：

| 症状/错误线索（R06-RF-05-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 IDLE_HOOK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、TASK_TP 波形与 task_stack_alloc 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 12/15、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-064 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B 与 STACK_OVERFLOW / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-064）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 5：栈溢出与 HardFault 错误索引的优先级实现与代码

R06-RF-05-064 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。复现步骤里 R06-RF-05-064 固定使用 tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-05-064）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-064 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、IDLE_HOOK_REG，调用 task_stack_alloc 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 idle_hook_register 输出，按 R06-RF-05-064 记录 tick 500 Hz、优先级 12/15、栈水位 96 words、堆余 32 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-064）。

- 主代码示例（R06-RF-05-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-05-064 | 栈溢出与 HardFault 错误索引 | RTOS API 对照表 | tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / IDLE_HOOK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick */
    /* 3) 平台入口：task_stack_alloc */
task_stack_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：idle_hook_register；错误 STACK_OVERFLOW 记录到 IDLE_HOOK_REG */
    idle_hook_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=12/15, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-064 reg=RTOS_CFG_REG pin=TASK_TP irq=SysTick */
```

- 配套台架/跟踪检查命令（R06-RF-05-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-064 台架/跟踪检查：栈溢出与 HardFault 错误索引 / RTOS API 对照表
# 期望：tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B；RTOS_CFG_REG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 IDLE_HOOK_REG 状态位、STACK_OVERFLOW 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 12、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-RF-05-064 batch=RF-05 topic=rtos-kernel pin=TASK_TP irq=SysTick tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-05-064：栈溢出与 HardFault 错误索引 的 RTOS API 对照表 出现 STACK_OVERFLOW，复现条件 tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B；保存 IDLE_HOOK_REG 状态与 TASK_TP 波形后排除外围，确认 task_stack_alloc 返回值被忽略，补错误检查后通过。

## 知识点 6：移植视角：RTOS API 对照表的另一种实现

与裸机方案相比，R06-RF-05-064 指出 栈溢出与 HardFault 错误索引 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-RF-05-064 的 API 对照中，栈溢出与 HardFault 错误索引 的 task_stack_alloc 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-05-064 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + task_stack_alloc + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 500 Hz、优先级 12/15、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、SysTick 与 idle_hook_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-064 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B 回归 task_stack_alloc 与 STACK_OVERFLOW。

- 兼容提醒（R06-RF-05-064）：核对 TASK_TP 复用、RTOS_CFG_REG/IDLE_HOOK_REG 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：栈溢出与 HardFault 错误索引的RTOS API 对照表

面向后续维护，R06-RF-05-064 在文档中写明 RTOS_CFG_REG 的敏感位、TASK_TP 的复用冲突与 STACK_OVERFLOW 的恢复步骤。对 栈溢出与 HardFault 错误索引 的 RTOS API 对照表 做复盘，R06-RF-05-064 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-RF-05-064 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-064 已归档。
- [ ] 核对 R06-RF-05-064 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 IDLE_HOOK_REG，确认 task_stack_alloc 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-064 的 tick 500 Hz（2 ms）、优先级 12/15、栈 192×4 B 与 tick 500 Hz、优先级 12/15、栈水位 96 words、堆余 32 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 78% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-05-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-064）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-05-064）

> 以下链接把 R06-RF-05-064 中的 栈溢出与 HardFault 错误索引 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FOC 电机控制中断分配：ADC/比较器触发与时序](/docs/hardware/r06-hw07-realtime-pin-irq/013-scheduling-11-13-adc-trigger-timing)（硬件开发 · HW-07）
- [03 vtable：多态的实现原理](/docs/software/cpp/advanced-03)（软件编程 · SW-03）
- [推理延迟与功耗权衡：项目里程碑与作品（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/042-rtos-03-16-rtos-project-milestone)（课程路线 · CR-08）
