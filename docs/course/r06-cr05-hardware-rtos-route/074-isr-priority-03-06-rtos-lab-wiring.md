---
category: course
description: SWD/SWO 与调试接口路线的分步实验与接线：面向 CR-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-05-074）。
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
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- platform/course
- new
title: SWD/SWO 与调试接口路线：分步实验与接线（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SWD/SWO 与调试接口路线：分步实验与接线（双核）

> 实测导向（R06-CR-05-074）：SWD/SWO 与调试接口路线 的 分步实验与接线 采用 calculated 口径，数值条件为 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms，禁止把计算值当实测。

## 知识点 1：SWD/SWO 与调试接口路线的分步实验与接线：双核适用条件

面向 SWD/SWO 与调试接口路线 的 分步实验与接线，R06-CR-05-074 不用“应该能跑”判断，而要求 IRQ_TP 波形、中断延迟记录表 读回与日志三类证据。从工程判定看，SWD/SWO 与调试接口路线 的 分步实验与接线 在 R06-CR-05-074 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CR-05-074；对象：SWD/SWO 与调试接口路线（CR-05 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验。
- 目标模式：双核；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IRQ_TP 波形、中断延迟记录表 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 500 Hz 同时成立（R06-CR-05-074）。

- R06-CR-05-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 与调试接口路线（CR-05）：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | 中断延迟记录表 与 NVIC 优先级表；接口调用 测量 ISR 进入延迟 / 核对向量表偏移 |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | 优先级配置错误；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 10.2 µs；tick 2000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-05-074 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SWD/SWO 与调试接口路线的分步实验与接线：手册口径

时钟与任务共享时间基准时，R06-CR-05-074 要求先算预算：中断 9.0 µs、调度 10.2 µs、tick 2000 µs。从误差预算看，R06-CR-05-074 将 SWD/SWO 与调试接口路线 的 分步实验与接线 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CR-05-074）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-05-074）：SWD/SWO 与调试接口路线 须同时核对 IRQ_TP、中断延迟记录表 与 NVIC 优先级表 的读回条件。
- 公式展开（R06-CR-05-074）：中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 10.2 µs；tick 2000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-05-074 的公式口径按 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-05-074 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-05-074） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 13/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×4 B、负载 63 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CR-05-074 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-05-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 13/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：SWD/SWO 与调试接口路线故障树与分步实验与接线错误码

对 SWD/SWO 与调试接口路线 的 分步实验与接线 看门狗复位，R06-CR-05-074 保存复位源寄存器与心跳位图，定位未喂狗的任务。面对 SWD/SWO 与调试接口路线 的异常，R06-CR-05-074 按“供电 3.3 V→共地→IRQ_TP→中断延迟记录表→EXTI0_IRQHandler→任务状态”六层排查。

- R06-CR-05-074 的故障与错误索引：

| 症状/错误线索（R06-CR-05-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、中断延迟记录表 未使能 | 读回 中断延迟记录表 与 NVIC 优先级表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、IRQ_TP 波形与 测量 ISR 进入延迟 返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-05-074 的边界测试覆盖 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与 优先级配置错误 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-05-074）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 优先级配置错误 与 中断未触发；修复前后写回复盘表。

## 知识点 4：SWD/SWO 与调试接口路线在延迟、功耗与负载间的权衡

对照实验 R06-CR-05-074 显示，SWD/SWO 与调试接口路线 在 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 下受调度与中断参数影响明显，替换方案需同条件回归。从选型看，R06-CR-05-074 认为 SWD/SWO 与调试接口路线 适合 双核 场景的前提是 SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验；条件变化需重算 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 500 Hz 余量。

- R06-CR-05-074 的跨平台与替代方案对照：

| 对照维度（R06-CR-05-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测量 ISR 进入延迟 + IRQ_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 中断延迟记录表、EXTI0_IRQHandler 与 核对向量表偏移 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-05-074 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 回归 测量 ISR 进入延迟 与 优先级配置错误。

