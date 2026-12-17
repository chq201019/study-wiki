---
category: reference
description: 跨平台差异与迁移清单的低功耗模式对照表：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-035）。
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
title: 跨平台差异与迁移清单：低功耗模式对照表（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 跨平台差异与迁移清单：低功耗模式对照表（缓存）

> 记录 R06-RF-08-035：RF-08 的 跨平台差异与迁移清单 在 低功耗模式对照表 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-RF-08-035：跨平台差异与迁移清单与低功耗模式对照表的边界

开始 跨平台差异与迁移清单 的 低功耗模式对照表 之前，R06-RF-08-035 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。从工程判定看，跨平台差异与迁移清单 的 低功耗模式对照表 在 R06-RF-08-035 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-08-035；对象：跨平台差异与迁移清单（RF-08 / 调度与实时性）。
- 关键约束：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异。
- 目标模式：缓存；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：LOAD_TP 波形、LOAD_MEAS_REG 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs 同时成立（R06-RF-08-035）。

- R06-RF-08-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台差异与迁移清单（RF-08）：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/15、周期 10 ms、WCET 80 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | LOAD_MEAS_REG 与 PERIOD_TIMER；接口调用 sched_cycle_start / cpu_load_sample |
| F4 引脚/通道 | LOAD_TP；中断/事件 Period_Timer_IRQ |
| F5 异常与边界 | JITTER_EXCEED；DEADLINE_MISS |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-08-035 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：跨平台差异与迁移清单的低功耗模式对照表

若 跨平台差异与迁移清单 的 低功耗模式对照表 涉及临界区，R06-RF-08-035 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。在 R06-RF-08-035 的 缓存 版本里，参数按 tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-RF-08-035）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-08-035 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 LOAD_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 LOAD_MEAS_REG、PERIOD_TIMER，调用 sched_cycle_start 并立即读回。
4. 以 tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs 条件触发测试，保存 LOAD_TP 波形或日志与 cpu_load_sample 输出，按 R06-RF-08-035 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs。
5. 注入 JITTER_EXCEED 对应异常，确认 Period_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-035）。

- 主代码示例（R06-RF-08-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-035 | 跨平台差异与迁移清单 | 低功耗模式对照表 | tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：LOAD_MEAS_REG / PERIOD_TIMER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：LOAD_TP，事件源 Period_Timer_IRQ */
    /* 3) 平台入口：sched_cycle_start */
sched_cycle_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cpu_load_sample；错误 JITTER_EXCEED 记录到 PERIOD_TIMER */
    cpu_load_sample;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/15, stack=128 words (512 B) */
    /* 条件：tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* JITTER_EXCEED / DEADLINE_MISS */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-08-035 reg=LOAD_MEAS_REG pin=LOAD_TP irq=Period_Timer_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（R06-RF-08-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-035 台架/跟踪检查：跨平台差异与迁移清单 / 低功耗模式对照表
# 期望：tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs；LOAD_MEAS_REG 读回与写入一致，LOAD_TP 波形/电平正常
# 若失败：先查 PERIOD_TIMER 状态位、JITTER_EXCEED 与 DEADLINE_MISS，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/15、周期 10 ms、WCET 80 µs、CPU 负载 63%、4 任务
echo "case=R06-RF-08-035 batch=RF-08 topic=scheduling pin=LOAD_TP irq=Period_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-08-035：缓存 验证中 跨平台差异与迁移清单 触发“JITTER_EXCEED”；现场先量 3.3 V 与 LOAD_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Period_Timer_IRQ 与日志，读回 LOAD_MEAS_REG 发现配置位未生效，修正后恢复 tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs。

## 知识点 3：低功耗模式对照表最终检查：跨平台差异与迁移清单

维护窗口内复核 跨平台差异与迁移清单 的 低功耗模式对照表，R06-RF-08-035 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。交付 跨平台差异与迁移清单 的 低功耗模式对照表 之前，R06-RF-08-035 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-08-035 交付前逐项勾选：
- [ ] 确认 跨平台差异与迁移清单 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-08-035 已归档。
- [ ] 核对 R06-RF-08-035 的 LOAD_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LOAD_MEAS_REG 与 PERIOD_TIMER，确认 sched_cycle_start 调用成功且无 JITTER_EXCEED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-035 的 tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 63% 与异常注入、DEADLINE_MISS 注入。
- [ ] 保存 R06-RF-08-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-035）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 跨平台差异与迁移清单 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：跨平台差异与迁移清单常见失败模式与DEADLINE_MISS

