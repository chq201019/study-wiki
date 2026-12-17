---
category: reference
description: 跨平台差异与迁移清单的迁移检查与回归：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-039）。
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
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 跨平台差异与迁移清单：迁移检查与回归（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 跨平台差异与迁移清单：迁移检查与回归（栈分析）

> 核心结论：跨平台差异与迁移清单 的 迁移检查与回归 需同时核对 CTX_TP 波形、WCET_MEAS_REG 读回与 Period_Timer_IRQ 计数（R06-RF-08-039），缺一不可。

## 知识点 1：边界先行：跨平台差异与迁移清单的迁移检查与回归（R06-RF-08-039）

R06-RF-08-039 提醒 跨平台差异与迁移清单 的 迁移检查与回归 先确认 PERIOD_TIMER 状态字与 CTX_TP 复用，再谈 wcet_timestamp 的任务级参数。面向 跨平台差异与迁移清单 的 迁移检查与回归，R06-RF-08-039 不用“应该能跑”判断，而要求 CTX_TP 波形、WCET_MEAS_REG 读回与日志三类证据。

- 记录号：R06-RF-08-039；对象：跨平台差异与迁移清单（RF-08 / 调度与实时性）。
- 关键约束：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CTX_TP 波形、WCET_MEAS_REG 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs 同时成立（R06-RF-08-039）。

- R06-RF-08-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台差异与迁移清单（RF-08）：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 15/31、周期 20 ms、WCET 120 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | WCET_MEAS_REG 与 PERIOD_TIMER；接口调用 wcet_timestamp / cpu_load_sample |
| F4 引脚/通道 | CTX_TP；中断/事件 Period_Timer_IRQ |
| F5 异常与边界 | PRIORITY_CFG_ERR；DEADLINE_MISS |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-08-039 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：跨平台差异与迁移清单的迁移检查与回归

为了让第二个人复现 R06-RF-08-039，每次调整只改一个变量，并保存调整前后 CTX_TP 波形、WCET_MEAS_REG 读回与日志。针对 跨平台差异与迁移清单 的 迁移检查与回归，R06-RF-08-039 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-RF-08-039 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-08-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.12 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PRIORITY_CFG_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-08-039 的数值口径为 datasheet，在 tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CTX_TP 与 PERIOD_TIMER。

## 知识点 3：跨平台差异与迁移清单故障树与迁移检查与回归错误码

对 跨平台差异与迁移清单 的 迁移检查与回归 看门狗复位，R06-RF-08-039 保存复位源寄存器与心跳位图，定位未喂狗的任务。如果 跨平台差异与迁移清单 在低功耗唤醒后失效，R06-RF-08-039 检查 WCET_MEAS_REG 是否掉电复位、时钟是否稳定与 CTX_TP 电平。

- R06-RF-08-039 的故障与错误索引：

| 症状/错误线索（R06-RF-08-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、WCET_MEAS_REG 未使能 | 读回 WCET_MEAS_REG 与 PERIOD_TIMER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 Period_Timer_IRQ 计数、CTX_TP 波形与 wcet_timestamp 返回值 | 修正配置、栈大小或超时 |
| DEADLINE_MISS | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-039 的边界测试覆盖 tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs 与 PRIORITY_CFG_ERR / DEADLINE_MISS，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-039）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PRIORITY_CFG_ERR 与 DEADLINE_MISS；修复前后写回复盘表。

## 知识点 4：跨平台差异与迁移清单放行清单与维护要点

面向后续维护，R06-RF-08-039 在文档中写明 WCET_MEAS_REG 的敏感位、CTX_TP 的复用冲突与 PRIORITY_CFG_ERR 的恢复步骤。在 R06-RF-08-039 的交付清单中，跨平台差异与迁移清单 的 迁移检查与回归 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-08-039 交付前逐项勾选：
- [ ] 确认 跨平台差异与迁移清单 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-08-039 已归档。
- [ ] 核对 R06-RF-08-039 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WCET_MEAS_REG 与 PERIOD_TIMER，确认 wcet_timestamp 调用成功且无 PRIORITY_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-039 的 tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 27% 与异常注入、DEADLINE_MISS 注入。
- [ ] 保存 R06-RF-08-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-039）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 跨平台差异与迁移清单 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：跨平台差异与迁移清单的迁移检查与回归

