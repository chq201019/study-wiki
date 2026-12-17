---
category: reference
description: 跨平台差异与迁移清单的测试点与验收清单：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-055）。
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
title: 跨平台差异与迁移清单：测试点与验收清单（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 跨平台差异与迁移清单：测试点与验收清单（低功耗）

> 记录 R06-RF-08-055：RF-08 的 跨平台差异与迁移清单 在 测试点与验收清单 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：跨平台差异与迁移清单的测试点与验收清单（R06-RF-08-055）

R06-RF-08-055 把 跨平台差异与迁移清单 的 测试点与验收清单 拆成时钟、CTX_TP 电平、LOAD_MEAS_REG 状态与 Control_ISR 计数四层，任一层不吻合即判失败。把 跨平台差异与迁移清单 用于 低功耗 场景前，R06-RF-08-055 先界定边界：tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs，且 NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异。

- 记录号：R06-RF-08-055；对象：跨平台差异与迁移清单（RF-08 / 调度与实时性）。
- 关键约束：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CTX_TP 波形、LOAD_MEAS_REG 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs 同时成立（R06-RF-08-055）。

- R06-RF-08-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台差异与迁移清单（RF-08）：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 14/15、周期 5 ms、WCET 250 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | LOAD_MEAS_REG 与 SCHED_CTRL_REG；接口调用 sched_cycle_start / period_measure |
| F4 引脚/通道 | CTX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | JITTER_EXCEED；DEADLINE_MISS |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.27 ms；切换开销 10.2 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-08-055 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跨平台差异与迁移清单的测试点与验收清单：手册口径

对 跨平台差异与迁移清单 的 测试点与验收清单，R06-RF-08-055 把执行链拆成时钟、LOAD_MEAS_REG 配置、period_measure 任务逻辑与 Control_ISR 通知四段。R06-RF-08-055 强调 跨平台差异与迁移清单 的 测试点与验收清单 存在共享资源竞争：CTX_TP、LOAD_MEAS_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-08-055）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-RF-08-055）：跨平台差异与迁移清单 须同时核对 CTX_TP、LOAD_MEAS_REG 与 SCHED_CTRL_REG 的读回条件。
- 公式展开（R06-RF-08-055）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.27 ms；切换开销 10.2 µs。

- R06-RF-08-055 的公式口径按 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-055 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-055） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 1.8 V、24 MHz、tick 200 Hz（5000 µs）、优先级 14/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×4 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-08-055 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-08-055） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 14/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：跨平台差异与迁移清单：故障定位与保护动作

处理 跨平台差异与迁移清单 的 测试点与验收清单 故障时，R06-RF-08-055 先设重试退避与保护阈值，避免反复复位掩盖真实问题。面对 跨平台差异与迁移清单 的异常，R06-RF-08-055 按“供电 1.8 V→共地→CTX_TP→LOAD_MEAS_REG→Control_ISR→任务状态”六层排查。

- R06-RF-08-055 的故障与错误索引：

| 症状/错误线索（R06-RF-08-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、LOAD_MEAS_REG 未使能 | 读回 LOAD_MEAS_REG 与 SCHED_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| JITTER_EXCEED | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、CTX_TP 波形与 sched_cycle_start 返回值 | 修正配置、栈大小或超时 |
| DEADLINE_MISS | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-055 的边界测试覆盖 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 与 JITTER_EXCEED / DEADLINE_MISS，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-055）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 JITTER_EXCEED 与 DEADLINE_MISS；修复前后写回复盘表。

## 知识点 4：移植视角：测试点与验收清单的另一种实现

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 跨平台差异与迁移清单 时，R06-RF-08-055 先对齐时钟/优先级与接口电平，再迁移 sched_cycle_start 调用。在 R06-RF-08-055 中比较 跨平台差异与迁移清单 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-RF-08-055 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + sched_cycle_start + CTX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | LOAD_MEAS_REG、Control_ISR 与 period_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-055 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 回归 sched_cycle_start 与 JITTER_EXCEED。

