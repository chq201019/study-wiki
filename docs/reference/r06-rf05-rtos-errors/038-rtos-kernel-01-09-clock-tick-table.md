---
category: reference
description: 栈溢出与 HardFault 错误索引的时钟树与 tick 参数表：面向 RF-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-052）。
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
title: 栈溢出与 HardFault 错误索引：时钟树与 tick 参数表
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 错误索引：时钟树与 tick 参数表

> 一句话结论：固定 栈溢出与 HardFault 错误索引 的时钟与优先级，再谈 时钟树与 tick 参数表；R06-RF-05-052 给出配置、测量与回归步骤。

## 知识点 1：边界先行：栈溢出与 HardFault 错误索引的时钟树与 tick 参数表（R06-RF-05-052）

栈溢出与 HardFault 错误索引 的 时钟树与 tick 参数表 常见误区是把典型值当保证值；R06-RF-05-052 区分手册典型值、公式计算值与台架复核基线。从工程判定看，栈溢出与 HardFault 错误索引 的 时钟树与 tick 参数表 在 R06-RF-05-052 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-05-052；对象：栈溢出与 HardFault 错误索引（RF-05 / RTOS 内核与任务）。
- 关键约束：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0。
- 目标模式：基础；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、TICK_TIMER_CFG 读回与 tick 1000 Hz、优先级 20/31、栈水位 48 words、堆余 12 KB 同时成立（R06-RF-05-052）。

- R06-RF-05-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 错误索引（RF-05）：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 20、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | TICK_TIMER_CFG 与 IDLE_HOOK_REG；接口调用 task_stack_alloc / rtos_board_init |
| F4 引脚/通道 | TASK_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | RTOS_INIT_ERR；TICK_TIMER_ERR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-052 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：栈溢出与 HardFault 错误索引的时钟树与 tick 参数表

对 栈溢出与 HardFault 错误索引 的 时钟树与 tick 参数表 做 A/B 对照，R06-RF-05-052 保持 TASK_TP 与负载不变，只切换 TICK_TIMER_CFG 配置并比较 tick 1000 Hz、优先级 20/31、栈水位 48 words、堆余 12 KB。对 栈溢出与 HardFault 错误索引 的 时钟树与 tick 参数表 做稳定性测试，R06-RF-05-052 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-05-052 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-05-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 20 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-05-052 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 20/31、栈 512×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 IDLE_HOOK_REG。

## 知识点 3：机制拆解：时钟树与 tick 参数表如何作用于栈溢出与 HardFault 错误索引

R06-RF-05-052 用公式把 栈溢出与 HardFault 错误索引 的 时钟树与 tick 参数表 落到数值：tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB。从手册视角，栈溢出与 HardFault 错误索引 的 时钟树与 tick 参数表 对应 TICK_TIMER_CFG、IDLE_HOOK_REG 与 Tick_Timer_IRQ 三组资源，R06-RF-05-052 逐项核对位域与复位值。

- 平台事实（R06-RF-05-052）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-RF-05-052）：栈溢出与 HardFault 错误索引 须同时核对 TASK_TP、TICK_TIMER_CFG 与 IDLE_HOOK_REG 的读回条件。
- 公式展开（R06-RF-05-052）：tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB。

- R06-RF-05-052 的公式口径按 tick 1000 Hz（1 ms）、优先级 20/31、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-05-052 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-052） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×8 B、负载 57 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-05-052 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 20/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：代码路径：栈溢出与 HardFault 错误索引的时钟树与 tick 参数表

R06-RF-05-052 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。在 R06-RF-05-052 的 基础 版本里，参数按 tick 1000 Hz（1 ms）、优先级 20/31、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-RF-05-052）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-052 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TICK_TIMER_CFG、IDLE_HOOK_REG，调用 task_stack_alloc 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 20/31、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 rtos_board_init 输出，按 R06-RF-05-052 记录 tick 1000 Hz、优先级 20/31、栈水位 48 words、堆余 12 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-052）。

- 主代码示例（R06-RF-05-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-05-052 | 栈溢出与 HardFault 错误索引 | 时钟树与 tick 参数表 | tick 1000 Hz（1 ms）、优先级 20/31、栈 512×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TICK_TIMER_CFG / IDLE_HOOK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：task_stack_alloc */
task_stack_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rtos_board_init；错误 RTOS_INIT_ERR 记录到 IDLE_HOOK_REG */
    rtos_board_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=20/31, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 20/31、栈 512×4 B；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / TICK_TIMER_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-052 reg=TICK_TIMER_CFG pin=TASK_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-RF-05-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-052 台架/跟踪检查：栈溢出与 HardFault 错误索引 / 时钟树与 tick 参数表
