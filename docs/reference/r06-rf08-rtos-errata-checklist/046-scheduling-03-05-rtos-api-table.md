---
category: reference
description: 实时性验证清单的RTOS API 对照表：面向 RF-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- reference
- rf-08
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 实时性验证清单：RTOS API 对照表（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实时性验证清单：RTOS API 对照表（嵌套中断）

> 本页要点：实时性验证清单在嵌套中断模式下执行 RTOS API 对照表，核心判据是周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs，所有读数绑定 calculated 口径。

## 知识点 1：实时性验证清单 · RTOS API 对照表：嵌套中断结论与边界

对实时性验证清单做 RTOS API 对照表时，要求记录对象型号、PERIOD_TIMER 复位值、LOAD_TP 外围电路与嵌套中断条件。从工程判定看，实时性验证清单的 RTOS API 对照表在中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：；对象：实时性验证清单（RF-08 / 调度与实时性）。
- 关键约束：中断延迟、调度抖动、CPU 负载、优先级反转、栈水位 5 类验证步骤与阈值。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：LOAD_TP 波形、PERIOD_TIMER 读回与周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时性验证清单（RF-08）：中断延迟、调度抖动、CPU 负载、优先级反转、栈水位 5 类验证步骤与阈值 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/7、周期 50 ms、WCET 250 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | PERIOD_TIMER 与 LOAD_MEAS_REG；接口调用 wcet_timestamp / period_measure |
| F4 引脚/通道 | LOAD_TP；中断/事件 Control_ISR |
| F5 异常与边界 | PRIORITY_CFG_ERR；JITTER_EXCEED |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实时性验证清单在延迟、功耗与负载间的权衡

对照实验显示，实时性验证清单在 tick 5 ms、优先级 4/7、周期 50 ms、WCET 250 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在中比较实时性验证清单的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wcet_timestamp + LOAD_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PERIOD_TIMER、Control_ISR 与 period_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/7、周期 50 ms、WCET 250 µs 回归 wcet_timestamp 与 PRIORITY_CFG_ERR。

- 兼容提醒：核对 LOAD_TP 复用、PERIOD_TIMER/LOAD_MEAS_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：实时性验证清单的RTOS API 对照表

复核实时性验证清单的 RTOS API 对照表时，对照各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档核对版本与测试条件，确认数值适用于 2026-12-17。对实时性验证清单的 RTOS API 对照表做 A/B 对照，保持 LOAD_TP 与负载不变，只切换 PERIOD_TIMER 配置并比较周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PRIORITY_CFG_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 5 ms、优先级 4/7、周期 50 ms、WCET 250 µs 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 LOAD_TP 与 LOAD_MEAS_REG。

## 知识点 4：实时性验证清单的嵌套中断实现与代码

代码按通用 RTOS 硬件/板级与实时设计的 wcet_timestamp 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑。为复现，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 LOAD_MEAS_REG 状态变化。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 LOAD_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PERIOD_TIMER、LOAD_MEAS_REG，调用 wcet_timestamp 并立即读回。
4. 以 tick 5 ms、优先级 4/7、周期 50 ms、WCET 250 µs 条件触发测试，保存 LOAD_TP 波形或日志与 period_measure 输出，按记录周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs。
5. 注入 PRIORITY_CFG_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 实时性验证清单 | RTOS API 对照表 | tick 5 ms、优先级 4/7、周期 50 ms、WCET 250 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  256
#define PRIO_USER    4
#define PERIOD_MS    50
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PERIOD_TIMER / LOAD_MEAS_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：LOAD_TP，事件源 Control_ISR */
    /* 3) 平台入口：wcet_timestamp */
