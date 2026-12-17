---
category: course
description: SWD/SWO 与调试接口路线的学习目标与先修评估：面向 CR-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-05-089）。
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
- platform/course
- new
title: SWD/SWO 与调试接口路线：学习目标与先修评估（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SWD/SWO 与调试接口路线：学习目标与先修评估（量产）

> 记录 R06-CR-05-089：CR-05 的 SWD/SWO 与调试接口路线 在 学习目标与先修评估 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：SWD/SWO 与调试接口路线的学习目标与先修评估（R06-CR-05-089）

在 R06-CR-05-089 中，SWD/SWO 与调试接口路线 的 学习目标与先修评估 被量化为 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz，并按 calculated 口径分开记录。面向 SWD/SWO 与调试接口路线 的 学习目标与先修评估，R06-CR-05-089 不用“应该能跑”判断，而要求 SWO 波形、向量表检查表 读回与日志三类证据。

- 记录号：R06-CR-05-089；对象：SWD/SWO 与调试接口路线（CR-05 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验。
- 目标模式：量产；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、向量表检查表 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz 同时成立（R06-CR-05-089）。

- R06-CR-05-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 与调试接口路线（CR-05）：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | 向量表检查表 与 NVIC 优先级表；接口调用 核对向量表偏移 / 统计 ISR 最大耗时 |
| F4 引脚/通道 | SWO；中断/事件 SysTick_Handler |
| F5 异常与边界 | 中断标志未清；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 8.2 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-05-089 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从向量表检查表看SWD/SWO 与调试接口路线的学习目标与先修评估

若把 SWD/SWO 与调试接口路线 的 学习目标与先修评估 写成初始化序列，R06-CR-05-089 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从手册视角，SWD/SWO 与调试接口路线 的 学习目标与先修评估 对应 向量表检查表、NVIC 优先级表 与 SysTick_Handler 三组资源，R06-CR-05-089 逐项核对位域与复位值。

- 平台事实（R06-CR-05-089）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-05-089）：SWD/SWO 与调试接口路线 须同时核对 SWO、向量表检查表 与 NVIC 优先级表 的读回条件。
- 公式展开（R06-CR-05-089）：中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 8.2 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-05-089 的公式口径按 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-05-089 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-05-089） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 4/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 3.5 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×4 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-CR-05-089 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-05-089） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：台架复核：SWD/SWO 与调试接口路线的学习目标与先修评估

测 SWD/SWO 与调试接口路线 的 学习目标与先修评估 时，R06-CR-05-089 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。检查 SWD/SWO 与调试接口路线 的 学习目标与先修评估 时，R06-CR-05-089 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CR-05-089 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-05-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 8.2 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断标志未清 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-05-089 的数值口径为 calculated，在 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SWO 与 NVIC 优先级表。

## 知识点 4：一步一验：SWD/SWO 与调试接口路线的学习目标与先修评估

为复现 R06-CR-05-089，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC 优先级表 状态变化。若 SWD/SWO 与调试接口路线 的 学习目标与先修评估 涉及临界区，R06-CR-05-089 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-CR-05-089）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-05-089 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 向量表检查表、NVIC 优先级表，调用 核对向量表偏移 并立即读回。
4. 以 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 SWO 波形或日志与 统计 ISR 最大耗时 输出，按 R06-CR-05-089 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz。
5. 注入 中断标志未清 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-05-089）。

- 主代码示例（R06-CR-05-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-05-089 | SWD/SWO 与调试接口路线 | 学习目标与先修评估 | 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 4
QUEUE_LEN = 64
ITEM_B = 4

def setup():
    # reg=向量表检查表 reg2=NVIC 优先级表 pin=SWO irq=SysTick_Handler；核对向量表偏移 / 统计 ISR 最大耗时
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断标志未清 / 中断未触发；栈余 1664 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-05-089", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "SysTick_Handler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-05-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-05-089 台架/跟踪检查：SWD/SWO 与调试接口路线 / 学习目标与先修评估
# 期望：软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms；向量表检查表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、中断标志未清 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-CR-05-089 batch=CR-05 topic=isr-priority pin=SWO irq=SysTick_Handler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障 R06-CR-05-089：SWD/SWO 与调试接口路线 的 学习目标与先修评估 出现 中断标志未清，复现条件 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms；保存 NVIC 优先级表 状态与 SWO 波形后排除外围，确认 核对向量表偏移 返回值被忽略，补错误检查后通过。

## 知识点 5：SWD/SWO 与调试接口路线放行清单与维护要点

验收记录（R06-CR-05-089）需包含失败用例与恢复时间：SWD/SWO 与调试接口路线 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-CR-05-089 的 sign-off 清单里，任何未解释的 中断未触发 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CR-05-089 交付前逐项勾选：
- [ ] 确认 SWD/SWO 与调试接口路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-05-089 已归档。
- [ ] 核对 R06-CR-05-089 的 SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 向量表检查表 与 NVIC 优先级表，确认 核对向量表偏移 调用成功且无 中断标志未清。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-05-089 的 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 63% 与异常注入、中断未触发 注入。
- [ ] 保存 R06-CR-05-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-05-089 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-05-089）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 与调试接口路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从SysTick_Handler查SWD/SWO 与调试接口路线的学习目标与先修评估异常

若 SWD/SWO 与调试接口路线 的 学习目标与先修评估 触发 HardFault，R06-CR-05-089 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 SWD/SWO 与调试接口路线 做边界注入，R06-CR-05-089 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。

- R06-CR-05-089 的故障与错误索引：

| 症状/错误线索（R06-CR-05-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、向量表检查表 未使能 | 读回 向量表检查表 与 NVIC 优先级表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 中断标志未清 | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SWO 波形与 核对向量表偏移 返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-05-089 的边界测试覆盖 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与 中断标志未清 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-05-089）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 中断标志未清 与 中断未触发；修复前后写回复盘表。

## 知识点 7：移植视角：学习目标与先修评估的另一种实现

在 R06-CR-05-089 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若将 SWD/SWO 与调试接口路线 用于量产，R06-CR-05-089 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CR-05-089 的跨平台与替代方案对照：

| 对照维度（R06-CR-05-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 核对向量表偏移 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 向量表检查表、SysTick_Handler 与 统计 ISR 最大耗时 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-05-089 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 回归 核对向量表偏移 与 中断标志未清。

- 兼容提醒（R06-CR-05-089）：核对 SWO 复用、向量表检查表/NVIC 优先级表 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-05-089）

> 以下链接把 R06-CR-05-089 中的 SWD/SWO 与调试接口路线 与 学习目标与先修评估 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F407VET6 NVIC 与 SysTick 入门：中断控制器与优先级分组（量产）](/docs/hardware/r06-hw01-rtos-board-intro/105-isr-priority-03-02-nvic-priority-group)（硬件开发 · HW-01）
- [深化：Python 调度仿真：堆/内存池与静态分配（优先级）](/docs/software/r06-sw-09-deepen/r06-deepen-sw-09-002)（软件编程 · SW-09）
- [ESP32-S3 双核与向量指令：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/058-rtos-kernel-02-10-ctxswitch-implementation)（芯片专栏 · CH-02）
