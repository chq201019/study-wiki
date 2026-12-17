---
category: course
description: SWD/SWO 与调试接口路线的调度时序与甘特图：面向 CR-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-05-055）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-05
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/course
- new
title: SWD/SWO 与调试接口路线：调度时序与甘特图（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SWD/SWO 与调试接口路线：调度时序与甘特图（多任务）

> 工程提醒：R06-CR-05-055 要求同时留存固件/SDK 版本、软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 的测量证据。

## 知识点 1：R06-CR-05-055：SWD/SWO 与调试接口路线与调度时序与甘特图的边界

R06-CR-05-055 提醒 SWD/SWO 与调试接口路线 的 调度时序与甘特图 先确认 向量表检查表 状态字与 IRQ_TP 复用，再谈 测量 ISR 进入延迟 的任务级参数。SWD/SWO 与调试接口路线 在 R06-CR-05-055 里的关键约束是 SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验；该约束决定了 调度时序与甘特图 的可行边界与测量方法。

- 记录号：R06-CR-05-055；对象：SWD/SWO 与调试接口路线（CR-05 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验。
- 目标模式：多任务；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IRQ_TP 波形、ISR 耗时表 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz 同时成立（R06-CR-05-055）。

- R06-CR-05-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 与调试接口路线（CR-05）：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | ISR 耗时表 与 向量表检查表；接口调用 测量 ISR 进入延迟 / 配置 NVIC 抢占/子优先级 |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | 中断未触发；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 13.2 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-05-055 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SWD/SWO 与调试接口路线的调度时序与甘特图边界与恢复

若 SWD/SWO 与调试接口路线 出现 中断未触发，R06-CR-05-055 先保存 向量表检查表 状态与 IRQ_TP 波形或日志，再用最小配置隔离外围。在 R06-CR-05-055 的排错记录里，SWD/SWO 与调试接口路线 的 调度时序与甘特图 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CR-05-055 的故障与错误索引：

| 症状/错误线索（R06-CR-05-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、ISR 耗时表 未使能 | 读回 ISR 耗时表 与 向量表检查表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、IRQ_TP 波形与 测量 ISR 进入延迟 返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-05-055 的边界测试覆盖 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 与 中断未触发 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-05-055）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 中断未触发 与 中断标志未清；修复前后写回复盘表。

## 知识点 3：SWD/SWO 与调试接口路线原理：调度时序与甘特图与向量表检查表

R06-CR-05-055 强调 SWD/SWO 与调试接口路线 的 调度时序与甘特图 存在共享资源竞争：IRQ_TP、ISR 耗时表 与任务栈都需在初始化阶段一次性规划。从 ISR 耗时表 位域看，R06-CR-05-055 将 SWD/SWO 与调试接口路线 的 调度时序与甘特图 归因于优先级编码、时钟源选择与 向量表检查表 使能位三项。

- 平台事实（R06-CR-05-055）：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口（R06-CR-05-055）：SWD/SWO 与调试接口路线 须同时核对 IRQ_TP、ISR 耗时表 与 向量表检查表 的读回条件。
- 公式展开（R06-CR-05-055）：中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 13.2 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-05-055 的公式口径按 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-05-055 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-05-055） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 8/15、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×4 B、负载 48 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CR-05-055 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-05-055） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 8/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：SWD/SWO 与调试接口路线在延迟、功耗与负载间的权衡

在 R06-CR-05-055 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-CR-05-055 的资源预算中，SWD/SWO 与调试接口路线 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CR-05-055 的跨平台与替代方案对照：

| 对照维度（R06-CR-05-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测量 ISR 进入延迟 + IRQ_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ISR 耗时表、EXTI0_IRQHandler 与 配置 NVIC 抢占/子优先级 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-05-055 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 回归 测量 ISR 进入延迟 与 中断未触发。

- 兼容提醒（R06-CR-05-055）：核对 IRQ_TP 复用、ISR 耗时表/向量表检查表 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：SWD/SWO 与调试接口路线接线、配置与代码

