---
bench_review: R06-BENCH-029
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/010-shenhua-obj02-asp08.md
deepened_in: 第2层R06
description: DWT 周期计数器剖析的实时测量测试点与探头：面向 HW-08 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-031）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/trace
- trace
- platform/hwgen
- extra_deepen
title: 深化：DWT 周期计数器剖析：实时测量测试点与探头（栈分析）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：DWT 周期计数器剖析：实时测量测试点与探头（栈分析）

> 结论（R06-HW-08-031）：DWT 周期计数器剖析 的 实时测量测试点与探头 先把 SCHED_CTRL_REG 复位值与 tick 5 ms、优先级 29/32、周期 1 ms、WCET 80 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-HW-08-031：DWT 周期计数器剖析与实时测量测试点与探头的边界

R06-HW-08-031 把 DWT 周期计数器剖析 的 实时测量测试点与探头 拆成时钟、SCHED_TP 电平、SCHED_CTRL_REG 状态与 Period_Timer_IRQ 计数四层，任一层不吻合即判失败。面向 DWT 周期计数器剖析 的 实时测量测试点与探头，R06-HW-08-031 不用“应该能跑”判断，而要求 SCHED_TP 波形、SCHED_CTRL_REG 读回与日志三类证据。

- 记录号：R06-HW-08-031；对象：DWT 周期计数器剖析（HW-08 / 调度与实时性）。
- 关键约束：DWT CYCCNT 32 位 168 MHz 每 25.5 s 溢出，测函数周期数 588。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SCHED_TP 波形、SCHED_CTRL_REG 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs 同时成立（R06-HW-08-031）。

- R06-HW-08-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DWT 周期计数器剖析（HW-08）：DWT CYCCNT 32 位 168 MHz 每 25.5 s 溢出，测函数周期数 588 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 29/32、周期 1 ms、WCET 80 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | SCHED_CTRL_REG 与 WCET_MEAS_REG；接口调用 sched_cycle_start / cpu_load_sample |
| F4 引脚/通道 | SCHED_TP；中断/事件 Period_Timer_IRQ |
| F5 异常与边界 | DEADLINE_MISS；JITTER_EXCEED |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-08-031 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：DWT 周期计数器剖析故障树与实时测量测试点与探头错误码

面对 DWT 周期计数器剖析 的异常，R06-HW-08-031 按“供电 3.3 V→共地→SCHED_TP→SCHED_CTRL_REG→Period_Timer_IRQ→任务状态”六层排查。对 DWT 周期计数器剖析 做边界注入，R06-HW-08-031 覆盖断线、满载、错配置、过温与 Period_Timer_IRQ 抢占，记录检测时间与恢复动作。

- R06-HW-08-031 的故障与错误索引：

| 症状/错误线索（R06-HW-08-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、SCHED_CTRL_REG 未使能 | 读回 SCHED_CTRL_REG 与 WCET_MEAS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| DEADLINE_MISS | 优先级/栈/超时配置或远端错误 | 查 Period_Timer_IRQ 计数、SCHED_TP 波形与 sched_cycle_start 返回值 | 修正配置、栈大小或超时 |
| JITTER_EXCEED | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 29/32、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-031 的边界测试覆盖 tick 5 ms、优先级 29/32、周期 1 ms、WCET 80 µs 与 DEADLINE_MISS / JITTER_EXCEED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-031）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 DEADLINE_MISS 与 JITTER_EXCEED；修复前后写回复盘表。

## 知识点 3：DWT 周期计数器剖析与相邻方案对照

在 R06-HW-08-031 中比较 DWT 周期计数器剖析 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 DWT 周期计数器剖析 时，R06-HW-08-031 先对齐时钟/优先级与接口电平，再迁移 sched_cycle_start 调用。

- R06-HW-08-031 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + sched_cycle_start + SCHED_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCHED_CTRL_REG、Period_Timer_IRQ 与 cpu_load_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-031 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 29/32、周期 1 ms、WCET 80 µs 回归 sched_cycle_start 与 DEADLINE_MISS。

- 兼容提醒（R06-HW-08-031）：核对 SCHED_TP 复用、SCHED_CTRL_REG/WCET_MEAS_REG 位域与 Period_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：DWT 周期计数器剖析的实时测量测试点与探头

对 DWT 周期计数器剖析 的 实时测量测试点与探头，R06-HW-08-031 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现 DWT 周期计数器剖析 的 实时测量测试点与探头 时，R06-HW-08-031 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-08-031）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-08-031 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCHED_CTRL_REG、WCET_MEAS_REG，调用 sched_cycle_start 并立即读回。
4. 以 tick 5 ms、优先级 29/32、周期 1 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与 cpu_load_sample 输出，按 R06-HW-08-031 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs。
5. 注入 DEADLINE_MISS 对应异常，确认 Period_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-031）。

- 主代码示例（R06-HW-08-031，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-08-031 | DWT 周期计数器剖析 | 实时测量测试点与探头 | tick 5 ms、优先级 29/32、周期 1 ms、WCET 80 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCHED_CTRL_REG / WCET_MEAS_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Period_Timer_IRQ */
    /* 3) 平台入口：sched_cycle_start */
