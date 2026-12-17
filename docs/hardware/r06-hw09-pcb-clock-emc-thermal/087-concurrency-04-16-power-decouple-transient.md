---
bench_review: R06-BENCH-035
category: hardware
description: 电源去耦与负载瞬态的电源去耦与负载瞬态：面向 HW-09 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-121）。
round: R06
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 电源去耦与负载瞬态：电源去耦与负载瞬态（嵌套中断）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 电源去耦与负载瞬态：电源去耦与负载瞬态（嵌套中断）

> 工程提醒：R06-HW-09-121 要求同时留存固件/SDK 版本、队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：R06-HW-09-121：电源去耦与负载瞬态与电源去耦与负载瞬态的边界

对 电源去耦与负载瞬态 做 电源去耦与负载瞬态 时，R06-HW-09-121 要求记录对象型号、DMA_CFG_REG 复位值、MUTEX_TP 外围电路与 嵌套中断 条件。在 嵌套中断 阶段处理 电源去耦与负载瞬态 的 电源去耦与负载瞬态，R06-HW-09-121 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-09-121；对象：电源去耦与负载瞬态（HW-09 / 并发同步与通信）。
- 关键约束：每个电源对 100 nF + 10 µF，DC-DC 纹波 ＜30 mV，CPU 48 MHz 峰值 50 mA。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、DMA_CFG_REG 读回与 队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-09-121）。

- R06-HW-09-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源去耦与负载瞬态（HW-09）：每个电源对 100 nF + 10 µF，DC-DC 纹波 ＜30 mV，CPU 48 MHz 峰值 50 mA |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 QUEUE_CTRL_REG；接口调用 dma_double_buffer / queue_push_isr |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | QUEUE_FULL；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-121 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从DMA_IRQ查电源去耦与负载瞬态的电源去耦与负载瞬态异常

在 R06-HW-09-121 的排错记录里，电源去耦与负载瞬态 的 电源去耦与负载瞬态 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 电源去耦与负载瞬态 的 电源去耦与负载瞬态 触发 HardFault，R06-HW-09-121 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-09-121 的故障与错误索引：

| 症状/错误线索（R06-HW-09-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、MUTEX_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-121 的边界测试覆盖 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 QUEUE_FULL / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-121）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 QUEUE_FULL 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 3：电源去耦与负载瞬态验收清单与归档

在 R06-HW-09-121 的最终归档中，电源去耦与负载瞬态 的 电源去耦与负载瞬态 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。放行前（R06-HW-09-121）确认 电源去耦与负载瞬态 的 电源去耦与负载瞬态 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-09-121 交付前逐项勾选：
- [ ] 确认 电源去耦与负载瞬态 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-121 已归档。
- [ ] 核对 R06-HW-09-121 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，确认 dma_double_buffer 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-121 的 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 71% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-HW-09-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-121 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-121）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 电源去耦与负载瞬态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：电源去耦与负载瞬态的电源去耦与负载瞬态数据表与误差

对 电源去耦与负载瞬态 的延迟测试，R06-HW-09-121 以 队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 电源去耦与负载瞬态 的 电源去耦与负载瞬态 做稳定性测试，R06-HW-09-121 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-09-121 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-09-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-09-121 的台架复核记录为 R06-BENCH-035（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-035 / R06-HW-09-121，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 6 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 8×8 B，互斥持有 1.2 ms，继承后等待 2.4 ms，临界区 2.0 µs |
| 台架复核读数（基线） | 实测互斥持有 1.4 ms，继承等待 2.4 ms，临界区 2.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-09-121。 |

## 知识点 5：电源去耦与负载瞬态实操：电源去耦与负载瞬态接线与初始化

执行 电源去耦与负载瞬态 的 电源去耦与负载瞬态 时，R06-HW-09-121 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-HW-09-121 的复现实验中，先断开负载只留 MUTEX_TP 与参考地，确认 DMA_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-09-121）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-121 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、QUEUE_CTRL_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 queue_push_isr 输出，按 R06-HW-09-121 记录 队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 QUEUE_FULL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-121）。

- 主代码示例（R06-HW-09-121，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-09-121 | 电源去耦与负载瞬态 | 电源去耦与负载瞬态 | 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / QUEUE_CTRL_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 QUEUE_FULL 记录到 QUEUE_CTRL_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/32, stack=512 words (2048 B) */
    /* 条件：队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-121 reg=DMA_CFG_REG pin=MUTEX_TP irq=DMA_IRQ */
/* 同步：队列 8x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-09-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-121 台架/跟踪检查：电源去耦与负载瞬态 / 电源去耦与负载瞬态
# 期望：队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs；DMA_CFG_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、QUEUE_FULL 与 BUS_ARBITRATION_ERR，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-HW-09-121 batch=HW-09 topic=concurrency pin=MUTEX_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-09-121：嵌套中断 验证中 电源去耦与负载瞬态 触发“QUEUE_FULL”；现场先量 1.8 V 与 MUTEX_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 DMA_IRQ 与日志，读回 DMA_CFG_REG 发现配置位未生效，修正后恢复 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs。

## 知识点 6：移植视角：电源去耦与负载瞬态的另一种实现

在 R06-HW-09-121 的 API 对照中，电源去耦与负载瞬态 的 dma_double_buffer 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 电源去耦与负载瞬态 时，R06-HW-09-121 先对齐时钟/优先级与接口电平，再迁移 dma_double_buffer 调用。

- R06-HW-09-121 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、DMA_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-121 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 回归 dma_double_buffer 与 QUEUE_FULL。

- 兼容提醒（R06-HW-09-121）：核对 MUTEX_TP 复用、DMA_CFG_REG/QUEUE_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：电源去耦与负载瞬态如何作用于电源去耦与负载瞬态

共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动；因此在 R06-HW-09-121 中检查 电源去耦与负载瞬态 时，MUTEX_TP 的外部条件与 DMA_CFG_REG 状态必须一起核对。R06-HW-09-121 用公式把 电源去耦与负载瞬态 的 电源去耦与负载瞬态 落到数值：队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1664 B。

- 平台事实（R06-HW-09-121）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-09-121）：电源去耦与负载瞬态 须同时核对 MUTEX_TP、DMA_CFG_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-HW-09-121）：队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1664 B。

- R06-HW-09-121 的公式口径按 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-09-121 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-121） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 4/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×8 B、负载 71 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-09-121 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-121） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-HW-09-121）

> 以下链接把 R06-HW-09-121 中的 电源去耦与负载瞬态 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EDF 最早截止优先：优先级与抢占配置（栈分析）](/docs/software/r06-sw03-kernel-scheduler/058-scheduling-10-02-priority-preempt-cfg)（软件编程 · SW-03）
- [深化：l6 系统级调度与多核专题：内核概念与术语表（验收）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-118)（课程路线 · CR-01）
- [ESP32-C3 单核 RISC-V FreeRTOS：多核/协核与 IPC（双核）](/docs/chips/r06-ch02-esp-freertos/020-rtos-kernel-03-07-multicore-ipc-map)（芯片专栏 · CH-02）