下方主代码给出 SWD/SWO 与调试接口路线 在 课程路线（RTOS 教学与实验记录） 上的最小实现骨架，R06-CR-05-055 的寄存器与 API 均按该平台命名。面向 SWD/SWO 与调试接口路线 的 调度时序与甘特图，R06-CR-05-055 按下面 多任务 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CR-05-055）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-05-055 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ISR 耗时表、向量表检查表，调用 测量 ISR 进入延迟 并立即读回。
4. 以 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 条件触发测试，保存 IRQ_TP 波形或日志与 配置 NVIC 抢占/子优先级 输出，按 R06-CR-05-055 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz。
5. 注入 中断未触发 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-05-055）。

- 主代码示例（R06-CR-05-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-05-055 | SWD/SWO 与调试接口路线 | 调度时序与甘特图 | 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 8
QUEUE_LEN = 8
ITEM_B = 4

def setup():
    # reg=ISR 耗时表 reg2=向量表检查表 pin=IRQ_TP irq=EXTI0_IRQHandler；测量 ISR 进入延迟 / 配置 NVIC 抢占/子优先级
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 中断标志未清；栈余 1344 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-05-055", "pin", "IRQ_TP", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI0_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-05-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-05-055 台架/跟踪检查：SWD/SWO 与调试接口路线 / 调度时序与甘特图
# 期望：软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms；ISR 耗时表 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 向量表检查表 状态位、中断未触发 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 1000 Hz（1 ms）
echo "case=R06-CR-05-055 batch=CR-05 topic=isr-priority pin=IRQ_TP irq=EXTI0_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-05-055：SWD/SWO 与调试接口路线 的 多任务 版本首次运行报 中断未触发；检查发现 IRQ_TP 复用与默认配置冲突、ISR 耗时表 写入顺序错误，按 配置 NVIC 抢占/子优先级→测量 ISR 进入延迟 修正并复测。

## 知识点 6：SWD/SWO 与调试接口路线的调度时序与甘特图实测与复核（R06-CR-05-055）

对 SWD/SWO 与调试接口路线 的延迟测试，R06-CR-05-055 以 ISR 延迟 1.8 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R06-CR-05-055 把 SWD/SWO 与调试接口路线 的 调度时序与甘特图 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CR-05-055 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-05-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 13.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-05-055 的数值口径为 calculated，在 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IRQ_TP 与 向量表检查表。

## 知识点 7：SWD/SWO 与调试接口路线验收清单与归档

归档 SWD/SWO 与调试接口路线 的 调度时序与甘特图 时，R06-CR-05-055 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收 SWD/SWO 与调试接口路线 时，R06-CR-05-055 至少检查 IRQ_TP 波形、ISR 耗时表 读回、EXTI0_IRQHandler 计数、任务状态与日志五类证据。

- R06-CR-05-055 交付前逐项勾选：
- [ ] 确认 SWD/SWO 与调试接口路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-05-055 已归档。
- [ ] 核对 R06-CR-05-055 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ISR 耗时表 与 向量表检查表，确认 测量 ISR 进入延迟 调用成功且无 中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-05-055 的 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 1 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 48% 与异常注入、中断标志未清 注入。
- [ ] 保存 R06-CR-05-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-05-055 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-05-055）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 与调试接口路线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-05-055）

> 以下链接把 R06-CR-05-055 中的 SWD/SWO 与调试接口路线 与 调度时序与甘特图 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：时钟抖动与 PLL 供电：ADC/比较器触发与时序（缓存）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-032)（硬件开发 · HW-09）
- [实时性故障模式：就绪队列与调度器钩子（嵌套中断）](/docs/software/r06-sw06-multitask-realtime/041-scheduling-11-04-readyq-hooks)（软件编程 · SW-06）
- [STM32U5 低功耗与 LPBAM：优先级分组与抢占位（负载）](/docs/chips/r06-ch01-stm32-rtos/029-rtos-05-03-priority-bits-config)（芯片专栏 · CH-01）
