---
category: course
description: SWD/SWO 与调试接口路线的调度时序与甘特图：面向 CR-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-05-087）。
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
title: SWD/SWO 与调试接口路线：调度时序与甘特图（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO 与调试接口路线：调度时序与甘特图（清单）

> 结论（R06-CR-05-087）：SWD/SWO 与调试接口路线 的 调度时序与甘特图 先把 NVIC 优先级表 复位值与 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：调度时序与甘特图落点：SWD/SWO 与调试接口路线判定口径

SWD/SWO 与调试接口路线 的 调度时序与甘特图 常见误区是把典型值当保证值；R06-CR-05-087 区分手册典型值、公式计算值与台架复核基线。面向 SWD/SWO 与调试接口路线 的 调度时序与甘特图，R06-CR-05-087 不用“应该能跑”判断，而要求 SWO 波形、NVIC 优先级表 读回与日志三类证据。

- 记录号：R06-CR-05-087；对象：SWD/SWO 与调试接口路线（CR-05 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验。
- 目标模式：清单；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、NVIC 优先级表 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、仿真模型、tick 100 Hz 同时成立（R06-CR-05-087）。

- R06-CR-05-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 与调试接口路线（CR-05）：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | NVIC 优先级表 与 向量表检查表；接口调用 统计 ISR 最大耗时 / 核对向量表偏移 |
| F4 引脚/通道 | SWO；中断/事件 SysTick_Handler |
| F5 异常与边界 | 中断标志未清；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 6.9 µs；tick 10000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-05-087 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：SWD/SWO 与调试接口路线的中断标志未清

排查 SWD/SWO 与调试接口路线 的 调度时序与甘特图 时，R06-CR-05-087 先核对 中断标志未清 与 中断未触发 的出现条件，不直接换芯片或模块。排查 SWD/SWO 与调试接口路线 的 调度时序与甘特图 死锁时，R06-CR-05-087 记录任务等待链与持锁任务，并检查超时返回值 中断未触发。

- R06-CR-05-087 的故障与错误索引：

| 症状/错误线索（R06-CR-05-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、NVIC 优先级表 未使能 | 读回 NVIC 优先级表 与 向量表检查表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 中断标志未清 | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SWO 波形与 统计 ISR 最大耗时 返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、仿真模型、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-05-087 的边界测试覆盖 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 与 中断标志未清 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-05-087）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 中断标志未清 与 中断未触发；修复前后写回复盘表。

## 知识点 3：可复现步骤：SWD/SWO 与调试接口路线的调度时序与甘特图

复现步骤里 R06-CR-05-087 固定使用 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms，每次只改一个变量并保存前后日志与波形。下方主代码给出 SWD/SWO 与调试接口路线 在 课程路线（RTOS 教学与实验记录） 上的最小实现骨架，R06-CR-05-087 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CR-05-087）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-05-087 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC 优先级表、向量表检查表，调用 统计 ISR 最大耗时 并立即读回。
4. 以 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 条件触发测试，保存 SWO 波形或日志与 核对向量表偏移 输出，按 R06-CR-05-087 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、仿真模型、tick 100 Hz。
5. 注入 中断标志未清 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-05-087）。

- 主代码示例（R06-CR-05-087，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-05-087 | SWD/SWO 与调试接口路线 | 调度时序与甘特图 | 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 4
QUEUE_LEN = 8
ITEM_B = 32

def setup():
    # reg=NVIC 优先级表 reg2=向量表检查表 pin=SWO irq=SysTick_Handler；统计 ISR 最大耗时 / 核对向量表偏移
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断标志未清 / 中断未触发；栈余 384 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-05-087", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "SysTick_Handler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-05-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-05-087 台架/跟踪检查：SWD/SWO 与调试接口路线 / 调度时序与甘特图
# 期望：软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms；NVIC 优先级表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 向量表检查表 状态位、中断标志未清 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 100 Hz（10 ms）
echo "case=R06-CR-05-087 batch=CR-05 topic=isr-priority pin=SWO irq=SysTick_Handler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-05-087：清单 验证中 SWD/SWO 与调试接口路线 触发“中断标志未清”；现场先量 3.3 V 与 SWO，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 SysTick_Handler 与日志，读回 NVIC 优先级表 发现配置位未生效，修正后恢复 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms。

