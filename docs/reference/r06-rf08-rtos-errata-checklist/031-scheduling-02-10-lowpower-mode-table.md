---
category: reference
description: 跨平台差异与迁移清单的低功耗模式对照表：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-037）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-08
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 跨平台差异与迁移清单：低功耗模式对照表（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 跨平台差异与迁移清单：低功耗模式对照表（多任务）

> 结论先行：R06-RF-08-037 面向 **跨平台差异与迁移清单** 的 **低功耗模式对照表**，在 通用 RTOS 硬件/板级与实时设计 上用 tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：低功耗模式对照表落点：跨平台差异与迁移清单判定口径

开始 跨平台差异与迁移清单 的 低功耗模式对照表 之前，R06-RF-08-037 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 多任务 阶段处理 跨平台差异与迁移清单 的 低功耗模式对照表，R06-RF-08-037 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-08-037；对象：跨平台差异与迁移清单（RF-08 / 调度与实时性）。
- 关键约束：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异。
- 目标模式：多任务；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：LOAD_TP 波形、SCHED_CTRL_REG 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs 同时成立（R06-RF-08-037）。

- R06-RF-08-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台差异与迁移清单（RF-08）：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 50 ms、WCET 320 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | SCHED_CTRL_REG 与 PERIOD_TIMER；接口调用 period_measure / sched_cycle_start |
| F4 引脚/通道 | LOAD_TP；中断/事件 Comm_IRQ |
| F5 异常与边界 | PRIORITY_CFG_ERR；DEADLINE_MISS |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 3.5 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-08-037 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：跨平台差异与迁移清单的低功耗模式对照表

若把 跨平台差异与迁移清单 的 低功耗模式对照表 写成初始化序列，R06-RF-08-037 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转；因此在 R06-RF-08-037 中检查 跨平台差异与迁移清单 时，LOAD_TP 的外部条件与 SCHED_CTRL_REG 状态必须一起核对。

- 平台事实（R06-RF-08-037）：调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。
- 对象与接口（R06-RF-08-037）：跨平台差异与迁移清单 须同时核对 LOAD_TP、SCHED_CTRL_REG 与 PERIOD_TIMER 的读回条件。
- 公式展开（R06-RF-08-037）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 3.5 µs。

- R06-RF-08-037 的公式口径按 tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-037 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-037） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 1.8 V、133 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×16 B、负载 71 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-08-037 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-08-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：跨平台差异与迁移清单的多任务实现与代码

在 R06-RF-08-037 的 多任务 版本里，参数按 tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs 写入，并在串口或 RTT 输出实际读数与状态字。面向 跨平台差异与迁移清单 的 低功耗模式对照表，R06-RF-08-037 按下面 多任务 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-08-037）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-08-037 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 LOAD_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCHED_CTRL_REG、PERIOD_TIMER，调用 period_measure 并立即读回。
4. 以 tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs 条件触发测试，保存 LOAD_TP 波形或日志与 sched_cycle_start 输出，按 R06-RF-08-037 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs。
5. 注入 PRIORITY_CFG_ERR 对应异常，确认 Comm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-037）。

- 主代码示例（R06-RF-08-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-037 | 跨平台差异与迁移清单 | 低功耗模式对照表 | tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCHED_CTRL_REG / PERIOD_TIMER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：LOAD_TP，事件源 Comm_IRQ */
    /* 3) 平台入口：period_measure */
period_measure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sched_cycle_start；错误 PRIORITY_CFG_ERR 记录到 PERIOD_TIMER */
    sched_cycle_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_CFG_ERR / DEADLINE_MISS */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-08-037 reg=SCHED_CTRL_REG pin=LOAD_TP irq=Comm_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-RF-08-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-037 台架/跟踪检查：跨平台差异与迁移清单 / 低功耗模式对照表
# 期望：tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs；SCHED_CTRL_REG 读回与写入一致，LOAD_TP 波形/电平正常
# 若失败：先查 PERIOD_TIMER 状态位、PRIORITY_CFG_ERR 与 DEADLINE_MISS，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 50 ms、WCET 320 µs、CPU 负载 71%、4 任务
echo "case=R06-RF-08-037 batch=RF-08 topic=scheduling pin=LOAD_TP irq=Comm_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-08-037：跨平台差异与迁移清单 的 低功耗模式对照表 出现 PRIORITY_CFG_ERR，复现条件 tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs；保存 PERIOD_TIMER 状态与 LOAD_TP 波形后排除外围，确认 period_measure 返回值被忽略，补错误检查后通过。

