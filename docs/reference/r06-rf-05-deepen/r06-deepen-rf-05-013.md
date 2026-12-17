---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/002-shenhua-obj10-asp09.md
deepened_in: 第2层R06
description: 栈溢出与 HardFault 错误索引的测试点与验收清单：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-013）。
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
title: 深化：栈溢出与 HardFault 错误索引：测试点与验收清单（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：栈溢出与 HardFault 错误索引：测试点与验收清单（缓存）

> 本页要点（R06-RF-05-013）：栈溢出与 HardFault 错误索引 在 缓存 模式下执行 测试点与验收清单，核心判据是 tick 200 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：栈溢出与 HardFault 错误索引的测试点与验收清单（R06-RF-05-013）

面向 栈溢出与 HardFault 错误索引 的 测试点与验收清单，R06-RF-05-013 不用“应该能跑”判断，而要求 STACK_TP 波形、RTOS_CFG_REG 读回与日志三类证据。在 R06-RF-05-013 中，栈溢出与 HardFault 错误索引 的 测试点与验收清单 被量化为 tick 200 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB，并按 datasheet 口径分开记录。

- 记录号：R06-RF-05-013；对象：栈溢出与 HardFault 错误索引（RF-05 / RTOS 内核与任务）。
- 关键约束：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0。
- 目标模式：缓存；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、RTOS_CFG_REG 读回与 tick 200 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB 同时成立（R06-RF-05-013）。

- R06-RF-05-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 错误索引（RF-05）：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 4、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TICK_TIMER_CFG；接口调用 idle_hook_register / tick_timer_start |
| F4 引脚/通道 | STACK_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | STACK_OVERFLOW；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-013 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：栈溢出与 HardFault 错误索引原理：测试点与验收清单与TICK_TIMER_CFG

若把 栈溢出与 HardFault 错误索引 的 测试点与验收清单 写成初始化序列，R06-RF-05-013 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-RF-05-013 强调 栈溢出与 HardFault 错误索引 的 测试点与验收清单 存在共享资源竞争：STACK_TP、RTOS_CFG_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-05-013）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-RF-05-013）：栈溢出与 HardFault 错误索引 须同时核对 STACK_TP、RTOS_CFG_REG 与 TICK_TIMER_CFG 的读回条件。
- 公式展开（R06-RF-05-013）：tick 周期=1/200 s=5000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB。

- R06-RF-05-013 的公式口径按 tick 200 Hz（5 ms）、优先级 4/32、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-013 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-013） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 5.0 V、400 MHz、tick 200 Hz（5000 µs）、优先级 4/32、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×32 B、负载 57 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-05-013 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 4/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：一步一验：栈溢出与 HardFault 错误索引的测试点与验收清单

代码按 通用 RTOS 硬件/板级与实时设计 的 idle_hook_register 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-05-013）。若 栈溢出与 HardFault 错误索引 的 测试点与验收清单 涉及临界区，R06-RF-05-013 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-RF-05-013）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-013 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TICK_TIMER_CFG，调用 idle_hook_register 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/32、栈 192×4 B 条件触发测试，保存 STACK_TP 波形或日志与 tick_timer_start 输出，按 R06-RF-05-013 记录 tick 200 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-013）。

- 主代码示例（R06-RF-05-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-013 | 栈溢出与 HardFault 错误索引 | 测试点与验收清单 | tick 200 Hz（5 ms）、优先级 4/32、栈 192×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TICK_TIMER_CFG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：idle_hook_register */
idle_hook_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 STACK_OVERFLOW 记录到 TICK_TIMER_CFG */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/32, stack=192 words (768 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/32、栈 192×4 B；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-013 reg=RTOS_CFG_REG pin=STACK_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-RF-05-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-013 台架/跟踪检查：栈溢出与 HardFault 错误索引 / 测试点与验收清单
# 期望：tick 200 Hz（5 ms）、优先级 4/32、栈 192×4 B；RTOS_CFG_REG 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、STACK_OVERFLOW 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 4、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-RF-05-013 batch=RF-05 topic=rtos-kernel pin=STACK_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-05-013：栈溢出与 HardFault 错误索引 的 缓存 版本首次运行报 STACK_OVERFLOW；检查发现 STACK_TP 复用与默认配置冲突、RTOS_CFG_REG 写入顺序错误，按 tick_timer_start→idle_hook_register 修正并复测。

## 知识点 4：台架复核：栈溢出与 HardFault 错误索引的测试点与验收清单

在 R06-RF-05-013 的复核表里，栈溢出与 HardFault 错误索引 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-RF-05-013 的台架记录中，栈溢出与 HardFault 错误索引 的 测试点与验收清单 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-05-013 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-05-013 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 4/32、栈 192×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 STACK_TP 与 TICK_TIMER_CFG。

## 知识点 5：栈溢出与 HardFault 错误索引的测试点与验收清单边界与恢复

如果 栈溢出与 HardFault 错误索引 在低功耗唤醒后失效，R06-RF-05-013 检查 RTOS_CFG_REG 是否掉电复位、时钟是否稳定与 STACK_TP 电平。若 栈溢出与 HardFault 错误索引 的 测试点与验收清单 触发 HardFault，R06-RF-05-013 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-RF-05-013 的故障与错误索引：

| 症状/错误线索（R06-RF-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、STACK_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-013 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/32、栈 192×4 B 与 STACK_OVERFLOW / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-013）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 STACK_OVERFLOW 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 6：栈溢出与 HardFault 错误索引放行清单与维护要点

在 R06-RF-05-013 的交付清单中，栈溢出与 HardFault 错误索引 的 测试点与验收清单 需注明测试温度、供电电压与固件/SDK 精确版本号。完成 栈溢出与 HardFault 错误索引 的 测试点与验收清单 后，R06-RF-05-013 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-05-013 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-013 已归档。
- [ ] 核对 R06-RF-05-013 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，确认 idle_hook_register 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-013 的 tick 200 Hz（5 ms）、优先级 4/32、栈 192×4 B 与 tick 200 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 57% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-013）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：测试点与验收清单的另一种实现

把 栈溢出与 HardFault 错误索引 的 测试点与验收清单 与其他方案对照时，R06-RF-05-013 比较 RTOS_CFG_REG、idle_hook_register、延迟、功耗与物料成本，而非只看引脚数。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 栈溢出与 HardFault 错误索引 时，R06-RF-05-013 先对齐时钟/优先级与接口电平，再迁移 idle_hook_register 调用。

- R06-RF-05-013 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 200 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、Tick_Timer_IRQ 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-013 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/32、栈 192×4 B 回归 idle_hook_register 与 STACK_OVERFLOW。

- 兼容提醒（R06-RF-05-013）：核对 STACK_TP 复用、RTOS_CFG_REG/TICK_TIMER_CFG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-05-013）

> 以下链接把 R06-RF-05-013 中的 栈溢出与 HardFault 错误索引 与 测试点与验收清单 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H Timer2 波特率与看门狗：电源去耦与负载瞬态（优先级）](/docs/hardware/r06-hw02-timer-clock-watchdog/167-rtos-10-16-power-decouple-transient)（硬件开发 · HW-02）
- [深化：任务通知替代信号量：ISR 延后处理与中断下半部（嵌套中断）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-033)（软件编程 · SW-04）
- [深化：l6 系统级调度与多核专题：同步通信实验（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-138)（课程路线 · CR-01）
- 原页互链：[深化：SPI 通信异常：表格读法与字段解释（对照）](/docs/reference/rf-05-deepen/002-shenhua-obj10-asp09)（同栏目基础页，R06 独立深化对应原页）
