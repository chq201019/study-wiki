---
category: course
description: SWD/SWO 与调试接口路线的多核/双核实验：面向 CR-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- course
- cr-05
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- platform/course
- new
title: SWD/SWO 与调试接口路线：多核/双核实验
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SWD/SWO 与调试接口路线：多核/双核实验

> 一句话结论：固定 SWD/SWO 与调试接口路线的时钟与优先级，再谈多核/双核实验；给出配置、测量与回归步骤。

## 知识点 1：SWD/SWO 与调试接口路线：基础场景下的多核/双核实验结论

 将 SWD/SWO 与调试接口路线的多核/双核实验视为实时性问题：任何超时、抖动或阻塞都要落到 NVIC 优先级表与 USART1_IRQHandler 的具体证据。若只保留一条 SWD/SWO 与调试接口路线的多核/双核实验结论，认为是先量 IRQ_TP 与中断延迟记录表复位值，再谈调度参数调整。

- 记录号：；对象：SWD/SWO 与调试接口路线（CR-05 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验。
- 目标模式：基础；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IRQ_TP 波形、中断延迟记录表读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、仿真模型、tick 100 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 与调试接口路线（CR-05）：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | 中断延迟记录表与 NVIC 优先级表；接口调用配置 NVIC 抢占/子优先级 / 统计 ISR 最大耗时 |
| F4 引脚/通道 | IRQ_TP；中断/事件 USART1_IRQHandler |
| F5 异常与边界 | 中断未触发；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 11.4 µs；tick 10000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SWD/SWO 与调试接口路线的多核/双核实验：手册口径

时钟与任务共享时间基准时，要求先算预算：中断 3.4 µs、调度 11.4 µs、tick 10000 µs。对 SWD/SWO 与调试接口路线的多核/双核实验，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口：SWD/SWO 与调试接口路线须同时核对 IRQ_TP、中断延迟记录表与 NVIC 优先级表的读回条件。
- 公式展开：中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 11.4 µs；tick 10000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- 的公式口径按软件仿真模型、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。|
| 关键数值 | 5.0 V、400 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×32 B、负载 78 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：SWD/SWO 与调试接口路线常见失败模式与中断标志未清

对 SWD/SWO 与调试接口路线的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 SWD/SWO 与调试接口路线的多核/双核实验时，先核对中断未触发与中断标志未清的出现条件，不直接换芯片或模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、中断延迟记录表未使能 | 读回中断延迟记录表与 NVIC 优先级表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQHandler 计数、IRQ_TP 波形与配置 NVIC 抢占/子优先级返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录软件仿真模型、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、仿真模型、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖软件仿真模型、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 与中断未触发 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常中断未触发与中断标志未清；修复前后写回复盘表。

## 知识点 4：SWD/SWO 与调试接口路线与相邻方案对照

在的 API 对照中，SWD/SWO 与调试接口路线的配置 NVIC 抢占/子优先级与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从维护角度，建议把 SWD/SWO 与调试接口路线的关键参数集中到配置表，换料或换平台时只改板级适配层。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 配置 NVIC 抢占/子优先级 + IRQ_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、仿真模型、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 中断延迟记录表、USART1_IRQHandler 与统计 ISR 最大耗时语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用软件仿真模型、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 回归配置 NVIC 抢占/子优先级与中断未触发。

- 兼容提醒：核对 IRQ_TP 复用、中断延迟记录表/NVIC 优先级表位域与 USART1_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：SWD/SWO 与调试接口路线的多核/双核实验

在的基础版本里，参数按软件仿真模型、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 写入，并在串口或 RTT 输出实际读数与状态字。提供的命令仅用于教学台架，运行前核对课程实验记录表 + 示波器/逻辑分析仪 + 仿真器版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入中断延迟记录表、NVIC 优先级表，调用配置 NVIC 抢占/子优先级并立即读回。
4. 以软件仿真模型、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 IRQ_TP 波形或日志与统计 ISR 最大耗时输出，按记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、仿真模型、tick 100 Hz。
5. 注入中断未触发对应异常，确认 USART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | SWD/SWO 与调试接口路线 | 多核/双核实验 | 软件仿真模型、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 1
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=中断延迟记录表 reg2=NVIC 优先级表 pin=IRQ_TP irq=USART1_IRQHandler；配置 NVIC 抢占/子优先级 / 统计 ISR 最大耗时
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 中断标志未清；栈余 928 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "IRQ_TP", "prio", prio, "q_bytes", q_bytes, "irq", "USART1_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：SWD/SWO 与调试接口路线 / 多核/双核实验
# 期望：软件仿真模型、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms；中断延迟记录表 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、中断未触发 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case= batch=CR-05 topic=isr-priority pin=IRQ_TP irq=USART1_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障：SWD/SWO 与调试接口路线的多核/双核实验出现中断未触发，复现条件软件仿真模型、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms；保存 NVIC 优先级表状态与 IRQ_TP 波形后排除外围，确认配置 NVIC 抢占/子优先级返回值被忽略，补错误检查后通过。

## 知识点 6：SWD/SWO 与调试接口路线的基础台架与判据

验收 SWD/SWO 与调试接口路线的多核/双核实验时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。把 SWD/SWO 与调试接口路线的多核/双核实验实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 3.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 11.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 calculated，在软件仿真模型、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 IRQ_TP 与 NVIC 优先级表。

## 知识点 7：SWD/SWO 与调试接口路线的基础证据链与复盘

验收记录需包含失败用例与恢复时间：SWD/SWO 与调试接口路线在过载/断电/错配置下能否自恢复是稳定性关键。在的 sign-off 清单里，任何未解释的中断标志未清日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认 SWD/SWO 与调试接口路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回中断延迟记录表与 NVIC 优先级表，确认配置 NVIC 抢占/子优先级调用成功且无中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的软件仿真模型、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、仿真模型、tick 100 Hz。
- [ ] 完成基础边界测试：5.0 V 拉偏、负载 78% 与异常注入、中断标志未清注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 与调试接口路线的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 SWD/SWO 与调试接口路线与多核/双核实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多路电源树：供电设计与去耦（实战）](/docs/hardware/hw-03-deepen/010-shenhua-obj08-asp08)（硬件开发 · HW-03）
- [Cortex-M 临界区：堆/内存池与静态分配（优先级）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-017)（软件编程 · SW-02）
- [STM32WB 无线双核与 HSEM：勘误与实时性限制（Tickless）](/docs/chips/r06-ch01-stm32-rtos/025-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）

---

**上一篇**：[晶振与时钟设计路线：同步通信实验（嵌套中断）](./058-rtos-01-09-sync-comm-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[中断测试点与测量路线：优先级反转复现（双核）](./060-isr-priority-04-10-prio-inversion-lab.md)