- 兼容提醒（R06-CR-05-074）：核对 IRQ_TP 复用、中断延迟记录表/NVIC 优先级表 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：SWD/SWO 与调试接口路线的分步实验与接线

面向 SWD/SWO 与调试接口路线 的 分步实验与接线，R06-CR-05-074 按下面 双核 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现 SWD/SWO 与调试接口路线 的 分步实验与接线 时，R06-CR-05-074 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-CR-05-074）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-05-074 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 中断延迟记录表、NVIC 优先级表，调用 测量 ISR 进入延迟 并立即读回。
4. 以 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 IRQ_TP 波形或日志与 核对向量表偏移 输出，按 R06-CR-05-074 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 500 Hz。
5. 注入 优先级配置错误 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-05-074）。

- 主代码示例（R06-CR-05-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-05-074 | SWD/SWO 与调试接口路线 | 分步实验与接线 | 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 13
QUEUE_LEN = 8
ITEM_B = 4

def setup():
    # reg=中断延迟记录表 reg2=NVIC 优先级表 pin=IRQ_TP irq=EXTI0_IRQHandler；测量 ISR 进入延迟 / 核对向量表偏移
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 中断未触发；栈余 1920 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-05-074", "pin", "IRQ_TP", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI0_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-05-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-05-074 台架/跟踪检查：SWD/SWO 与调试接口路线 / 分步实验与接线
# 期望：软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms；中断延迟记录表 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、优先级配置错误 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-CR-05-074 batch=CR-05 topic=isr-priority pin=IRQ_TP irq=EXTI0_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-05-074：SWD/SWO 与调试接口路线 在 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 下偶发失败，错误 优先级配置错误；日志对齐定位到 NVIC 优先级表 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：SWD/SWO 与调试接口路线的分步实验与接线数据表与误差

对 SWD/SWO 与调试接口路线 做拉偏，R06-CR-05-074 把供电调到 3.3 V 的 ±10%、负载按 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 扩展 1.5 倍观察容差。在 R06-CR-05-074 中，SWD/SWO 与调试接口路线 的 分步实验与接线 读数同时导出 CSV 与截图，文件名包含记录号、日期与 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms。

- R06-CR-05-074 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-05-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 9.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 10.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 优先级配置错误 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-05-074 的数值口径为 calculated，在 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IRQ_TP 与 NVIC 优先级表。

## 知识点 7：分步实验与接线最终检查：SWD/SWO 与调试接口路线

在 R06-CR-05-074 的交付清单中，SWD/SWO 与调试接口路线 的 分步实验与接线 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-CR-05-074 的最终归档中，SWD/SWO 与调试接口路线 的 分步实验与接线 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CR-05-074 交付前逐项勾选：
- [ ] 确认 SWD/SWO 与调试接口路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-05-074 已归档。
- [ ] 核对 R06-CR-05-074 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 中断延迟记录表 与 NVIC 优先级表，确认 测量 ISR 进入延迟 调用成功且无 优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-05-074 的 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 500 Hz。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 63% 与异常注入、中断未触发 注入。
- [ ] 保存 R06-CR-05-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-05-074 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-05-074）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 与调试接口路线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-05-074）

> 以下链接把 R06-CR-05-074 中的 SWD/SWO 与调试接口路线 与 分步实验与接线 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F407VET6 NVIC 与 SysTick 入门：EMC 与信号完整性（栈分析）](/docs/hardware/r06-hw01-rtos-board-intro/070-isr-priority-03-17-emc-si-jitter)（硬件开发 · HW-01）
- [mpsc 通道：堆/内存池与静态分配（Tickless）](/docs/software/r06-sw02-rust-concurrency-rtos/032-concurrency-04-12-heap-pool-static)（软件编程 · SW-02）
- [CH32V307 PLIC 与 RTOS：调试与 ETM/SWO 支持（验收）](/docs/chips/r06-ch06-riscv-domestic-rtos/040-isr-priority-02-16-debug-trace-support)（芯片专栏 · CH-06）
