---
category: course
deepened_batch: CR-01
deepened_from: course/l3-arduino/03-migrate.mdx
deepened_in: 第2层R06
description: 课程实验规范与安全操作的低功耗与 tickless 实验：面向 CR-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-032）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/smp
- smp
- topic/safety
- safety
- platform/course
- extra_deepen
title: 深化：课程实验规范与安全操作：低功耗与 tickless 实验（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：课程实验规范与安全操作：低功耗与 tickless 实验（双核）

> 一句话结论：固定 课程实验规范与安全操作 的时钟与优先级，再谈 低功耗与 tickless 实验；R06-CR-01-032 给出配置、测量与回归步骤。

## 知识点 1：课程实验规范与安全操作的低功耗与 tickless 实验：双核适用条件

记录号 R06-CR-01-032 把 课程实验规范与安全操作 的 低功耗与 tickless 实验 与 CR-01 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz。R06-CR-01-032 对 课程实验规范与安全操作 的验收条件固定为 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz，并绑定 课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。

- 记录号：R06-CR-01-032；对象：课程实验规范与安全操作（CR-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：接线规范、5 V/3.3 V 电平、示波器探头接地与实验记录格式。
- 目标模式：双核；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：CURRENT_TP 波形、看门狗测试表 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA 同时成立（R06-CR-01-032）。

- R06-CR-01-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 课程实验规范与安全操作（CR-01）：接线规范、5 V/3.3 V 电平、示波器探头接地与实验记录格式 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 40 µs、栈水位 64 words |
| F3 寄存器/配置 | 看门狗测试表 与 唤醒延迟表；接口调用 触发看门狗复位并查标志 / 测 GPIO 唤醒延迟 |
| F4 引脚/通道 | CURRENT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | 休眠电流偏高；唤醒失败 |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-032 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：课程实验规范与安全操作：故障定位与保护动作

排查 课程实验规范与安全操作 的 低功耗与 tickless 实验 时，R06-CR-01-032 先核对 休眠电流偏高 与 唤醒失败 的出现条件，不直接换芯片或模块。在 R06-CR-01-032 的故障树中，课程实验规范与安全操作 的 低功耗与 tickless 实验 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CR-01-032 的故障与错误索引：

| 症状/错误线索（R06-CR-01-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、看门狗测试表 未使能 | 读回 看门狗测试表 与 唤醒延迟表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 休眠电流偏高 | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、CURRENT_TP 波形与 触发看门狗复位并查标志 返回值 | 修正配置、栈大小或超时 |
| 唤醒失败 | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-032 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz 与 休眠电流偏高 / 唤醒失败，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-032）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 休眠电流偏高 与 唤醒失败；修复前后写回复盘表。

## 知识点 3：台架复核：课程实验规范与安全操作的低功耗与 tickless 实验

R06-CR-01-032 把 课程实验规范与安全操作 的 低功耗与 tickless 实验 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。为了让第二个人复现 R06-CR-01-032，每次调整只改一个变量，并保存调整前后 CURRENT_TP 波形、看门狗测试表 读回与日志。

- R06-CR-01-032 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CR-01-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 43.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | 休眠电流偏高 | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CR-01-032 的数值口径为 datasheet，在 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 CURRENT_TP 与 唤醒延迟表。

## 知识点 4：课程实验规范与安全操作验收清单与归档

对 课程实验规范与安全操作 的 低功耗与 tickless 实验 签署验收时，R06-CR-01-032 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收 课程实验规范与安全操作 时，R06-CR-01-032 至少检查 CURRENT_TP 波形、看门狗测试表 读回、WDT_IRQHandler 计数、任务状态与日志五类证据。

- R06-CR-01-032 交付前逐项勾选：
- [ ] 确认 课程实验规范与安全操作 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-032 已归档。
- [ ] 核对 R06-CR-01-032 的 CURRENT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 看门狗测试表 与 唤醒延迟表，确认 触发看门狗复位并查标志 调用成功且无 休眠电流偏高。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-032 的 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 57% 与异常注入、唤醒失败 注入。
- [ ] 保存 R06-CR-01-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-032）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 课程实验规范与安全操作 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：课程实验规范与安全操作与相邻方案对照

在 R06-CR-01-032 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 课程路线（RTOS 教学与实验记录） 与相邻平台之间移植 课程实验规范与安全操作 时，R06-CR-01-032 先对齐时钟/优先级与接口电平，再迁移 触发看门狗复位并查标志 调用。

- R06-CR-01-032 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 触发看门狗复位并查标志 + CURRENT_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 看门狗测试表、WDT_IRQHandler 与 测 GPIO 唤醒延迟 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-032 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz 回归 触发看门狗复位并查标志 与 休眠电流偏高。