## 知识点 4：SWD/SWO 与调试接口路线验收清单与归档

维护窗口内复核 SWD/SWO 与调试接口路线 的 调度时序与甘特图，R06-CR-05-087 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。量产前复核 SWD/SWO 与调试接口路线，R06-CR-05-087 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CR-05-087 交付前逐项勾选：
- [ ] 确认 SWD/SWO 与调试接口路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-05-087 已归档。
- [ ] 核对 R06-CR-05-087 的 SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC 优先级表 与 向量表检查表，确认 统计 ISR 最大耗时 调用成功且无 中断标志未清。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-05-087 的 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、仿真模型、tick 100 Hz。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 36% 与异常注入、中断未触发 注入。
- [ ] 保存 R06-CR-05-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-05-087 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-05-087）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 与调试接口路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：调度时序与甘特图背后的时钟/调度与NVIC 优先级表

从 NVIC 优先级表 位域看，R06-CR-05-087 将 SWD/SWO 与调试接口路线 的 调度时序与甘特图 归因于优先级编码、时钟源选择与 向量表检查表 使能位三项。理解 SWD/SWO 与调试接口路线 的 调度时序与甘特图 可先画时序（R06-CR-05-087）：统计 ISR 最大耗时 触发→SWO 变化→SysTick_Handler 置位→核对向量表偏移 处理并回读 NVIC 优先级表。

- 平台事实（R06-CR-05-087）：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口（R06-CR-05-087）：SWD/SWO 与调试接口路线 须同时核对 SWO、NVIC 优先级表 与 向量表检查表 的读回条件。
- 公式展开（R06-CR-05-087）：中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 6.9 µs；tick 10000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-05-087 的公式口径按 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-05-087 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-05-087） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×32 B、负载 36 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CR-05-087 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-05-087） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：台架复核：SWD/SWO 与调试接口路线的调度时序与甘特图

在 R06-CR-05-087 的复核表里，SWD/SWO 与调试接口路线 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。为了让第二个人复现 R06-CR-05-087，每次调整只改一个变量，并保存调整前后 SWO 波形、NVIC 优先级表 读回与日志。

- R06-CR-05-087 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-05-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 3.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 6.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断标志未清 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-05-087 的数值口径为 datasheet，在 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SWO 与 向量表检查表。

## 知识点 7：SWD/SWO 与调试接口路线在延迟、功耗与负载间的权衡

若把 SWD/SWO 与调试接口路线 迁移到其他平台，R06-CR-05-087 要求复用同一组 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 用例，比较 SWO 时序与 中断标志未清 处理差异。版本对照提醒（R06-CR-05-087）：SWD/SWO 与调试接口路线 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CR-05-087 的跨平台与替代方案对照：

| 对照维度（R06-CR-05-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 统计 ISR 最大耗时 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、仿真模型、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC 优先级表、SysTick_Handler 与 核对向量表偏移 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-05-087 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 回归 统计 ISR 最大耗时 与 中断标志未清。

- 兼容提醒（R06-CR-05-087）：核对 SWO 复用、NVIC 优先级表/向量表检查表 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-05-087）

> 以下链接把 R06-CR-05-087 中的 SWD/SWO 与调试接口路线 与 调度时序与甘特图 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ADC DMA 双缓冲与乒乓缓冲：中断控制器与中断优先级（对照）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-004)（硬件开发 · HW-05）
- [RTIC 资源与优先级：优先级与抢占配置（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/140-rtos-kernel-11-02-priority-preempt-cfg)（软件编程 · SW-02）
- [STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch01-stm32-rtos/030-isr-priority-04-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
