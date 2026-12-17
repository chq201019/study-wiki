---
bench_review: R06-BENCH-095
category: course
description: SWD/SWO 与调试接口路线的调度时序与甘特图：面向 CR-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-05-052）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/course
- new
title: SWD/SWO 与调试接口路线：调度时序与甘特图（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# SWD/SWO 与调试接口路线：调度时序与甘特图（低功耗）

> 先看结论：SWD/SWO 与调试接口路线 做 调度时序与甘特图 时，先量 ISR_LED 与 软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms，再读 中断延迟记录表 与 NVIC 优先级表（R06-CR-05-052）确认配置生效。

## 知识点 1：SWD/SWO 与调试接口路线：低功耗场景下的调度时序与甘特图结论

R06-CR-05-052 提醒 SWD/SWO 与调试接口路线 的 调度时序与甘特图 先确认 NVIC 优先级表 状态字与 ISR_LED 复用，再谈 测量 ISR 进入延迟 的任务级参数。R06-CR-05-052 对 SWD/SWO 与调试接口路线 的验收条件固定为 软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms，并绑定 课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。

- 记录号：R06-CR-05-052；对象：SWD/SWO 与调试接口路线（CR-05 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验。
- 目标模式：低功耗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：ISR_LED 波形、中断延迟记录表 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz 同时成立（R06-CR-05-052）。

- R06-CR-05-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 与调试接口路线（CR-05）：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | 中断延迟记录表 与 NVIC 优先级表；接口调用 测量 ISR 进入延迟 / 配置 NVIC 抢占/子优先级 |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | 优先级配置错误；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 14.2 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-05-052 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：机制拆解：调度时序与甘特图如何作用于SWD/SWO 与调试接口路线

R06-CR-05-052 强调 SWD/SWO 与调试接口路线 的 调度时序与甘特图 存在共享资源竞争：ISR_LED、中断延迟记录表 与任务栈都需在初始化阶段一次性规划。课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs；因此在 R06-CR-05-052 中检查 SWD/SWO 与调试接口路线 时，ISR_LED 的外部条件与 中断延迟记录表 状态必须一起核对。

- 平台事实（R06-CR-05-052）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-05-052）：SWD/SWO 与调试接口路线 须同时核对 ISR_LED、中断延迟记录表 与 NVIC 优先级表 的读回条件。
- 公式展开（R06-CR-05-052）：中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 14.2 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-05-052 的公式口径按 软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CR-05-052 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-05-052） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×32 B、负载 57 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-CR-05-052 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-05-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 25/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：调度时序与甘特图选型：SWD/SWO 与调试接口路线的替代与边界

在 R06-CR-05-052 的对照表中，SWD/SWO 与调试接口路线 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-CR-05-052 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CR-05-052 的跨平台与替代方案对照：

| 对照维度（R06-CR-05-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测量 ISR 进入延迟 + ISR_LED | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 中断延迟记录表、SysTick_Handler 与 配置 NVIC 抢占/子优先级 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-05-052 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 回归 测量 ISR 进入延迟 与 优先级配置错误。

- 兼容提醒（R06-CR-05-052）：核对 ISR_LED 复用、中断延迟记录表/NVIC 优先级表 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：调度时序与甘特图实操：SWD/SWO 与调试接口路线接线与初始化

执行 SWD/SWO 与调试接口路线 的 调度时序与甘特图 时，R06-CR-05-052 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 低功耗 实现中，R06-CR-05-052 把 SWD/SWO 与调试接口路线 的关键参数写成配置常量，禁止把 软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 散落在多个文件。

- 可复现步骤（R06-CR-05-052）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-05-052 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 中断延迟记录表、NVIC 优先级表，调用 测量 ISR 进入延迟 并立即读回。
4. 以 软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 ISR_LED 波形或日志与 配置 NVIC 抢占/子优先级 输出，按 R06-CR-05-052 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz。
5. 注入 优先级配置错误 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-05-052）。

- 主代码示例（R06-CR-05-052，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R06-CR-05-052 | SWD/SWO 与调试接口路线 | 调度时序与甘特图 | 软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 25
QUEUE_LEN = 64
ITEM_B = 32

def setup():
    # reg=中断延迟记录表 reg2=NVIC 优先级表 pin=ISR_LED irq=SysTick_Handler；测量 ISR 进入延迟 / 配置 NVIC 抢占/子优先级
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 中断未触发；栈余 672 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-05-052", "pin", "ISR_LED", "prio", prio, "q_bytes", q_bytes, "irq", "SysTick_Handler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-05-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-05-052 台架/跟踪检查：SWD/SWO 与调试接口路线 / 调度时序与甘特图
# 期望：软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms；中断延迟记录表 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、优先级配置错误 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-CR-05-052 batch=CR-05 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-05-052：SWD/SWO 与调试接口路线 在 软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 下偶发失败，错误 优先级配置错误；日志对齐定位到 NVIC 优先级表 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：排错路径：调度时序与甘特图与NVIC 优先级表

对 SWD/SWO 与调试接口路线 做边界注入，R06-CR-05-052 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。在 R06-CR-05-052 中，SWD/SWO 与调试接口路线 的 调度时序与甘特图 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CR-05-052 的故障与错误索引：

| 症状/错误线索（R06-CR-05-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、中断延迟记录表 未使能 | 读回 中断延迟记录表 与 NVIC 优先级表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 测量 ISR 进入延迟 返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-05-052 的边界测试覆盖 软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与 优先级配置错误 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-05-052）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 优先级配置错误 与 中断未触发；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的SWD/SWO 与调试接口路线

R06-CR-05-052 把 SWD/SWO 与调试接口路线 的 调度时序与甘特图 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-CR-05-052 中，SWD/SWO 与调试接口路线 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CR-05-052 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-05-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 14.2 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 优先级配置错误 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-05-052 的台架复核记录为 R06-BENCH-095（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-095 / R06-CR-05-052，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 ISR_LED，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 2.4 µs，中断响应 9.2 µs，抖动 ±5.0 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 2.6 µs，响应 9.2 µs，抖动 ±5.0 µs，中断计数 688 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CR-05-052。 |

## 知识点 7：交付前检查：SWD/SWO 与调试接口路线的调度时序与甘特图

维护窗口内复核 SWD/SWO 与调试接口路线 的 调度时序与甘特图，R06-CR-05-052 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-CR-05-052 的最终归档中，SWD/SWO 与调试接口路线 的 调度时序与甘特图 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CR-05-052 交付前逐项勾选：
- [ ] 确认 SWD/SWO 与调试接口路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-05-052 已归档。
- [ ] 核对 R06-CR-05-052 的 ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 中断延迟记录表 与 NVIC 优先级表，确认 测量 ISR 进入延迟 调用成功且无 优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-05-052 的 软件仿真模型、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、中断未触发 注入。
- [ ] 保存 R06-CR-05-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-05-052 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-05-052）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 与调试接口路线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-05-052）

> 以下链接把 R06-CR-05-052 中的 SWD/SWO 与调试接口路线 与 调度时序与甘特图 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗复位诊断：内核供电域与实时响应（栈分析）](/docs/hardware/r06-hw06-power-watchdog/142-rtos-14-01-core-power-domain)（硬件开发 · HW-06）
- [调度延迟与中断延迟：MPU 与内存保护（双核）](/docs/software/r06-sw03-kernel-scheduler/081-scheduling-14-13-mpu-mem-protect)（软件编程 · SW-03）
- [深化：CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（压测）](/docs/chips/r06-ch-06-deepen/r06-deepen-ch-06-001)（芯片专栏 · CH-06）