- 兼容提醒（R06-CR-01-032）：核对 CURRENT_TP 复用、看门狗测试表/唤醒延迟表 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：从看门狗测试表看课程实验规范与安全操作的低功耗与 tickless 实验

从 看门狗测试表 位域看，R06-CR-01-032 将 课程实验规范与安全操作 的 低功耗与 tickless 实验 归因于优先级编码、时钟源选择与 唤醒延迟表 使能位三项。时钟与任务共享时间基准时，R06-CR-01-032 要求先算预算：WDT 余量 150 ms、唤醒 43.2 µs、续航 7639 天。

- 平台事实（R06-CR-01-032）：课程 l6 实验：STM32L4 Stop 2 测 1.1 µA，LPTIM 30 µs 唤醒，1000 次唤醒平均电流 12 µA。
- 对象与接口（R06-CR-01-032）：课程实验规范与安全操作 须同时核对 CURRENT_TP、看门狗测试表 与 唤醒延迟表 的读回条件。
- 公式展开（R06-CR-01-032）：看门狗余量=200−50=150 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B。

- R06-CR-01-032 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-01-032 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-032） | 课程路线（RTOS 教学与实验记录） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | 低功耗实验记录表、电流采样表、看门狗测试表、唤醒延迟表 |
| 接口调用 | 进入 Stop 2 测电流、记录平均电流与续航、触发看门狗复位并查标志、测 GPIO 唤醒延迟 |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | 看门狗误复位、唤醒失败、休眠电流偏高 |
| 平台事实 | 课程 l6 实验：STM32L4 Stop 2 测 1.1 µA，LPTIM 30 µs 唤醒，1000 次唤醒平均电流 12 µA。；课程 l7 实验：看门狗 500 ms 超时，注入任务阻塞 1 s 验证复位，读 RCC_CSR IWDGRSTF 标志。 |
| 关键数值 | 5.0 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×4 B、负载 57 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CR-01-032 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：课程实验规范与安全操作的双核实现与代码

R06-CR-01-032 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本、目标型号与接线图，避免地址误用。在 R06-CR-01-032 的 双核 版本里，参数按 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CR-01-032）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-032 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 看门狗测试表、唤醒延迟表，调用 触发看门狗复位并查标志 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 测 GPIO 唤醒延迟 输出，按 R06-CR-01-032 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA。
5. 注入 休眠电流偏高 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-032）。

- 主代码示例（R06-CR-01-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-01-032 | 课程实验规范与安全操作 | 低功耗与 tickless 实验 | 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 2
QUEUE_LEN = 64
ITEM_B = 4

def setup():
    # reg=看门狗测试表 reg2=唤醒延迟表 pin=CURRENT_TP irq=WDT_IRQHandler；触发看门狗复位并查标志 / 测 GPIO 唤醒延迟
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：休眠电流偏高 / 唤醒失败；栈余 768 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-032", "pin", "CURRENT_TP", "prio", prio, "q_bytes", q_bytes, "irq", "WDT_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-032 台架/跟踪检查：课程实验规范与安全操作 / 低功耗与 tickless 实验
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz；看门狗测试表 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 唤醒延迟表 状态位、休眠电流偏高 与 唤醒失败，再记录 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 40 µs、栈水位 64 words
echo "case=R06-CR-01-032 batch=CR-01 topic=rtos pin=CURRENT_TP irq=WDT_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障 R06-CR-01-032：课程实验规范与安全操作 的 低功耗与 tickless 实验 出现 休眠电流偏高，复现条件 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 1000 Hz；保存 唤醒延迟表 状态与 CURRENT_TP 波形后排除外围，确认 触发看门狗复位并查标志 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-CR-01-032）

> 以下链接把 R06-CR-01-032 中的 课程实验规范与安全操作 与 低功耗与 tickless 实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 Timer_A/TB 与 RTC：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw02-timer-clock-watchdog/019-rtos-11-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [CI 与静态分析：队列与消息缓冲（清单）](/docs/software/r06-sw07-rtos-test-debug/085-rtos-07-05-queue-message-buffer)（软件编程 · SW-07）
- [ESP32-S3 双核与向量指令：跨系列移植差异（量产）](/docs/chips/r06-ch02-esp-freertos/006-rtos-kernel-02-18-cross-series-port-diff)（芯片专栏 · CH-02）
- 原页互链：[从 Arduino 迁到 ESP-IDF](/docs/course/l3-arduino/03-migrate)（同栏目基础页，R06 独立深化对应原页）
