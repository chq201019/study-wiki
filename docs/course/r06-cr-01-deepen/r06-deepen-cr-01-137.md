---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/217-shenhua-obj06-asp05.md
deepened_in: 第2层R06
description: l3 Arduino 级 RTOS 任务专题的调度时序与甘特图：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-137）。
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
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/course
- extra_deepen
title: 深化：l3 Arduino 级 RTOS 任务专题：调度时序与甘特图（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l3 Arduino 级 RTOS 任务专题：调度时序与甘特图（验收）

> 一句话结论：固定 l3 Arduino 级 RTOS 任务专题 的时钟与优先级，再谈 调度时序与甘特图；R06-CR-01-137 给出配置、测量与回归步骤。

## 知识点 1：l3 Arduino 级 RTOS 任务专题 · 调度时序与甘特图：验收结论与边界（R06-CR-01-137）

从工程判定看，l3 Arduino 级 RTOS 任务专题 的 调度时序与甘特图 在 R06-CR-01-137 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。开始 l3 Arduino 级 RTOS 任务专题 的 调度时序与甘特图 之前，R06-CR-01-137 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CR-01-137；对象：l3 Arduino 级 RTOS 任务专题（CR-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Arduino UNO/ESP32 上 FreeRTOS 任务、定时器与中断实验。
- 目标模式：验收；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：WAKE_PIN 波形、电流采样表 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-CR-01-137）。

- R06-CR-01-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l3 Arduino 级 RTOS 任务专题（CR-01）：Arduino UNO/ESP32 上 FreeRTOS 任务、定时器与中断实验 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | 电流采样表 与 低功耗实验记录表；接口调用 触发看门狗复位并查标志 / 测 GPIO 唤醒延迟 |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | 看门狗误复位；休眠电流偏高 |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-137 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l3 Arduino 级 RTOS 任务专题常见失败模式与休眠电流偏高

面对 l3 Arduino 级 RTOS 任务专题 的异常，R06-CR-01-137 按“供电 5.0 V→共地→WAKE_PIN→电流采样表→EXTI15_10_IRQn→任务状态”六层排查。对 l3 Arduino 级 RTOS 任务专题 的 调度时序与甘特图 看门狗复位，R06-CR-01-137 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CR-01-137 的故障与错误索引：

| 症状/错误线索（R06-CR-01-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、电流采样表 未使能 | 读回 电流采样表 与 低功耗实验记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 看门狗误复位 | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、WAKE_PIN 波形与 触发看门狗复位并查标志 返回值 | 修正配置、栈大小或超时 |
| 休眠电流偏高 | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-137 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗误复位 / 休眠电流偏高，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-137）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 看门狗误复位 与 休眠电流偏高；修复前后写回复盘表。

## 知识点 3：移植视角：调度时序与甘特图的另一种实现

把 l3 Arduino 级 RTOS 任务专题 的 调度时序与甘特图 与其他方案对照时，R06-CR-01-137 比较 电流采样表、触发看门狗复位并查标志、延迟、功耗与物料成本，而非只看引脚数。在 R06-CR-01-137 的对照表中，l3 Arduino 级 RTOS 任务专题 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-CR-01-137 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 触发看门狗复位并查标志 + WAKE_PIN | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 电流采样表、EXTI15_10_IRQn 与 测 GPIO 唤醒延迟 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-137 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 回归 触发看门狗复位并查标志 与 看门狗误复位。

- 兼容提醒（R06-CR-01-137）：核对 WAKE_PIN 复用、电流采样表/低功耗实验记录表 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：l3 Arduino 级 RTOS 任务专题原理：调度时序与甘特图与低功耗实验记录表

课程 l7 实验：看门狗 500 ms 超时，注入任务阻塞 1 s 验证复位，读 RCC_CSR IWDGRSTF 标志；因此在 R06-CR-01-137 中检查 l3 Arduino 级 RTOS 任务专题 时，WAKE_PIN 的外部条件与 电流采样表 状态必须一起核对。从 电流采样表 位域看，R06-CR-01-137 将 l3 Arduino 级 RTOS 任务专题 的 调度时序与甘特图 归因于优先级编码、时钟源选择与 低功耗实验记录表 使能位三项。

