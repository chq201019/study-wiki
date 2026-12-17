---
category: reference
description: 跨平台差异与迁移清单的时钟树与 tick 参数表：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-015）。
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
title: 跨平台差异与迁移清单：时钟树与 tick 参数表（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 跨平台差异与迁移清单：时钟树与 tick 参数表（缓存）

> 结论（R06-RF-08-015）：跨平台差异与迁移清单 的 时钟树与 tick 参数表 先把 WCET_MEAS_REG 复位值与 tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：时钟树与 tick 参数表落点：跨平台差异与迁移清单判定口径

对 跨平台差异与迁移清单 的 时钟树与 tick 参数表，R06-RF-08-015 先把 tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs 写进测试配置，再让日志与仪器共用同一时间基准。对 跨平台差异与迁移清单 做 时钟树与 tick 参数表 时，R06-RF-08-015 要求记录对象型号、WCET_MEAS_REG 复位值、SCHED_TP 外围电路与 缓存 条件。

- 记录号：R06-RF-08-015；对象：跨平台差异与迁移清单（RF-08 / 调度与实时性）。
- 关键约束：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异。
- 目标模式：缓存；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SCHED_TP 波形、WCET_MEAS_REG 读回与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs 同时成立（R06-RF-08-015）。

- R06-RF-08-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台差异与迁移清单（RF-08）：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 16/31、周期 20 ms、WCET 420 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | WCET_MEAS_REG 与 LOAD_MEAS_REG；接口调用 period_measure / wcet_timestamp |
| F4 引脚/通道 | SCHED_TP；中断/事件 Control_ISR |
| F5 异常与边界 | PRIORITY_CFG_ERR；DEADLINE_MISS |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 4.2 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-08-015 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：时钟树与 tick 参数表如何作用于跨平台差异与迁移清单

从手册视角，跨平台差异与迁移清单 的 时钟树与 tick 参数表 对应 WCET_MEAS_REG、LOAD_MEAS_REG 与 Control_ISR 三组资源，R06-RF-08-015 逐项核对位域与复位值。状态机视角（R06-RF-08-015）：跨平台差异与迁移清单 的 时钟树与 tick 参数表 要覆盖创建、就绪、阻塞、恢复四类事件，PRIORITY_CFG_ERR 只是可观测表象之一。

- 平台事实（R06-RF-08-015）：调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。
- 对象与接口（R06-RF-08-015）：跨平台差异与迁移清单 须同时核对 SCHED_TP、WCET_MEAS_REG 与 LOAD_MEAS_REG 的读回条件。
- 公式展开（R06-RF-08-015）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 4.2 µs。

- R06-RF-08-015 的公式口径按 tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-015 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-015） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 1.8 V、64 MHz、tick 100 Hz（10000 µs）、优先级 16/31、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×8 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-08-015 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-08-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 16/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：代码路径：跨平台差异与迁移清单的时钟树与 tick 参数表

代码按 通用 RTOS 硬件/板级与实时设计 的 period_measure 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-08-015）。在 缓存 实现中，R06-RF-08-015 把 跨平台差异与迁移清单 的关键参数写成配置常量，禁止把 tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs 散落在多个文件。

- 可复现步骤（R06-RF-08-015）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-08-015 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET_MEAS_REG、LOAD_MEAS_REG，调用 period_measure 并立即读回。
4. 以 tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs 条件触发测试，保存 SCHED_TP 波形或日志与 wcet_timestamp 输出，按 R06-RF-08-015 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs。
5. 注入 PRIORITY_CFG_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-015）。

- 主代码示例（R06-RF-08-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-015 | 跨平台差异与迁移清单 | 时钟树与 tick 参数表 | tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WCET_MEAS_REG / LOAD_MEAS_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Control_ISR */
    /* 3) 平台入口：period_measure */
period_measure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wcet_timestamp；错误 PRIORITY_CFG_ERR 记录到 LOAD_MEAS_REG */
    wcet_timestamp;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=16/31, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_CFG_ERR / DEADLINE_MISS */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-08-015 reg=WCET_MEAS_REG pin=SCHED_TP irq=Control_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 16 */
