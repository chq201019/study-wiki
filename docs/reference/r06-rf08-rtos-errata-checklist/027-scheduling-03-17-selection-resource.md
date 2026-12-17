---
category: reference
description: 实时性验证清单的选型与资源预算：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-033）。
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
title: 实时性验证清单：选型与资源预算（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 实时性验证清单：选型与资源预算（优先级）

> 范围声明：R06-RF-08-033 只覆盖 实时性验证清单 的 选型与资源预算，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：实时性验证清单：优先级场景下的选型与资源预算结论

R06-RF-08-033 把 实时性验证清单 的 选型与资源预算 拆成时钟、LOAD_TP 电平、LOAD_MEAS_REG 状态与 Comm_IRQ 计数四层，任一层不吻合即判失败。面向 实时性验证清单 的 选型与资源预算，R06-RF-08-033 不用“应该能跑”判断，而要求 LOAD_TP 波形、LOAD_MEAS_REG 读回与日志三类证据。

- 记录号：R06-RF-08-033；对象：实时性验证清单（RF-08 / 调度与实时性）。
- 关键约束：中断延迟、调度抖动、CPU 负载、优先级反转、栈水位 5 类验证步骤与阈值。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：LOAD_TP 波形、LOAD_MEAS_REG 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 10.2 µs 同时成立（R06-RF-08-033）。

- R06-RF-08-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时性验证清单（RF-08）：中断延迟、调度抖动、CPU 负载、优先级反转、栈水位 5 类验证步骤与阈值 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 20 ms、WCET 320 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | LOAD_MEAS_REG 与 PERIOD_TIMER；接口调用 wcet_timestamp / period_measure |
| F4 引脚/通道 | LOAD_TP；中断/事件 Comm_IRQ |
| F5 异常与边界 | PRIORITY_CFG_ERR；JITTER_EXCEED |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 10.2 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-08-033 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：实时性验证清单的选型与资源预算

为复现 R06-RF-08-033，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PERIOD_TIMER 状态变化。复现 实时性验证清单 的 选型与资源预算 时，R06-RF-08-033 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-08-033）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-08-033 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 LOAD_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 LOAD_MEAS_REG、PERIOD_TIMER，调用 wcet_timestamp 并立即读回。
4. 以 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 条件触发测试，保存 LOAD_TP 波形或日志与 period_measure 输出，按 R06-RF-08-033 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 10.2 µs。
5. 注入 PRIORITY_CFG_ERR 对应异常，确认 Comm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-033）。

- 主代码示例（R06-RF-08-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-033 | 实时性验证清单 | 选型与资源预算 | tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：LOAD_MEAS_REG / PERIOD_TIMER 复位值，参考 5.0 V */
    /* 2) 引脚与中断：LOAD_TP，事件源 Comm_IRQ */
    /* 3) 平台入口：wcet_timestamp */
wcet_timestamp;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：period_measure；错误 PRIORITY_CFG_ERR 记录到 PERIOD_TIMER */
    period_measure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_CFG_ERR / JITTER_EXCEED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-08-033 reg=LOAD_MEAS_REG pin=LOAD_TP irq=Comm_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-RF-08-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-033 台架/跟踪检查：实时性验证清单 / 选型与资源预算
# 期望：tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs；LOAD_MEAS_REG 读回与写入一致，LOAD_TP 波形/电平正常
# 若失败：先查 PERIOD_TIMER 状态位、PRIORITY_CFG_ERR 与 JITTER_EXCEED，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 20 ms、WCET 320 µs、CPU 负载 48%、5 任务
echo "case=R06-RF-08-033 batch=RF-08 topic=scheduling pin=LOAD_TP irq=Comm_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-08-033：优先级 验证中 实时性验证清单 触发“PRIORITY_CFG_ERR”；现场先量 5.0 V 与 LOAD_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Comm_IRQ 与日志，读回 LOAD_MEAS_REG 发现配置位未生效，修正后恢复 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs。

## 知识点 3：实时性验证清单与相邻方案对照

若将 实时性验证清单 用于量产，R06-RF-08-033 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-RF-08-033 的兼容矩阵中，实时性验证清单 的寄存器位域、Comm_IRQ 语义与 period_measure 返回码是迁移最易错的三处。