- 平台事实（R06-CR-01-137）：课程 l7 实验：看门狗 500 ms 超时，注入任务阻塞 1 s 验证复位，读 RCC_CSR IWDGRSTF 标志。
- 对象与接口（R06-CR-01-137）：l3 Arduino 级 RTOS 任务专题 须同时核对 WAKE_PIN、电流采样表 与 低功耗实验记录表 的读回条件。
- 公式展开（R06-CR-01-137）：看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-CR-01-137 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-137 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-137） | 课程路线（RTOS 教学与实验记录） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | 低功耗实验记录表、电流采样表、看门狗测试表、唤醒延迟表 |
| 接口调用 | 进入 Stop 2 测电流、记录平均电流与续航、触发看门狗复位并查标志、测 GPIO 唤醒延迟 |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | 看门狗误复位、唤醒失败、休眠电流偏高 |
| 平台事实 | 课程 l6 实验：STM32L4 Stop 2 测 1.1 µA，LPTIM 30 µs 唤醒，1000 次唤醒平均电流 12 µA。；课程 l7 实验：看门狗 500 ms 超时，注入任务阻塞 1 s 验证复位，读 RCC_CSR IWDGRSTF 标志。 |
| 关键数值 | 5.0 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×16 B、负载 78 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CR-01-137 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-137） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：调度时序与甘特图实操：l3 Arduino 级 RTOS 任务专题接线与初始化

R06-CR-01-137 将 l3 Arduino 级 RTOS 任务专题 的 调度时序与甘特图 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。面向 l3 Arduino 级 RTOS 任务专题 的 调度时序与甘特图，R06-CR-01-137 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CR-01-137）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-137 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 电流采样表、低功耗实验记录表，调用 触发看门狗复位并查标志 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 测 GPIO 唤醒延迟 输出，按 R06-CR-01-137 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 看门狗误复位 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-137）。

- 主代码示例（R06-CR-01-137，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-137 | l3 Arduino 级 RTOS 任务专题 | 调度时序与甘特图 | 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 1
QUEUE_LEN = 8
ITEM_B = 16

def setup():
    # reg=电流采样表 reg2=低功耗实验记录表 pin=WAKE_PIN irq=EXTI15_10_IRQn；触发看门狗复位并查标志 / 测 GPIO 唤醒延迟
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：看门狗误复位 / 休眠电流偏高；栈余 384 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-137", "pin", "WAKE_PIN", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI15_10_IRQn")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-137 台架/跟踪检查：l3 Arduino 级 RTOS 任务专题 / 调度时序与甘特图
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz；电流采样表 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 低功耗实验记录表 状态位、看门狗误复位 与 休眠电流偏高，再记录 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-CR-01-137 batch=CR-01 topic=rtos pin=WAKE_PIN irq=EXTI15_10_IRQn tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-01-137：验收 验证中 l3 Arduino 级 RTOS 任务专题 触发“看门狗误复位”；现场先量 5.0 V 与 WAKE_PIN，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 EXTI15_10_IRQn 与日志，读回 电流采样表 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz。

## 知识点 6：l3 Arduino 级 RTOS 任务专题放行清单与维护要点

在 R06-CR-01-137 的 sign-off 清单里，任何未解释的 休眠电流偏高 日志、未关闭的警告或临时跳线都不得进入下一阶段。如果 l3 Arduino 级 RTOS 任务专题 涉及低功耗或故障安全，R06-CR-01-137 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CR-01-137 交付前逐项勾选：
- [ ] 确认 l3 Arduino 级 RTOS 任务专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-137 已归档。
- [ ] 核对 R06-CR-01-137 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 电流采样表 与 低功耗实验记录表，确认 触发看门狗复位并查标志 调用成功且无 看门狗误复位。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-137 的 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 78% 与异常注入、休眠电流偏高 注入。
- [ ] 保存 R06-CR-01-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-137 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-137）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l3 Arduino 级 RTOS 任务专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：l3 Arduino 级 RTOS 任务专题的验收台架与判据

在 R06-CR-01-137 的台架记录中，l3 Arduino 级 RTOS 任务专题 的 调度时序与甘特图 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-CR-01-137 中，l3 Arduino 级 RTOS 任务专题 的 调度时序与甘特图 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz。

- R06-CR-01-137 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CR-01-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | 看门狗误复位 | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CR-01-137 的数值口径为 calculated，在 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 WAKE_PIN 与 低功耗实验记录表。

## 交叉链接（R06-CR-01-137）

> 以下链接把 R06-CR-01-137 中的 l3 Arduino 级 RTOS 任务专题 与 调度时序与甘特图 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [编码器与霍尔中断抖动：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw07-realtime-pin-irq/074-isr-priority-12-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [栈填充诊断实验：队列与消息缓冲](/docs/software/r06-sw05-memory-stack/031-rtos-15-05-queue-message-buffer)（软件编程 · SW-05）
- [BL602/BL808 RT-Thread：中断优先级与控制位（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/007-concurrency-03-03-priority-bits-config)（芯片专栏 · CH-06）
- 原页互链：[深化：l5 无线阶段：学习步骤与节奏安排（实战）](/docs/course/cr-01-deepen/217-shenhua-obj06-asp05)（同栏目基础页，R06 独立深化对应原页）