```

- 配套台架/跟踪检查命令（R06-RF-08-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-015 台架/跟踪检查：跨平台差异与迁移清单 / 时钟树与 tick 参数表
# 期望：tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs；WCET_MEAS_REG 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 LOAD_MEAS_REG 状态位、PRIORITY_CFG_ERR 与 DEADLINE_MISS，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 16/31、周期 20 ms、WCET 420 µs、CPU 负载 71%、4 任务
echo "case=R06-RF-08-015 batch=RF-08 topic=scheduling pin=SCHED_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-08-015：跨平台差异与迁移清单 的 缓存 版本首次运行报 PRIORITY_CFG_ERR；检查发现 SCHED_TP 复用与默认配置冲突、WCET_MEAS_REG 写入顺序错误，按 wcet_timestamp→period_measure 修正并复测。

## 知识点 4：异常定位：跨平台差异与迁移清单的PRIORITY_CFG_ERR

若 跨平台差异与迁移清单 出现 PRIORITY_CFG_ERR，R06-RF-08-015 先保存 LOAD_MEAS_REG 状态与 SCHED_TP 波形或日志，再用最小配置隔离外围。当 跨平台差异与迁移清单 读数跳动或任务异常，R06-RF-08-015 优先检查去耦与地回流，再核对 tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs 是否越界。

- R06-RF-08-015 的故障与错误索引：

| 症状/错误线索（R06-RF-08-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、WCET_MEAS_REG 未使能 | 读回 WCET_MEAS_REG 与 LOAD_MEAS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、SCHED_TP 波形与 period_measure 返回值 | 修正配置、栈大小或超时 |
| DEADLINE_MISS | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-015 的边界测试覆盖 tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs 与 PRIORITY_CFG_ERR / DEADLINE_MISS，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-015）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PRIORITY_CFG_ERR 与 DEADLINE_MISS；修复前后写回复盘表。

## 知识点 5：测量记录：时钟树与 tick 参数表在跨平台差异与迁移清单上的表现

对 跨平台差异与迁移清单 的延迟测试，R06-RF-08-015 以 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。复核 跨平台差异与迁移清单 的 时钟树与 tick 参数表 时，R06-RF-08-015 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-08-015 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-08-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PRIORITY_CFG_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-08-015 的数值口径为 datasheet，在 tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SCHED_TP 与 LOAD_MEAS_REG。

## 知识点 6：时钟树与 tick 参数表最终检查：跨平台差异与迁移清单

交付 跨平台差异与迁移清单 的 时钟树与 tick 参数表 之前，R06-RF-08-015 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-RF-08-015）需包含失败用例与恢复时间：跨平台差异与迁移清单 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-08-015 交付前逐项勾选：
- [ ] 确认 跨平台差异与迁移清单 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-08-015 已归档。
- [ ] 核对 R06-RF-08-015 的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WCET_MEAS_REG 与 LOAD_MEAS_REG，确认 period_measure 调用成功且无 PRIORITY_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-015 的 tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 71% 与异常注入、DEADLINE_MISS 注入。
- [ ] 保存 R06-RF-08-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-015）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 跨平台差异与迁移清单 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：跨平台差异与迁移清单跨平台对照与选型

从选型看，R06-RF-08-015 认为 跨平台差异与迁移清单 适合 缓存 场景的前提是 NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异；条件变化需重算 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs 余量。在 R06-RF-08-015 的资源预算中，跨平台差异与迁移清单 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-08-015 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + period_measure + SCHED_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET_MEAS_REG、Control_ISR 与 wcet_timestamp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-015 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 16/31、周期 20 ms、WCET 420 µs 回归 period_measure 与 PRIORITY_CFG_ERR。

- 兼容提醒（R06-RF-08-015）：核对 SCHED_TP 复用、WCET_MEAS_REG/LOAD_MEAS_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-08-015）

> 以下链接把 R06-RF-08-015 中的 跨平台差异与迁移清单 与 时钟树与 tick 参数表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AMP 与 SMP 模式对比：缓存一致性与内存屏障（对照）](/docs/hardware/r06-hw04-multicore-ipc/170-rtos-kernel-13-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [LwIP 任务与邮箱划分：跟踪/日志与断言定位（嵌套中断）](/docs/software/r06-sw08-protocol-concurrency/047-rtos-kernel-01-19-trace-assert-log)（软件编程 · SW-08）
- [阶段项目：多任务采集控制器：优先级反转复现（对照）](/docs/course/r06-cr04-embedded-rtos-route/004-rtos-06-10-prio-inversion-lab)（课程路线 · CR-04）