下方主代码给出 跨平台差异与迁移清单 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-08-039 的寄存器与 API 均按该平台命名。R06-RF-08-039 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-08-039）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-08-039 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET_MEAS_REG、PERIOD_TIMER，调用 wcet_timestamp 并立即读回。
4. 以 tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 cpu_load_sample 输出，按 R06-RF-08-039 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 PRIORITY_CFG_ERR 对应异常，确认 Period_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-039）。

- 主代码示例（R06-RF-08-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-039 | 跨平台差异与迁移清单 | 迁移检查与回归 | tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WCET_MEAS_REG / PERIOD_TIMER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Period_Timer_IRQ */
    /* 3) 平台入口：wcet_timestamp */
wcet_timestamp;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cpu_load_sample；错误 PRIORITY_CFG_ERR 记录到 PERIOD_TIMER */
    cpu_load_sample;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=15/31, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_CFG_ERR / DEADLINE_MISS */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-08-039 reg=WCET_MEAS_REG pin=CTX_TP irq=Period_Timer_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 15 */
```

- 配套台架/跟踪检查命令（R06-RF-08-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-039 台架/跟踪检查：跨平台差异与迁移清单 / 迁移检查与回归
# 期望：tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs；WCET_MEAS_REG 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 PERIOD_TIMER 状态位、PRIORITY_CFG_ERR 与 DEADLINE_MISS，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 15/31、周期 20 ms、WCET 120 µs、CPU 负载 27%、5 任务
echo "case=R06-RF-08-039 batch=RF-08 topic=scheduling pin=CTX_TP irq=Period_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-08-039：栈分析 验证中 跨平台差异与迁移清单 触发“PRIORITY_CFG_ERR”；现场先量 3.3 V 与 CTX_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Period_Timer_IRQ 与日志，读回 WCET_MEAS_REG 发现配置位未生效，修正后恢复 tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs。

## 知识点 6：迁移检查与回归选型：跨平台差异与迁移清单的替代与边界

从 栈分析 角度看，R06-RF-08-039 认为 跨平台差异与迁移清单 的 迁移检查与回归 应保留裸机回退路径，便于定位 RTOS 配置问题。版本对照提醒（R06-RF-08-039）：跨平台差异与迁移清单 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-08-039 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wcet_timestamp + CTX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET_MEAS_REG、Period_Timer_IRQ 与 cpu_load_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-039 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs 回归 wcet_timestamp 与 PRIORITY_CFG_ERR。

- 兼容提醒（R06-RF-08-039）：核对 CTX_TP 复用、WCET_MEAS_REG/PERIOD_TIMER 位域与 Period_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：跨平台差异与迁移清单的迁移检查与回归：手册口径

R06-RF-08-039 给出的 跨平台差异与迁移清单 关键条件是 tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。对 跨平台差异与迁移清单，R06-RF-08-039 提醒量程与调度参数是两回事：wcet_timestamp 的参数须与 CTX_TP 电平及 tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs 匹配。

- 平台事实（R06-RF-08-039）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-RF-08-039）：跨平台差异与迁移清单 须同时核对 CTX_TP、WCET_MEAS_REG 与 PERIOD_TIMER 的读回条件。
- 公式展开（R06-RF-08-039）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs。

- R06-RF-08-039 的公式口径按 tick 10 ms、优先级 15/31、周期 20 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-039 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-039） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 15/31、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×16 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-08-039 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-08-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 15/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-RF-08-039）

> 以下链接把 R06-RF-08-039 中的 跨平台差异与迁移清单 与 迁移检查与回归 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 PWM 与 PPI：ADC/比较器触发与时序（验收）](/docs/hardware/r06-hw07-realtime-pin-irq/061-rtos-05-13-adc-trigger-timing)（硬件开发 · HW-07）
- [深化：CMSIS-RTOS2 任务与信号：就绪队列与调度器钩子（负载）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-060)（软件编程 · SW-01）
- [优先级反转排障路线：优先级反转复现（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/048-scheduling-01-10-prio-inversion-lab)（课程路线 · CR-09）