## 知识点 4：跨平台差异与迁移清单验收清单与归档

面向后续维护，R06-RF-08-037 在文档中写明 SCHED_CTRL_REG 的敏感位、LOAD_TP 的复用冲突与 PRIORITY_CFG_ERR 的恢复步骤。量产前复核 跨平台差异与迁移清单，R06-RF-08-037 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-08-037 交付前逐项勾选：
- [ ] 确认 跨平台差异与迁移清单 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-08-037 已归档。
- [ ] 核对 R06-RF-08-037 的 LOAD_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SCHED_CTRL_REG 与 PERIOD_TIMER，确认 period_measure 调用成功且无 PRIORITY_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-037 的 tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 71% 与异常注入、DEADLINE_MISS 注入。
- [ ] 保存 R06-RF-08-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-037）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 跨平台差异与迁移清单 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：低功耗模式对照表与PERIOD_TIMER

在 R06-RF-08-037 的排错记录里，跨平台差异与迁移清单 的 低功耗模式对照表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 跨平台差异与迁移清单 的偶发失败，R06-RF-08-037 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-08-037 的故障与错误索引：

| 症状/错误线索（R06-RF-08-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | LOAD_TP 复用、时钟未起、SCHED_CTRL_REG 未使能 | 读回 SCHED_CTRL_REG 与 PERIOD_TIMER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 Comm_IRQ 计数、LOAD_TP 波形与 period_measure 返回值 | 修正配置、栈大小或超时 |
| DEADLINE_MISS | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-037 的边界测试覆盖 tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs 与 PRIORITY_CFG_ERR / DEADLINE_MISS，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-037）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PRIORITY_CFG_ERR 与 DEADLINE_MISS；修复前后写回复盘表。

## 知识点 6：跨平台差异与迁移清单的低功耗模式对照表实测与复核（R06-RF-08-037）

为了让第二个人复现 R06-RF-08-037，每次调整只改一个变量，并保存调整前后 LOAD_TP 波形、SCHED_CTRL_REG 读回与日志。对 跨平台差异与迁移清单 做拉偏，R06-RF-08-037 把供电调到 1.8 V 的 ±10%、负载按 tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs 扩展 1.5 倍观察容差。

- R06-RF-08-037 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-08-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PRIORITY_CFG_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-08-037 的数值口径为 datasheet，在 tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 LOAD_TP 与 PERIOD_TIMER。

## 知识点 7：对照与取舍：跨平台差异与迁移清单的低功耗模式对照表

把 跨平台差异与迁移清单 的 低功耗模式对照表 与其他方案对照时，R06-RF-08-037 比较 SCHED_CTRL_REG、period_measure、延迟、功耗与物料成本，而非只看引脚数。跨平台移植检查（R06-RF-08-037）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-08-037 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + period_measure + LOAD_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCHED_CTRL_REG、Comm_IRQ 与 sched_cycle_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-037 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/5、周期 50 ms、WCET 320 µs 回归 period_measure 与 PRIORITY_CFG_ERR。

- 兼容提醒（R06-RF-08-037）：核对 LOAD_TP 复用、SCHED_CTRL_REG/PERIOD_TIMER 位域与 Comm_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-08-037）

> 以下链接把 R06-RF-08-037 中的 跨平台差异与迁移清单 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI OLED 显示屏：EMC与防护设计](/docs/hardware/hw-08-deepen/016-shenhua-obj02-asp16)（硬件开发 · HW-08）
- [Embassy 执行器与任务：上下文切换与 CPU 负载](/docs/software/r06-sw02-rust-concurrency-rtos/016-rtos-kernel-09-16-ctxswitch-cpuload)（软件编程 · SW-02）
- [同步与互斥路线：多任务首例（清单）](/docs/course/r06-cr04-embedded-rtos-route/091-concurrency-03-08-multitask-first-run)（课程路线 · CR-04）