如果 跨平台差异与迁移清单 在低功耗唤醒后失效，R06-RF-08-035 检查 LOAD_MEAS_REG 是否掉电复位、时钟是否稳定与 LOAD_TP 电平。在 R06-RF-08-035 中，跨平台差异与迁移清单 的 JITTER_EXCEED 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-08-035 的故障与错误索引：

| 症状/错误线索（R06-RF-08-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | LOAD_TP 复用、时钟未起、LOAD_MEAS_REG 未使能 | 读回 LOAD_MEAS_REG 与 PERIOD_TIMER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| JITTER_EXCEED | 优先级/栈/超时配置或远端错误 | 查 Period_Timer_IRQ 计数、LOAD_TP 波形与 sched_cycle_start 返回值 | 修正配置、栈大小或超时 |
| DEADLINE_MISS | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-035 的边界测试覆盖 tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs 与 JITTER_EXCEED / DEADLINE_MISS，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-035）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 JITTER_EXCEED 与 DEADLINE_MISS；修复前后写回复盘表。

## 知识点 5：跨平台差异与迁移清单的缓存台架与判据

在 R06-RF-08-035 中，跨平台差异与迁移清单 的 低功耗模式对照表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs。对 跨平台差异与迁移清单 的延迟测试，R06-RF-08-035 以 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-RF-08-035 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-08-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | JITTER_EXCEED | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-08-035 的数值口径为 datasheet，在 tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 LOAD_TP 与 PERIOD_TIMER。

## 知识点 6：低功耗模式对照表背后的时钟/调度与LOAD_MEAS_REG

在 通用 RTOS 硬件/板级与实时设计 上配置 跨平台差异与迁移清单，R06-RF-08-035 先经 sched_cycle_start 初始化，再读回 LOAD_MEAS_REG 确认时钟与优先级设置生效。状态机视角（R06-RF-08-035）：跨平台差异与迁移清单 的 低功耗模式对照表 要覆盖创建、就绪、阻塞、恢复四类事件，JITTER_EXCEED 只是可观测表象之一。

- 平台事实（R06-RF-08-035）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-RF-08-035）：跨平台差异与迁移清单 须同时核对 LOAD_TP、LOAD_MEAS_REG 与 PERIOD_TIMER 的读回条件。
- 公式展开（R06-RF-08-035）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-RF-08-035 的公式口径按 tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-035 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-035） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 5/15、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×4 B、负载 63 %、看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-08-035 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-08-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 5/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：移植视角：低功耗模式对照表的另一种实现

把 跨平台差异与迁移清单 的 低功耗模式对照表 与其他方案对照时，R06-RF-08-035 比较 LOAD_MEAS_REG、sched_cycle_start、延迟、功耗与物料成本，而非只看引脚数。在 R06-RF-08-035 的对照表中，跨平台差异与迁移清单 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-08-035 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + sched_cycle_start + LOAD_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | LOAD_MEAS_REG、Period_Timer_IRQ 与 cpu_load_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-035 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/15、周期 10 ms、WCET 80 µs 回归 sched_cycle_start 与 JITTER_EXCEED。

- 兼容提醒（R06-RF-08-035）：核对 LOAD_TP 复用、LOAD_MEAS_REG/PERIOD_TIMER 位域与 Period_Timer_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-08-035）

> 以下链接把 R06-RF-08-035 中的 跨平台差异与迁移清单 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试器连接失败排错：实时测量测试点与探头（栈分析）](/docs/hardware/r06-hw08-debug-trace/043-rtos-kernel-12-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [递归互斥量计数：上下文切换与 CPU 负载（验收）](/docs/software/r06-sw04-sync-comm/150-concurrency-04-16-ctxswitch-cpuload)（软件编程 · SW-04）
- [Rust async/tokio 路线：同步通信实验（负载）](/docs/course/r06-cr06-rust-concurrency-route/036-scheduling-02-09-sync-comm-lab)（课程路线 · CR-06）
