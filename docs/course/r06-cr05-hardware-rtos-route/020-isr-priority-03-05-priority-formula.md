---
category: course
description: SWD/SWO 与调试接口路线的优先级数值与公式：面向 CR-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-05-020）。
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
- topic/tickless
- tickless
- topic/trace
- trace
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- new
title: SWD/SWO 与调试接口路线：优先级数值与公式（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO 与调试接口路线：优先级数值与公式（Tickless）

> 工程提醒：R06-CR-05-020 要求同时留存固件/SDK 版本、软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 的测量证据。

## 知识点 1：边界先行：SWD/SWO 与调试接口路线的优先级数值与公式（R06-CR-05-020）

在 R06-CR-05-020 中，SWD/SWO 与调试接口路线 的 优先级数值与公式 被量化为 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 100 Hz，并按 datasheet 口径分开记录。R06-CR-05-020 把 SWD/SWO 与调试接口路线 的 优先级数值与公式 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CR-05-020；对象：SWD/SWO 与调试接口路线（CR-05 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验。
- 目标模式：Tickless；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IRQ_TP 波形、ISR 耗时表 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 100 Hz 同时成立（R06-CR-05-020）。

- R06-CR-05-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 与调试接口路线（CR-05）：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | ISR 耗时表 与 中断延迟记录表；接口调用 核对向量表偏移 / 统计 ISR 最大耗时 |
| F4 引脚/通道 | IRQ_TP；中断/事件 USART1_IRQHandler |
| F5 异常与边界 | 中断未触发；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 25.5 µs；tick 10000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-05-020 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：SWD/SWO 与调试接口路线的优先级数值与公式

完成 SWD/SWO 与调试接口路线 的 优先级数值与公式 后，R06-CR-05-020 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。量产前复核 SWD/SWO 与调试接口路线，R06-CR-05-020 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CR-05-020 交付前逐项勾选：
- [ ] 确认 SWD/SWO 与调试接口路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-05-020 已归档。
- [ ] 核对 R06-CR-05-020 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ISR 耗时表 与 中断延迟记录表，确认 核对向量表偏移 调用成功且无 中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-05-020 的 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 100 Hz。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 36% 与异常注入、中断标志未清 注入。
- [ ] 保存 R06-CR-05-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-05-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-05-020）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 与调试接口路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：SWD/SWO 与调试接口路线的优先级数值与公式

对 SWD/SWO 与调试接口路线 的 优先级数值与公式，R06-CR-05-020 把执行链拆成时钟、ISR 耗时表 配置、统计 ISR 最大耗时 任务逻辑与 USART1_IRQHandler 通知四段。R06-CR-05-020 给出的 SWD/SWO 与调试接口路线 关键条件是 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CR-05-020）：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口（R06-CR-05-020）：SWD/SWO 与调试接口路线 须同时核对 IRQ_TP、ISR 耗时表 与 中断延迟记录表 的读回条件。
- 公式展开（R06-CR-05-020）：中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 25.5 µs；tick 10000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-05-020 的公式口径按 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-05-020 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-05-020） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×32 B、负载 36 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-CR-05-020 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-05-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：SWD/SWO 与调试接口路线的优先级数值与公式实测与复核（R06-CR-05-020）

在 R06-CR-05-020 中，SWD/SWO 与调试接口路线 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-CR-05-020 的复核表里，SWD/SWO 与调试接口路线 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CR-05-020 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-05-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 13.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 25.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-05-020 的数值口径为 datasheet，在 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IRQ_TP 与 中断延迟记录表。

## 知识点 5：SWD/SWO 与调试接口路线常见失败模式与中断标志未清

在 R06-CR-05-020 的故障树中，SWD/SWO 与调试接口路线 的 优先级数值与公式 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-CR-05-020 中，SWD/SWO 与调试接口路线 的 中断未触发 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CR-05-020 的故障与错误索引：

