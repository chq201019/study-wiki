---
category: course
description: SWD/SWO 与调试接口路线的中英术语与文档阅读：面向 CR-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-05-043）。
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
- topic/priority
- priority
- platform/course
- new
title: SWD/SWO 与调试接口路线：中英术语与文档阅读（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SWD/SWO 与调试接口路线：中英术语与文档阅读（优先级）

> 先看结论：SWD/SWO 与调试接口路线 做 中英术语与文档阅读 时，先量 SWO 与 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms，再读 中断延迟记录表 与 ISR 耗时表（R06-CR-05-043）确认配置生效。

## 知识点 1：边界先行：SWD/SWO 与调试接口路线的中英术语与文档阅读（R06-CR-05-043）

R06-CR-05-043 关注的不是孤立读数，而是 SWD/SWO 与调试接口路线 从 SWO 激励到 中断延迟记录表 状态再到 核对向量表偏移 返回值的证据链。若只保留一条 SWD/SWO 与调试接口路线 的 中英术语与文档阅读 结论，R06-CR-05-043 认为是先量 SWO 与 中断延迟记录表 复位值，再谈调度参数调整。

- 记录号：R06-CR-05-043；对象：SWD/SWO 与调试接口路线（CR-05 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验。
- 目标模式：优先级；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、中断延迟记录表 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、仿真模型、tick 100 Hz 同时成立（R06-CR-05-043）。

- R06-CR-05-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 与调试接口路线（CR-05）：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | 中断延迟记录表 与 ISR 耗时表；接口调用 核对向量表偏移 / 测量 ISR 进入延迟 |
| F4 引脚/通道 | SWO；中断/事件 SysTick_Handler |
| F5 异常与边界 | 中断标志未清；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 18.4 µs；tick 10000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-05-043 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：中英术语与文档阅读与ISR 耗时表

当 SWD/SWO 与调试接口路线 读数跳动或任务异常，R06-CR-05-043 优先检查去耦与地回流，再核对 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 是否越界。对 SWD/SWO 与调试接口路线 做边界注入，R06-CR-05-043 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。

- R06-CR-05-043 的故障与错误索引：

| 症状/错误线索（R06-CR-05-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、中断延迟记录表 未使能 | 读回 中断延迟记录表 与 ISR 耗时表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 中断标志未清 | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SWO 波形与 核对向量表偏移 返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、仿真模型、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-05-043 的边界测试覆盖 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与 中断标志未清 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-05-043）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 中断标志未清 与 中断未触发；修复前后写回复盘表。

## 知识点 3：测量记录：中英术语与文档阅读在SWD/SWO 与调试接口路线上的表现

对 SWD/SWO 与调试接口路线 做拉偏，R06-CR-05-043 把供电调到 5.0 V 的 ±10%、负载按 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 扩展 1.5 倍观察容差。在 R06-CR-05-043 中，SWD/SWO 与调试接口路线 的 中英术语与文档阅读 读数同时导出 CSV 与截图，文件名包含记录号、日期与 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms。

- R06-CR-05-043 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-05-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 13.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 18.4 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断标志未清 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-05-043 的数值口径为 calculated，在 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SWO 与 ISR 耗时表。

## 知识点 4：SWD/SWO 与调试接口路线的中英术语与文档阅读归档与下一步

验收 SWD/SWO 与调试接口路线 时，R06-CR-05-043 至少检查 SWO 波形、中断延迟记录表 读回、SysTick_Handler 计数、任务状态与日志五类证据。维护建议（R06-CR-05-043）：为 SWD/SWO 与调试接口路线 的 中英术语与文档阅读 建立月度回归，覆盖 中断标志未清、中断未触发 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、仿真模型、tick 100 Hz 三类回归项。

- R06-CR-05-043 交付前逐项勾选：
- [ ] 确认 SWD/SWO 与调试接口路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-05-043 已归档。
- [ ] 核对 R06-CR-05-043 的 SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 中断延迟记录表 与 ISR 耗时表，确认 核对向量表偏移 调用成功且无 中断标志未清。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-05-043 的 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、仿真模型、tick 100 Hz。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 57% 与异常注入、中断未触发 注入。
- [ ] 保存 R06-CR-05-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-05-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-05-043）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 与调试接口路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：SWD/SWO 与调试接口路线的中英术语与文档阅读