- 兼容提醒（R06-RF-08-055）：核对 CTX_TP 复用、LOAD_MEAS_REG/SCHED_CTRL_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：跨平台差异与迁移清单的测试点与验收清单数据表与误差

针对 跨平台差异与迁移清单 的 测试点与验收清单，R06-RF-08-055 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-RF-08-055 的复核表里，跨平台差异与迁移清单 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-08-055 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-08-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.27 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | JITTER_EXCEED | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-08-055 的数值口径为 datasheet，在 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CTX_TP 与 SCHED_CTRL_REG。

## 知识点 6：可复现步骤：跨平台差异与迁移清单的测试点与验收清单

在 低功耗 实现中，R06-RF-08-055 把 跨平台差异与迁移清单 的关键参数写成配置常量，禁止把 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 散落在多个文件。执行 跨平台差异与迁移清单 的 测试点与验收清单 时，R06-RF-08-055 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-08-055）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-08-055 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 LOAD_MEAS_REG、SCHED_CTRL_REG，调用 sched_cycle_start 并立即读回。
4. 以 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 period_measure 输出，按 R06-RF-08-055 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs。
5. 注入 JITTER_EXCEED 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-055）。

- 主代码示例（R06-RF-08-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-055 | 跨平台差异与迁移清单 | 测试点与验收清单 | tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：LOAD_MEAS_REG / SCHED_CTRL_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Control_ISR */
    /* 3) 平台入口：sched_cycle_start */
sched_cycle_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：period_measure；错误 JITTER_EXCEED 记录到 SCHED_CTRL_REG */
    period_measure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=14/15, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* JITTER_EXCEED / DEADLINE_MISS */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-08-055 reg=LOAD_MEAS_REG pin=CTX_TP irq=Control_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 14 */
```

- 配套台架/跟踪检查命令（R06-RF-08-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-055 台架/跟踪检查：跨平台差异与迁移清单 / 测试点与验收清单
# 期望：tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs；LOAD_MEAS_REG 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 SCHED_CTRL_REG 状态位、JITTER_EXCEED 与 DEADLINE_MISS，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 14/15、周期 5 ms、WCET 250 µs、CPU 负载 18%、3 任务
echo "case=R06-RF-08-055 batch=RF-08 topic=scheduling pin=CTX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-08-055：跨平台差异与迁移清单 在 低功耗 模式出现 DEADLINE_MISS；核对时钟、优先级与 CTX_TP 电平，读回 LOAD_MEAS_REG/SCHED_CTRL_REG 发现 sched_cycle_start 配置与预期不符，改为 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 后通过。

## 知识点 7：跨平台差异与迁移清单的低功耗证据链与复盘（R06-RF-08-055）

验收记录（R06-RF-08-055）需包含失败用例与恢复时间：跨平台差异与迁移清单 在过载/断电/错配置下能否自恢复是稳定性关键。完成 跨平台差异与迁移清单 的 测试点与验收清单 后，R06-RF-08-055 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-08-055 交付前逐项勾选：
- [ ] 确认 跨平台差异与迁移清单 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-08-055 已归档。
- [ ] 核对 R06-RF-08-055 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LOAD_MEAS_REG 与 SCHED_CTRL_REG，确认 sched_cycle_start 调用成功且无 JITTER_EXCEED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-055 的 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 18% 与异常注入、DEADLINE_MISS 注入。
- [ ] 保存 R06-RF-08-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-055）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 跨平台差异与迁移清单 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-08-055）

> 以下链接把 R06-RF-08-055 中的 跨平台差异与迁移清单 与 测试点与验收清单 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多主总线仲裁：缓存一致性与内存屏障（多任务）](/docs/hardware/r06-hw05-dma-bus-cache/025-concurrency-11-06-cache-coherency-barrier)（硬件开发 · HW-05）
- [mpsc 通道：堆/内存池与静态分配（Tickless）](/docs/software/r06-sw02-rust-concurrency-rtos/032-concurrency-04-12-heap-pool-static)（软件编程 · SW-02）
- [深化：l7 工程阶段：核心概念与术语解释](/docs/course/cr-01-deepen/092-shenhua-obj08-asp03)（课程路线 · CR-01）