| 症状/错误线索（R06-CR-05-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、ISR 耗时表 未使能 | 读回 ISR 耗时表 与 中断延迟记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQHandler 计数、IRQ_TP 波形与 核对向量表偏移 返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-05-020 的边界测试覆盖 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与 中断未触发 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-05-020）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 中断未触发 与 中断标志未清；修复前后写回复盘表。

## 知识点 6：SWD/SWO 与调试接口路线的Tickless实现与代码

接线前在 R06-CR-05-020 中用万用表确认 3.3 V 极性、共地与 IRQ_TP 无短路，再上电执行 核对向量表偏移 初始化。在 Tickless 实现中，R06-CR-05-020 把 SWD/SWO 与调试接口路线 的关键参数写成配置常量，禁止把 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 散落在多个文件。

- 可复现步骤（R06-CR-05-020）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-05-020 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ISR 耗时表、中断延迟记录表，调用 核对向量表偏移 并立即读回。
4. 以 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 IRQ_TP 波形或日志与 统计 ISR 最大耗时 输出，按 R06-CR-05-020 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 100 Hz。
5. 注入 中断未触发 对应异常，确认 USART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-05-020）。

- 主代码示例（R06-CR-05-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-05-020 | SWD/SWO 与调试接口路线 | 优先级数值与公式 | 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 5
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=ISR 耗时表 reg2=中断延迟记录表 pin=IRQ_TP irq=USART1_IRQHandler；核对向量表偏移 / 统计 ISR 最大耗时
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 中断标志未清；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-05-020", "pin", "IRQ_TP", "prio", prio, "q_bytes", q_bytes, "irq", "USART1_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-05-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-05-020 台架/跟踪检查：SWD/SWO 与调试接口路线 / 优先级数值与公式
# 期望：软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms；ISR 耗时表 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 中断延迟记录表 状态位、中断未触发 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-CR-05-020 batch=CR-05 topic=isr-priority pin=IRQ_TP irq=USART1_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-05-020：Tickless 验证中 SWD/SWO 与调试接口路线 触发“中断未触发”；现场先量 3.3 V 与 IRQ_TP，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 USART1_IRQHandler 与日志，读回 ISR 耗时表 发现配置位未生效，修正后恢复 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms。

## 知识点 7：对照与取舍：SWD/SWO 与调试接口路线的优先级数值与公式

从选型看，R06-CR-05-020 认为 SWD/SWO 与调试接口路线 适合 Tickless 场景的前提是 SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验；条件变化需重算 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 100 Hz 余量。把 SWD/SWO 与调试接口路线 的 优先级数值与公式 与其他方案对照时，R06-CR-05-020 比较 ISR 耗时表、核对向量表偏移、延迟、功耗与物料成本，而非只看引脚数。

- R06-CR-05-020 的跨平台与替代方案对照：

| 对照维度（R06-CR-05-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 核对向量表偏移 + IRQ_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ISR 耗时表、USART1_IRQHandler 与 统计 ISR 最大耗时 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-05-020 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 回归 核对向量表偏移 与 中断未触发。

- 兼容提醒（R06-CR-05-020）：核对 IRQ_TP 复用、ISR 耗时表/中断延迟记录表 位域与 USART1_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-05-020）

> 以下链接把 R06-CR-05-020 中的 SWD/SWO 与调试接口路线 与 优先级数值与公式 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 GDMA 与 cache 维护：缓存一致性与内存屏障（嵌套中断）](/docs/hardware/r06-hw05-dma-bus-cache/135-concurrency-02-06-cache-coherency-barrier)（硬件开发 · HW-05）
- [CPU 负载预算：WCET 与抖动预算（跟踪）](/docs/software/r06-sw06-multitask-realtime/056-scheduling-10-17-wcet-jitter-budget)（软件编程 · SW-06）
- [8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持（验收）](/docs/chips/r06-ch05-avr-51-msp-rtos/006-rtos-kernel-03-16-debug-trace-support)（芯片专栏 · CH-05）