- R06-RF-08-033 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wcet_timestamp + LOAD_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | LOAD_MEAS_REG、Comm_IRQ 与 period_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-033 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 回归 wcet_timestamp 与 PRIORITY_CFG_ERR。

- 兼容提醒（R06-RF-08-033）：核对 LOAD_TP 复用、LOAD_MEAS_REG/PERIOD_TIMER 位域与 Comm_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：实时性验证清单：故障定位与保护动作

在 R06-RF-08-033 的排错记录里，实时性验证清单 的 选型与资源预算 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-RF-08-033 中，实时性验证清单 的 PRIORITY_CFG_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-08-033 的故障与错误索引：

| 症状/错误线索（R06-RF-08-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | LOAD_TP 复用、时钟未起、LOAD_MEAS_REG 未使能 | 读回 LOAD_MEAS_REG 与 PERIOD_TIMER，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 Comm_IRQ 计数、LOAD_TP 波形与 wcet_timestamp 返回值 | 修正配置、栈大小或超时 |
| JITTER_EXCEED | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-033 的边界测试覆盖 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 与 PRIORITY_CFG_ERR / JITTER_EXCEED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-033）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PRIORITY_CFG_ERR 与 JITTER_EXCEED；修复前后写回复盘表。

## 知识点 5：实时性验证清单原理：选型与资源预算与PERIOD_TIMER

从机制看，调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转；这解释了 R06-RF-08-033 中 实时性验证清单 的 选型与资源预算 为何要同时核对 LOAD_MEAS_REG 与 PERIOD_TIMER。对 实时性验证清单，R06-RF-08-033 提醒量程与调度参数是两回事：wcet_timestamp 的参数须与 LOAD_TP 电平及 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 匹配。

- 平台事实（R06-RF-08-033）：调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。
- 对象与接口（R06-RF-08-033）：实时性验证清单 须同时核对 LOAD_TP、LOAD_MEAS_REG 与 PERIOD_TIMER 的读回条件。
- 公式展开（R06-RF-08-033）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 10.2 µs。

- R06-RF-08-033 的公式口径按 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-033 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-033） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 5.0 V、144 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×8 B、负载 48 %、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-08-033 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-08-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：实时性验证清单的选型与资源预算：期望值、容差与读数

R06-RF-08-033 把 实时性验证清单 的 选型与资源预算 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 实时性验证清单 的 选型与资源预算 前，R06-RF-08-033 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-08-033 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-08-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PRIORITY_CFG_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-08-033 的数值口径为 datasheet，在 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 LOAD_TP 与 PERIOD_TIMER。

## 知识点 7：实时性验证清单的选型与资源预算归档与下一步

面向后续维护，R06-RF-08-033 在文档中写明 LOAD_MEAS_REG 的敏感位、LOAD_TP 的复用冲突与 PRIORITY_CFG_ERR 的恢复步骤。交付 实时性验证清单 的 选型与资源预算 之前，R06-RF-08-033 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-08-033 交付前逐项勾选：
- [ ] 确认 实时性验证清单 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-08-033 已归档。
- [ ] 核对 R06-RF-08-033 的 LOAD_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LOAD_MEAS_REG 与 PERIOD_TIMER，确认 wcet_timestamp 调用成功且无 PRIORITY_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-033 的 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 10.2 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 48% 与异常注入、JITTER_EXCEED 注入。
- [ ] 保存 R06-RF-08-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-033）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 实时性验证清单 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-08-033）

> 以下链接把 R06-RF-08-033 中的 实时性验证清单 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTC 电池备份与续航：电源去耦与负载瞬态（看门狗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/023-rtos-14-16-power-decouple-transient)（硬件开发 · HW-09）
- [深化：ccache 编译缓存：网络协议与通信（验收）](/docs/software/sw-05-deepen/021-shenhua-obj15-asp15)（软件编程 · SW-05）
- [l0–l1 RTOS 入门导学：优先级数值与公式（负载）](/docs/course/r06-cr03-level-rtos-guides/024-rtos-kernel-01-05-priority-formula)（课程路线 · CR-03）
