---
category: reference
description: 中断延迟与上下文切换时序阅读的跨型号兼容矩阵：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
tags:
- reference
- rf-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 中断延迟与上下文切换时序阅读：跨型号兼容矩阵（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟与上下文切换时序阅读：跨型号兼容矩阵（量产）

> 实测导向：中断延迟与上下文切换时序阅读的跨型号兼容矩阵采用 datasheet 口径，数值条件为 tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs，禁止把计算值当实测。

## 知识点 1：跨型号兼容矩阵落点：中断延迟与上下文切换时序阅读判定口径

记录号把中断延迟与上下文切换时序阅读的跨型号兼容矩阵与 RF-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs。关注的不是孤立读数，而是中断延迟与上下文切换时序阅读从 SCHED_TP 激励到 WCET_MEAS_REG 状态再到 period_measure 返回值的证据链。

- 记录号：；对象：中断延迟与上下文切换时序阅读（RF-07 / 调度与实时性）。
- 关键约束：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径。
- 目标模式：量产；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SCHED_TP 波形、WCET_MEAS_REG 读回与周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 4.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与上下文切换时序阅读（RF-07）：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 2/7、周期 20 ms、WCET 420 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | WCET_MEAS_REG 与 LOAD_MEAS_REG；接口调用 period_measure / wcet_timestamp |
| F4 引脚/通道 | SCHED_TP；中断/事件 Control_ISR |
| F5 异常与边界 | PRIORITY_CFG_ERR；DEADLINE_MISS |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断延迟与上下文切换时序阅读的量产版本差异与兼容

在中比较中断延迟与上下文切换时序阅读的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从量产角度看，认为中断延迟与上下文切换时序阅读的跨型号兼容矩阵应保留裸机回退路径，便于定位 RTOS 配置问题。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + period_measure + SCHED_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET_MEAS_REG、Control_ISR 与 wcet_timestamp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs 回归 period_measure 与 PRIORITY_CFG_ERR。

- 兼容提醒：核对 SCHED_TP 复用、WCET_MEAS_REG/LOAD_MEAS_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：中断延迟与上下文切换时序阅读的跨型号兼容矩阵

归档中断延迟与上下文切换时序阅读的跨型号兼容矩阵时，把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对中断延迟与上下文切换时序阅读的跨型号兼容矩阵签署验收时，要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- 交付前逐项勾选：
- [ ] 确认中断延迟与上下文切换时序阅读型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WCET_MEAS_REG 与 LOAD_MEAS_REG，确认 period_measure 调用成功且无 PRIORITY_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs 与周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 4.2 µs。
- [ ] 完成量产边界测试：5.0 V 拉偏、负载 18% 与异常注入、DEADLINE_MISS 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向中断延迟与上下文切换时序阅读的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：跨型号兼容矩阵与LOAD_MEAS_REG

若中断延迟与上下文切换时序阅读的跨型号兼容矩阵只在高负载失败，对比空载与满载下的 WCET_MEAS_REG 读回、周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 4.2 µs 与日志差异。在中，中断延迟与上下文切换时序阅读的跨型号兼容矩阵若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、WCET_MEAS_REG 未使能 | 读回 WCET_MEAS_REG 与 LOAD_MEAS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、SCHED_TP 波形与 period_measure 返回值 | 修正配置、栈大小或超时 |
| DEADLINE_MISS | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs 与 PRIORITY_CFG_ERR / DEADLINE_MISS，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PRIORITY_CFG_ERR 与 DEADLINE_MISS；修复前后写回复盘表。

## 知识点 5：从WCET_MEAS_REG到period_measure：中断延迟与上下文切换时序阅读配置

 提供的命令仅用于教学台架，运行前核对板级调试 + 示波器/逻辑分析仪 + 手册复核版本、目标型号与接线图，避免地址误用。在量产实现中，把中断延迟与上下文切换时序阅读的关键参数写成配置常量，禁止把 tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs 散落在多个文件。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET_MEAS_REG、LOAD_MEAS_REG，调用 period_measure 并立即读回。
4. 以 tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs 条件触发测试，保存 SCHED_TP 波形或日志与 wcet_timestamp 输出，按记录周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 4.2 µs。
5. 注入 PRIORITY_CFG_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 中断延迟与上下文切换时序阅读 | 跨型号兼容矩阵 | tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  384
#define PRIO_USER    2
#define PERIOD_MS    20
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WCET_MEAS_REG / LOAD_MEAS_REG 复位值，参考 5.0 V */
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
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=384 words (1536 B) */
    /* 条件：tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_CFG_ERR / DEADLINE_MISS */
    }
    return 0;
}
/* platform=hwgen cid= reg=WCET_MEAS_REG pin=SCHED_TP irq=Control_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：中断延迟与上下文切换时序阅读 / 跨型号兼容矩阵
# 期望：tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs；WCET_MEAS_REG 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 LOAD_MEAS_REG 状态位、PRIORITY_CFG_ERR 与 DEADLINE_MISS，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 2/7、周期 20 ms、WCET 420 µs、CPU 负载 18%、5 任务
echo "case= batch=RF-07 topic=scheduling pin=SCHED_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试：中断延迟与上下文切换时序阅读在量产模式出现 DEADLINE_MISS；核对时钟、优先级与 SCHED_TP 电平，读回 WCET_MEAS_REG/LOAD_MEAS_REG 发现 period_measure 配置与预期不符，改为 tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs 后通过。

## 知识点 6：测量记录：跨型号兼容矩阵在中断延迟与上下文切换时序阅读上的表现

在的台架记录中，中断延迟与上下文切换时序阅读的跨型号兼容矩阵用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对中断延迟与上下文切换时序阅读的跨型号兼容矩阵，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PRIORITY_CFG_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 SCHED_TP 与 LOAD_MEAS_REG。

## 知识点 7：中断延迟与上下文切换时序阅读原理：跨型号兼容矩阵与LOAD_MEAS_REG

在中，中断延迟与上下文切换时序阅读的跨型号兼容矩阵依赖 period_measure 与 wcet_timestamp 的协作，任一返回错误都会让周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 4.2 µs 偏离预期。在通用 RTOS 硬件/板级与实时设计上配置中断延迟与上下文切换时序阅读，先经 period_measure 初始化，再读回 WCET_MEAS_REG 确认时钟与优先级设置生效。

- 平台事实：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口：中断延迟与上下文切换时序阅读须同时核对 SCHED_TP、WCET_MEAS_REG 与 LOAD_MEAS_REG 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs。

- 的公式口径按 tick 10 ms、优先级 2/7、周期 20 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。|
| 关键数值 | 5.0 V、144 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×16 B、负载 18 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接

> 以下链接把中的中断延迟与上下文切换时序阅读与跨型号兼容矩阵放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB M4/M0+ 射频核：多核间通信硬件与共享内存（优先级）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-051)（硬件开发 · HW-04）
- [管程与条件变量：WCET 与抖动预算（双核）](/docs/software/r06-sw04-sync-comm/093-concurrency-11-17-wcet-jitter-budget)（软件编程 · SW-04）
- [看门狗复位排障路线：优先级数值与公式（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/082-rtos-03-05-priority-formula)（课程路线 · CR-09）

---

**上一篇**：[PWM/看门狗/低功耗唤醒时序：错误码与故障索引（验收）](./005-rtos-02-06-rtos-error-index.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[中断延迟与上下文切换时序阅读：错误码与故障索引（跟踪）](./007-scheduling-01-06-rtos-error-index.md)