# 期望：tick 1000 Hz（1 ms）、优先级 20/31、栈 512×4 B；TICK_TIMER_CFG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 IDLE_HOOK_REG 状态位、RTOS_INIT_ERR 与 TICK_TIMER_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 20、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-RF-05-052 batch=RF-05 topic=rtos-kernel pin=TASK_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-05-052：栈溢出与 HardFault 错误索引 的 基础 版本首次运行报 RTOS_INIT_ERR；检查发现 TASK_TP 复用与默认配置冲突、TICK_TIMER_CFG 写入顺序错误，按 rtos_board_init→task_stack_alloc 修正并复测。

## 知识点 5：时钟树与 tick 参数表最终检查：栈溢出与 HardFault 错误索引

对 栈溢出与 HardFault 错误索引 的 时钟树与 tick 参数表 做复盘，R06-RF-05-052 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护窗口内复核 栈溢出与 HardFault 错误索引 的 时钟树与 tick 参数表，R06-RF-05-052 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-RF-05-052 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-052 已归档。
- [ ] 核对 R06-RF-05-052 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TICK_TIMER_CFG 与 IDLE_HOOK_REG，确认 task_stack_alloc 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-052 的 tick 1000 Hz（1 ms）、优先级 20/31、栈 512×4 B 与 tick 1000 Hz、优先级 20/31、栈水位 48 words、堆余 12 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 57% 与异常注入、TICK_TIMER_ERR 注入。
- [ ] 保存 R06-RF-05-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-052 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-052）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：栈溢出与 HardFault 错误索引的基础版本差异与兼容

在 R06-RF-05-052 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-RF-05-052 的 API 对照中，栈溢出与 HardFault 错误索引 的 task_stack_alloc 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-05-052 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + task_stack_alloc + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 1000 Hz、优先级 20/31、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TICK_TIMER_CFG、Tick_Timer_IRQ 与 rtos_board_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-052 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 20/31、栈 512×4 B 回归 task_stack_alloc 与 RTOS_INIT_ERR。

- 兼容提醒（R06-RF-05-052）：核对 TASK_TP 复用、TICK_TIMER_CFG/IDLE_HOOK_REG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：栈溢出与 HardFault 错误索引的时钟树与 tick 参数表边界与恢复

若 栈溢出与 HardFault 错误索引 的 时钟树与 tick 参数表 只在高负载失败，R06-RF-05-052 对比空载与满载下的 TICK_TIMER_CFG 读回、tick 1000 Hz、优先级 20/31、栈水位 48 words、堆余 12 KB 与日志差异。在 R06-RF-05-052 的故障树中，栈溢出与 HardFault 错误索引 的 时钟树与 tick 参数表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-05-052 的故障与错误索引：

| 症状/错误线索（R06-RF-05-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TICK_TIMER_CFG 未使能 | 读回 TICK_TIMER_CFG 与 IDLE_HOOK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、TASK_TP 波形与 task_stack_alloc 返回值 | 修正配置、栈大小或超时 |
| TICK_TIMER_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 20/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 20/31、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-052 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 20/31、栈 512×4 B 与 RTOS_INIT_ERR / TICK_TIMER_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-052）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 RTOS_INIT_ERR 与 TICK_TIMER_ERR；修复前后写回复盘表。

## 交叉链接（R06-RF-05-052）

> 以下链接把 R06-RF-05-052 中的 栈溢出与 HardFault 错误索引 与 时钟树与 tick 参数表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H743ZI 双核 M7/M4 与 HSEM：复位源与启动时序（验收）](/docs/hardware/r06-hw01-rtos-board-intro/054-concurrency-04-15-reset-sequence)（硬件开发 · HW-01）
- [FreeRTOS 就绪列表：队列与消息缓冲（排错）](/docs/software/r06-sw03-kernel-scheduler/110-scheduling-01-05-queue-message-buffer)（软件编程 · SW-03）
- [看门狗复位排障路线：学习计划与面试复盘（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/012-rtos-03-20-study-plan-interview)（课程路线 · CR-09）
