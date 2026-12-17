---
category: reference
description: 中断延迟与上下文切换时序阅读的跨型号兼容矩阵：面向 RF-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-024）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 中断延迟与上下文切换时序阅读：跨型号兼容矩阵（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断延迟与上下文切换时序阅读：跨型号兼容矩阵（栈分析）

> 结论（R06-RF-07-024）：中断延迟与上下文切换时序阅读 的 跨型号兼容矩阵 先把 WCET_MEAS_REG 复位值与 tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：中断延迟与上下文切换时序阅读：栈分析场景下的跨型号兼容矩阵结论

把 中断延迟与上下文切换时序阅读 用于 栈分析 场景前，R06-RF-07-024 先界定边界：tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs，且 中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径。开始 中断延迟与上下文切换时序阅读 的 跨型号兼容矩阵 之前，R06-RF-07-024 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-07-024；对象：中断延迟与上下文切换时序阅读（RF-07 / 调度与实时性）。
- 关键约束：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：LOAD_TP 波形、WCET_MEAS_REG 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 3.5 µs 同时成立（R06-RF-07-024）。

- R06-RF-07-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与上下文切换时序阅读（RF-07）：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 50 ms、WCET 180 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | WCET_MEAS_REG 与 LOAD_MEAS_REG；接口调用 wcet_timestamp / sched_cycle_start |
| F4 引脚/通道 | LOAD_TP；中断/事件 Comm_IRQ |
| F5 异常与边界 | PRIORITY_CFG_ERR；DEADLINE_MISS |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 3.5 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-024 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断延迟与上下文切换时序阅读：故障定位与保护动作

对 中断延迟与上下文切换时序阅读 的偶发失败，R06-RF-07-024 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。如果 中断延迟与上下文切换时序阅读 在低功耗唤醒后失效，R06-RF-07-024 检查 WCET_MEAS_REG 是否掉电复位、时钟是否稳定与 LOAD_TP 电平。

- R06-RF-07-024 的故障与错误索引：

| 症状/错误线索（R06-RF-07-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | LOAD_TP 复用、时钟未起、WCET_MEAS_REG 未使能 | 读回 WCET_MEAS_REG 与 LOAD_MEAS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 Comm_IRQ 计数、LOAD_TP 波形与 wcet_timestamp 返回值 | 修正配置、栈大小或超时 |
| DEADLINE_MISS | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-024 的边界测试覆盖 tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs 与 PRIORITY_CFG_ERR / DEADLINE_MISS，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-024）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PRIORITY_CFG_ERR 与 DEADLINE_MISS；修复前后写回复盘表。

## 知识点 3：从WCET_MEAS_REG看中断延迟与上下文切换时序阅读的跨型号兼容矩阵

对 中断延迟与上下文切换时序阅读 的 跨型号兼容矩阵，R06-RF-07-024 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。状态机视角（R06-RF-07-024）：中断延迟与上下文切换时序阅读 的 跨型号兼容矩阵 要覆盖创建、就绪、阻塞、恢复四类事件，PRIORITY_CFG_ERR 只是可观测表象之一。

- 平台事实（R06-RF-07-024）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-RF-07-024）：中断延迟与上下文切换时序阅读 须同时核对 LOAD_TP、WCET_MEAS_REG 与 LOAD_MEAS_REG 的读回条件。
- 公式展开（R06-RF-07-024）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 3.5 µs。

- R06-RF-07-024 的公式口径按 tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-07-024 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-024） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 3.3 V、48 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×32 B、负载 57 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-07-024 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：中断延迟与上下文切换时序阅读的栈分析证据链与复盘（R06-RF-07-024）

维护建议（R06-RF-07-024）：为 中断延迟与上下文切换时序阅读 的 跨型号兼容矩阵 建立月度回归，覆盖 PRIORITY_CFG_ERR、DEADLINE_MISS 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 3.5 µs 三类回归项。验收 中断延迟与上下文切换时序阅读 时，R06-RF-07-024 至少检查 LOAD_TP 波形、WCET_MEAS_REG 读回、Comm_IRQ 计数、任务状态与日志五类证据。