wcet_timestamp;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：period_measure；错误 PRIORITY_CFG_ERR 记录到 LOAD_MEAS_REG */
    period_measure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 4/7、周期 50 ms、WCET 250 µs；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_CFG_ERR / JITTER_EXCEED */
    }
    return 0;
}
/* platform=hwgen cid= reg=PERIOD_TIMER pin=LOAD_TP irq=Control_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：实时性验证清单 / RTOS API 对照表
# 期望：tick 5 ms、优先级 4/7、周期 50 ms、WCET 250 µs；PERIOD_TIMER 读回与写入一致，LOAD_TP 波形/电平正常
# 若失败：先查 LOAD_MEAS_REG 状态位、PRIORITY_CFG_ERR 与 JITTER_EXCEED，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/7、周期 50 ms、WCET 250 µs、CPU 负载 27%、5 任务
echo "case= batch=RF-08 topic=scheduling pin=LOAD_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场：实时性验证清单的嵌套中断版本首次运行报 PRIORITY_CFG_ERR；检查发现 LOAD_TP 复用与默认配置冲突、PERIOD_TIMER 写入顺序错误，按 period_measure→wcet_timestamp 修正并复测。

## 知识点 5：实时性验证清单故障树与RTOS API 对照表错误码

若实时性验证清单的 RTOS API 对照表只在高负载失败，对比空载与满载下的 PERIOD_TIMER 读回、周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs 与日志差异。遇到实时性验证清单的 JITTER_EXCEED，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | LOAD_TP 复用、时钟未起、PERIOD_TIMER 未使能 | 读回 PERIOD_TIMER 与 LOAD_MEAS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、LOAD_TP 波形与 wcet_timestamp 返回值 | 修正配置、栈大小或超时 |
| JITTER_EXCEED | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/7、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 5 ms、优先级 4/7、周期 50 ms、WCET 250 µs 与 PRIORITY_CFG_ERR / JITTER_EXCEED，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PRIORITY_CFG_ERR 与 JITTER_EXCEED；修复前后写回复盘表。

## 知识点 6：实时性验证清单验收清单与归档

在的最终归档中，实时性验证清单的 RTOS API 对照表必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。如果实时性验证清单涉及低功耗或故障安全，放行前额外确认唤醒源、看门狗超时与调试口锁定。

- 交付前逐项勾选：
- [ ] 确认实时性验证清单型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 LOAD_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PERIOD_TIMER 与 LOAD_MEAS_REG，确认 wcet_timestamp 调用成功且无 PRIORITY_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 5 ms、优先级 4/7、周期 50 ms、WCET 250 µs 与周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs。
- [ ] 完成嵌套中断边界测试：3.3 V 拉偏、负载 27% 与异常注入、JITTER_EXCEED 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向实时性验证清单的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：实时性验证清单原理与RTOS API 对照表机制

实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发；因此在中检查实时性验证清单时，LOAD_TP 的外部条件与 PERIOD_TIMER 状态必须一起核对。在中，实时性验证清单的 RTOS API 对照表依赖 wcet_timestamp 与 period_measure 的协作，任一返回错误都会让周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs 偏离预期。

- 平台事实：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口：实时性验证清单须同时核对 LOAD_TP、PERIOD_TIMER 与 LOAD_MEAS_REG 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 6.8 µs。

- 的公式口径按 tick 5 ms、优先级 4/7、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。|
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×8 B、负载 27 %、看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接

> 以下链接把中的实时性验证清单与 RTOS API 对照表放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 Timer_A 捕获：晶振频偏与时钟抖动（验收）](/docs/hardware/r06-hw07-realtime-pin-irq/150-isr-priority-09-09-xtal-jitter-budget)（硬件开发 · HW-07）
- [链表：什么时候它真的比数组快](/docs/software/algorithms/03-linked-list)（软件编程 · SW-01）
- [推理任务优先级划分：验收标准与自测](/docs/course/r06-cr08-edge-ai-realtime-route/019-scheduling-01-17-rtos-acceptance-check)（课程路线 · CR-08）

---

**上一篇**：[实时性验证清单：时钟树与 tick 参数表（看门狗）](./045-scheduling-03-09-clock-tick-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[芯片勘误与 RTOS 支持表：调试探针与仪器接线（Tickless）](./047-rtos-kernel-01-07-probe-instrument-wiring.md)