R06-CR-05-043 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本、目标型号与接线图，避免地址误用。在 R06-CR-05-043 的 优先级 版本里，参数按 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CR-05-043）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-05-043 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 中断延迟记录表、ISR 耗时表，调用 核对向量表偏移 并立即读回。
4. 以 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 条件触发测试，保存 SWO 波形或日志与 测量 ISR 进入延迟 输出，按 R06-CR-05-043 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、仿真模型、tick 100 Hz。
5. 注入 中断标志未清 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-05-043）。

- 主代码示例（R06-CR-05-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-05-043 | SWD/SWO 与调试接口路线 | 中英术语与文档阅读 | 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 2
QUEUE_LEN = 8
ITEM_B = 4

def setup():
    # reg=中断延迟记录表 reg2=ISR 耗时表 pin=SWO irq=SysTick_Handler；核对向量表偏移 / 测量 ISR 进入延迟
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断标志未清 / 中断未触发；栈余 320 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-05-043", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "SysTick_Handler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-05-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-05-043 台架/跟踪检查：SWD/SWO 与调试接口路线 / 中英术语与文档阅读
# 期望：软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms；中断延迟记录表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 ISR 耗时表 状态位、中断标志未清 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms）
echo "case=R06-CR-05-043 batch=CR-05 topic=isr-priority pin=SWO irq=SysTick_Handler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-05-043：优先级 验证中 SWD/SWO 与调试接口路线 触发“中断标志未清”；现场先量 5.0 V 与 SWO，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 SysTick_Handler 与日志，读回 中断延迟记录表 发现配置位未生效，修正后恢复 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms。

## 知识点 6：公式与事实：SWD/SWO 与调试接口路线的中英术语与文档阅读

理解 SWD/SWO 与调试接口路线 的 中英术语与文档阅读 可先画时序（R06-CR-05-043）：核对向量表偏移 触发→SWO 变化→SysTick_Handler 置位→测量 ISR 进入延迟 处理并回读 中断延迟记录表。从手册视角，SWD/SWO 与调试接口路线 的 中英术语与文档阅读 对应 中断延迟记录表、ISR 耗时表 与 SysTick_Handler 三组资源，R06-CR-05-043 逐项核对位域与复位值。

- 平台事实（R06-CR-05-043）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-05-043）：SWD/SWO 与调试接口路线 须同时核对 SWO、中断延迟记录表 与 ISR 耗时表 的读回条件。
- 公式展开（R06-CR-05-043）：中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 18.4 µs；tick 10000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-05-043 的公式口径按 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-05-043 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-05-043） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 5.0 V、120 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×4 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CR-05-043 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-05-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：中英术语与文档阅读选型：SWD/SWO 与调试接口路线的替代与边界

版本对照提醒（R06-CR-05-043）：SWD/SWO 与调试接口路线 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-CR-05-043 的兼容矩阵中，SWD/SWO 与调试接口路线 的寄存器位域、SysTick_Handler 语义与 测量 ISR 进入延迟 返回码是迁移最易错的三处。

- R06-CR-05-043 的跨平台与替代方案对照：

| 对照维度（R06-CR-05-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 核对向量表偏移 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、仿真模型、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 中断延迟记录表、SysTick_Handler 与 测量 ISR 进入延迟 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-05-043 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 回归 核对向量表偏移 与 中断标志未清。

- 兼容提醒（R06-CR-05-043）：核对 SWO 复用、中断延迟记录表/ISR 耗时表 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-05-043）

> 以下链接把 R06-CR-05-043 中的 SWD/SWO 与调试接口路线 与 中英术语与文档阅读 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断向量表对齐与重定位：引脚复用与中断引脚分配（嵌套中断）](/docs/hardware/r06-hw03-irq-priority-nesting/107-rtos-kernel-13-11-pinmux-irq-map)（硬件开发 · HW-03）
- [栈与中断嵌套：看门狗与故障安全](/docs/software/r06-sw05-memory-stack/047-isr-priority-11-18-watchdog-failsafe)（软件编程 · SW-05）
- [ESP32-C3 单核 RISC-V FreeRTOS：临界区与原子指令（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/042-rtos-kernel-03-12-critical-atomic-support)（芯片专栏 · CH-02）