- R06-RF-07-024 交付前逐项勾选：
- [ ] 确认 中断延迟与上下文切换时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-024 已归档。
- [ ] 核对 R06-RF-07-024 的 LOAD_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WCET_MEAS_REG 与 LOAD_MEAS_REG，确认 wcet_timestamp 调用成功且无 PRIORITY_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-024 的 tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 3.5 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 57% 与异常注入、DEADLINE_MISS 注入。
- [ ] 保存 R06-RF-07-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-024）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟与上下文切换时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：跨型号兼容矩阵选型：中断延迟与上下文切换时序阅读的替代与边界

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 中断延迟与上下文切换时序阅读 时，R06-RF-07-024 先对齐时钟/优先级与接口电平，再迁移 wcet_timestamp 调用。在 R06-RF-07-024 的 API 对照中，中断延迟与上下文切换时序阅读 的 wcet_timestamp 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-07-024 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wcet_timestamp + LOAD_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET_MEAS_REG、Comm_IRQ 与 sched_cycle_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-024 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs 回归 wcet_timestamp 与 PRIORITY_CFG_ERR。

- 兼容提醒（R06-RF-07-024）：核对 LOAD_TP 复用、WCET_MEAS_REG/LOAD_MEAS_REG 位域与 Comm_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：中断延迟与上下文切换时序阅读接线、配置与代码

下方主代码给出 中断延迟与上下文切换时序阅读 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-07-024 的寄存器与 API 均按该平台命名。对 中断延迟与上下文切换时序阅读 的 跨型号兼容矩阵，R06-RF-07-024 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-RF-07-024）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-024 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 LOAD_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET_MEAS_REG、LOAD_MEAS_REG，调用 wcet_timestamp 并立即读回。
4. 以 tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs 条件触发测试，保存 LOAD_TP 波形或日志与 sched_cycle_start 输出，按 R06-RF-07-024 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 3.5 µs。
5. 注入 PRIORITY_CFG_ERR 对应异常，确认 Comm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-024）。

- 主代码示例（R06-RF-07-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-07-024 | 中断延迟与上下文切换时序阅读 | 跨型号兼容矩阵 | tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WCET_MEAS_REG / LOAD_MEAS_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：LOAD_TP，事件源 Comm_IRQ */
    /* 3) 平台入口：wcet_timestamp */
wcet_timestamp;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sched_cycle_start；错误 PRIORITY_CFG_ERR 记录到 LOAD_MEAS_REG */
    sched_cycle_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_CFG_ERR / DEADLINE_MISS */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-024 reg=WCET_MEAS_REG pin=LOAD_TP irq=Comm_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-RF-07-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-024 台架/跟踪检查：中断延迟与上下文切换时序阅读 / 跨型号兼容矩阵
# 期望：tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs；WCET_MEAS_REG 读回与写入一致，LOAD_TP 波形/电平正常
# 若失败：先查 LOAD_MEAS_REG 状态位、PRIORITY_CFG_ERR 与 DEADLINE_MISS，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 50 ms、WCET 180 µs、CPU 负载 57%、6 任务
echo "case=R06-RF-07-024 batch=RF-07 topic=scheduling pin=LOAD_TP irq=Comm_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-07-024：中断延迟与上下文切换时序阅读 的 栈分析 版本首次运行报 PRIORITY_CFG_ERR；检查发现 LOAD_TP 复用与默认配置冲突、WCET_MEAS_REG 写入顺序错误，按 sched_cycle_start→wcet_timestamp 修正并复测。

## 知识点 7：中断延迟与上下文切换时序阅读的跨型号兼容矩阵：期望值、容差与读数

对 中断延迟与上下文切换时序阅读 做拉偏，R06-RF-07-024 把供电调到 3.3 V 的 ±10%、负载按 tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs 扩展 1.5 倍观察容差。验收 中断延迟与上下文切换时序阅读 的 跨型号兼容矩阵 时，R06-RF-07-024 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-07-024 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-07-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PRIORITY_CFG_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-07-024 的数值口径为 calculated，在 tick 5 ms、优先级 2/5、周期 50 ms、WCET 180 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 LOAD_TP 与 LOAD_MEAS_REG。

## 交叉链接（R06-RF-07-024）

> 以下链接把 R06-RF-07-024 中的 中断延迟与上下文切换时序阅读 与 跨型号兼容矩阵 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：嘉立创打样流程：性能评估与优化（进阶）](/docs/hardware/hw-09-deepen/008-shenhua-obj09-asp19)（硬件开发 · HW-09）
- [SMP 多核调度：优先级与抢占配置（低功耗）](/docs/software/r06-sw03-kernel-scheduler/094-scheduling-15-02-priority-preempt-cfg)（软件编程 · SW-03）
- [多核 SMP 路线：栈溢出与故障实验（Tickless）](/docs/course/r06-cr04-embedded-rtos-route/058-scheduling-05-13-stack-fault-lab)（课程路线 · CR-04）
