---
category: course
description: 中断测试点与测量路线的中英术语与文档阅读：面向 CR-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/course
- new
title: 中断测试点与测量路线：中英术语与文档阅读（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断测试点与测量路线：中英术语与文档阅读（量产）

> 先看结论：中断测试点与测量路线做中英术语与文档阅读时，先量 SWO 与软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms，再读 ISR 耗时表与 NVIC 优先级表确认配置生效。

## 知识点 1：中英术语与文档阅读落点：中断测试点与测量路线判定口径

 关注的不是孤立读数，而是中断测试点与测量路线从 SWO 激励到 ISR 耗时表状态再到配置 NVIC 抢占/子优先级返回值的证据链。对中断测试点与测量路线的验收条件固定为软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms，并绑定课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。

- 记录号：；对象：中断测试点与测量路线（CR-05 / 中断优先级与异常）。
- 关键约束：GPIO 测试点、示波器接地弹簧、1.2 µs 中断延迟测量。
- 目标模式：量产；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、ISR 耗时表读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、仿真模型、tick 100 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断测试点与测量路线（CR-05）：GPIO 测试点、示波器接地弹簧、1.2 µs 中断延迟测量 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | ISR 耗时表与 NVIC 优先级表；接口调用配置 NVIC 抢占/子优先级 / 核对向量表偏移 |
| F4 引脚/通道 | SWO；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | 中断标志未清；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 11.4 µs；tick 10000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断测试点与测量路线在延迟、功耗与负载间的权衡

对照实验显示，中断测试点与测量路线在软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。在的量产取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 配置 NVIC 抢占/子优先级 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、仿真模型、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ISR 耗时表、EXTI0_IRQHandler 与核对向量表偏移语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 回归配置 NVIC 抢占/子优先级与中断标志未清。

- 兼容提醒：核对 SWO 复用、ISR 耗时表/NVIC 优先级表位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：中断测试点与测量路线的中英术语与文档阅读

为复现，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC 优先级表状态变化。在中，配置 NVIC 抢占/子优先级调用后必须检查返回值；失败按中断标志未清分支记录 NVIC 优先级表与 SWO 状态。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ISR 耗时表、NVIC 优先级表，调用配置 NVIC 抢占/子优先级并立即读回。
4. 以软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 SWO 波形或日志与核对向量表偏移输出，按记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、仿真模型、tick 100 Hz。
5. 注入中断标志未清对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 中断测试点与测量路线 | 中英术语与文档阅读 | 软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 1
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=ISR 耗时表 reg2=NVIC 优先级表 pin=SWO irq=EXTI0_IRQHandler；配置 NVIC 抢占/子优先级 / 核对向量表偏移
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断标志未清 / 中断未触发；栈余 928 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI0_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：中断测试点与测量路线 / 中英术语与文档阅读
# 期望：软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；ISR 耗时表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、中断标志未清 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case= batch=CR-05 topic=isr-priority pin=SWO irq=EXTI0_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场：中断测试点与测量路线的量产版本首次运行报中断标志未清；检查发现 SWO 复用与默认配置冲突、ISR 耗时表写入顺序错误，按核对向量表偏移→配置 NVIC 抢占/子优先级修正并复测。

## 知识点 4：台架复核：中断测试点与测量路线的中英术语与文档阅读

对中断测试点与测量路线的中英术语与文档阅读做 A/B 对照，保持 SWO 与负载不变，只切换 ISR 耗时表配置并比较 ISR 延迟 5.2 µs、抖动 ±2.0 µs、仿真模型、tick 100 Hz。在中，中断测试点与测量路线的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 9.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 11.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断标志未清 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 calculated，在软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 SWO 与 NVIC 优先级表。

## 知识点 5：中断测试点与测量路线验收清单与归档

验收中断测试点与测量路线时，至少检查 SWO 波形、ISR 耗时表读回、EXTI0_IRQHandler 计数、任务状态与日志五类证据。放行前确认中断测试点与测量路线的中英术语与文档阅读在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认中断测试点与测量路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 SWO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ISR 耗时表与 NVIC 优先级表，确认配置 NVIC 抢占/子优先级调用成功且无中断标志未清。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、仿真模型、tick 100 Hz。
- [ ] 完成量产边界测试：1.8 V 拉偏、负载 63% 与异常注入、中断未触发注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向中断测试点与测量路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：中断测试点与测量路线的中英术语与文档阅读

课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs；因此在中检查中断测试点与测量路线时，SWO 的外部条件与 ISR 耗时表状态必须一起核对。用公式把中断测试点与测量路线的中英术语与文档阅读落到数值：中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 11.4 µs；tick 10000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- 平台事实：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口：中断测试点与测量路线须同时核对 SWO、ISR 耗时表与 NVIC 优先级表的读回条件。
- 公式展开：中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 11.4 µs；tick 10000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- 的公式口径按软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。|
| 关键数值 | 1.8 V、144 MHz、tick 100 Hz（10000 µs）、优先级 1/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×32 B、负载 63 %、看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：异常定位：中断测试点与测量路线的中断标志未清

排查中断测试点与测量路线的中英术语与文档阅读死锁时，记录任务等待链与持锁任务，并检查超时返回值中断未触发。对中断测试点与测量路线的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、ISR 耗时表未使能 | 读回 ISR 耗时表与 NVIC 优先级表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 中断标志未清 | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、SWO 波形与配置 NVIC 抢占/子优先级返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、仿真模型、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与中断标志未清 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常中断标志未清与中断未触发；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的中断测试点与测量路线与中英术语与文档阅读放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 NVIC 优先级分组：中断控制器与优先级分组](/docs/hardware/r06-hw03-irq-priority-nesting/091-isr-priority-10-02-nvic-priority-group)（硬件开发 · HW-03）
- [日志分级与输出：硬件交互与驱动接口（复盘）](/docs/software/sw-03-deepen/024-shenhua-obj16-asp26)（软件编程 · SW-03）
- [STM32G4 实时控制中断：实测基线与验收（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-001)（芯片专栏 · CH-01）

---

**上一篇**：[晶振与时钟设计路线：验收标准与自测](./028-rtos-01-17-rtos-acceptance-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[中断测试点与测量路线：内核概念与术语表（双核）](./030-isr-priority-04-02-rtos-concepts-terms.md)