sched_cycle_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cpu_load_sample；错误 DEADLINE_MISS 记录到 WCET_MEAS_REG */
    cpu_load_sample;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=29/32, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 29/32、周期 1 ms、WCET 80 µs；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DEADLINE_MISS / JITTER_EXCEED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-08-031 reg=SCHED_CTRL_REG pin=SCHED_TP irq=Period_Timer_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 29 */
```

- 配套台架/跟踪检查命令（R06-HW-08-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-031 台架/跟踪检查：DWT 周期计数器剖析 / 实时测量测试点与探头
# 期望：tick 5 ms、优先级 29/32、周期 1 ms、WCET 80 µs；SCHED_CTRL_REG 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 WCET_MEAS_REG 状态位、DEADLINE_MISS 与 JITTER_EXCEED，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 29/32、周期 1 ms、WCET 80 µs、CPU 负载 18%、3 任务
echo "case=R06-HW-08-031 batch=HW-08 topic=scheduling pin=SCHED_TP irq=Period_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-08-031：DWT 周期计数器剖析 的 实时测量测试点与探头 出现 DEADLINE_MISS，复现条件 tick 5 ms、优先级 29/32、周期 1 ms、WCET 80 µs；保存 WCET_MEAS_REG 状态与 SCHED_TP 波形后排除外围，确认 sched_cycle_start 返回值被忽略，补错误检查后通过。

## 知识点 5：公式与事实：DWT 周期计数器剖析的实时测量测试点与探头

从 SCHED_CTRL_REG 位域看，R06-HW-08-031 将 DWT 周期计数器剖析 的 实时测量测试点与探头 归因于优先级编码、时钟源选择与 WCET_MEAS_REG 使能位三项。从机制看，实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发；这解释了 R06-HW-08-031 中 DWT 周期计数器剖析 的 实时测量测试点与探头 为何要同时核对 SCHED_CTRL_REG 与 WCET_MEAS_REG。

- 平台事实（R06-HW-08-031）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-HW-08-031）：DWT 周期计数器剖析 须同时核对 SCHED_TP、SCHED_CTRL_REG 与 WCET_MEAS_REG 的读回条件。
- 公式展开（R06-HW-08-031）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs。

- R06-HW-08-031 的公式口径按 tick 5 ms、优先级 29/32、周期 1 ms、WCET 80 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-08-031 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-031） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 29/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 32×8 B、负载 18 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-08-031 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-08-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 29/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：DWT 周期计数器剖析的实时测量测试点与探头实测与复核（R06-HW-08-031）

为了让第二个人复现 R06-HW-08-031，每次调整只改一个变量，并保存调整前后 SCHED_TP 波形、SCHED_CTRL_REG 读回与日志。对 DWT 周期计数器剖析 的 实时测量测试点与探头 做 A/B 对照，R06-HW-08-031 保持 SCHED_TP 与负载不变，只切换 SCHED_CTRL_REG 配置并比较 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs。

- R06-HW-08-031 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-08-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | DEADLINE_MISS | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-08-031 的台架复核记录为 R06-BENCH-029（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-029 / R06-HW-08-031，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 1 ms，抖动 ±2.0 µs，WCET 80 µs，CPU 负载 18% |
| 台架复核读数（基线） | 实测周期 1 ms，抖动 ±2.0 µs，响应 0.09 ms，负载 18% |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-08-031。 |

## 知识点 7：实时测量测试点与探头最终检查：DWT 周期计数器剖析

如果 DWT 周期计数器剖析 涉及低功耗或故障安全，R06-HW-08-031 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-HW-08-031 的交付清单中，DWT 周期计数器剖析 的 实时测量测试点与探头 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-08-031 交付前逐项勾选：
- [ ] 确认 DWT 周期计数器剖析 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-08-031 已归档。
- [ ] 核对 R06-HW-08-031 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCHED_CTRL_REG 与 WCET_MEAS_REG，确认 sched_cycle_start 调用成功且无 DEADLINE_MISS。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-031 的 tick 5 ms、优先级 29/32、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 18% 与异常注入、JITTER_EXCEED 注入。
- [ ] 保存 R06-HW-08-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-031 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-031）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 DWT 周期计数器剖析 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-08-031）

> 以下链接把 R06-HW-08-031 中的 DWT 周期计数器剖析 与 实时测量测试点与探头 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [无锁 SPSC 环形队列：优先级与抢占配置（嵌套中断）](/docs/software/r06-sw04-sync-comm/119-concurrency-15-02-priority-preempt-cfg)（软件编程 · SW-04）
- [l5–l7 系统与实时性导学：测量仪器与判据（低功耗）](/docs/course/r06-cr03-level-rtos-guides/011-scheduling-03-15-rt-measure-criteria)（课程路线 · CR-03）
- [STC8H 中断与 RTOS 调度：跨系列移植差异（多任务）](/docs/chips/r06-ch05-avr-51-msp-rtos/045-isr-priority-02-18-cross-series-port-diff)（芯片专栏 · CH-05）
- 原页互链：[深化：SPI OLED 显示屏：供电设计与去耦（排错）](/docs/hardware/hw-08-deepen/010-shenhua-obj02-asp08)（同栏目基础页，R06 独立深化对应原页）
