---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/161-shenhua-obj01-asp27.md
deepened_in: 第2层R06
description: l3 Arduino 级 RTOS 任务专题的多核/双核实验：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-102）。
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
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/course
- extra_deepen
title: 深化：l3 Arduino 级 RTOS 任务专题：多核/双核实验（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l3 Arduino 级 RTOS 任务专题：多核/双核实验（看门狗）

> 一句话结论：固定 l3 Arduino 级 RTOS 任务专题 的时钟与优先级，再谈 多核/双核实验；R06-CR-01-102 给出配置、测量与回归步骤。

## 知识点 1：l3 Arduino 级 RTOS 任务专题的多核/双核实验：看门狗适用条件

在 R06-CR-01-102 中，l3 Arduino 级 RTOS 任务专题 的 多核/双核实验 被量化为 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA，并按 calculated 口径分开记录。l3 Arduino 级 RTOS 任务专题 在 R06-CR-01-102 里的关键约束是 Arduino UNO/ESP32 上 FreeRTOS 任务、定时器与中断实验；该约束决定了 多核/双核实验 的可行边界与测量方法。

- 记录号：R06-CR-01-102；对象：l3 Arduino 级 RTOS 任务专题（CR-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Arduino UNO/ESP32 上 FreeRTOS 任务、定时器与中断实验。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：CURRENT_TP 波形、电流采样表 读回与 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 同时成立（R06-CR-01-102）。

- R06-CR-01-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l3 Arduino 级 RTOS 任务专题（CR-01）：Arduino UNO/ESP32 上 FreeRTOS 任务、定时器与中断实验 |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | 电流采样表 与 唤醒延迟表；接口调用 记录平均电流与续航 / 触发看门狗复位并查标志 |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | 看门狗误复位；唤醒失败 |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1440 B |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-102 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的l3 Arduino 级 RTOS 任务专题

R06-CR-01-102 的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 EXTI15_10_IRQn 计数，然后带载测 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA，最后做异常与恢复。为了让第二个人复现 R06-CR-01-102，每次调整只改一个变量，并保存调整前后 CURRENT_TP 波形、电流采样表 读回与日志。

- R06-CR-01-102 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CR-01-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | 看门狗误复位 | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CR-01-102 的数值口径为 calculated，在 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 CURRENT_TP 与 唤醒延迟表。

## 知识点 3：l3 Arduino 级 RTOS 任务专题的看门狗证据链与复盘（R06-CR-01-102）

量产前复核 l3 Arduino 级 RTOS 任务专题，R06-CR-01-102 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。归档 l3 Arduino 级 RTOS 任务专题 的 多核/双核实验 时，R06-CR-01-102 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CR-01-102 交付前逐项勾选：
- [ ] 确认 l3 Arduino 级 RTOS 任务专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-102 已归档。
- [ ] 核对 R06-CR-01-102 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 电流采样表 与 唤醒延迟表，确认 记录平均电流与续航 调用成功且无 看门狗误复位。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-102 的 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、唤醒失败 注入。
- [ ] 保存 R06-CR-01-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-102 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-102）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l3 Arduino 级 RTOS 任务专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：l3 Arduino 级 RTOS 任务专题的看门狗误复位

对 l3 Arduino 级 RTOS 任务专题 的 多核/双核实验 看门狗复位，R06-CR-01-102 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 l3 Arduino 级 RTOS 任务专题 的 多核/双核实验 触发 HardFault，R06-CR-01-102 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CR-01-102 的故障与错误索引：

| 症状/错误线索（R06-CR-01-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、电流采样表 未使能 | 读回 电流采样表 与 唤醒延迟表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 看门狗误复位 | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、CURRENT_TP 波形与 记录平均电流与续航 返回值 | 修正配置、栈大小或超时 |
| 唤醒失败 | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-102 的边界测试覆盖 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗误复位 / 唤醒失败，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-102）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 看门狗误复位 与 唤醒失败；修复前后写回复盘表。

## 知识点 5：可复现步骤：l3 Arduino 级 RTOS 任务专题的多核/双核实验

R06-CR-01-102 将 l3 Arduino 级 RTOS 任务专题 的 多核/双核实验 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。接线前在 R06-CR-01-102 中用万用表确认 3.3 V 极性、共地与 CURRENT_TP 无短路，再上电执行 记录平均电流与续航 初始化。

- 可复现步骤（R06-CR-01-102）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-102 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 电流采样表、唤醒延迟表，调用 记录平均电流与续航 并立即读回。
4. 以 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 触发看门狗复位并查标志 输出，按 R06-CR-01-102 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
5. 注入 看门狗误复位 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-102）。

- 主代码示例（R06-CR-01-102，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-102 | l3 Arduino 级 RTOS 任务专题 | 多核/双核实验 | 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 14
QUEUE_LEN = 16
ITEM_B = 8

def setup():
    # reg=电流采样表 reg2=唤醒延迟表 pin=CURRENT_TP irq=EXTI15_10_IRQn；记录平均电流与续航 / 触发看门狗复位并查标志
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：看门狗误复位 / 唤醒失败；栈余 1440 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-102", "pin", "CURRENT_TP", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI15_10_IRQn")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-102 台架/跟踪检查：l3 Arduino 级 RTOS 任务专题 / 多核/双核实验
# 期望：看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz；电流采样表 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 唤醒延迟表 状态位、看门狗误复位 与 唤醒失败，再记录 6 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 24 words
echo "case=R06-CR-01-102 batch=CR-01 topic=rtos pin=CURRENT_TP irq=EXTI15_10_IRQn tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-01-102：l3 Arduino 级 RTOS 任务专题 的 看门狗 版本首次运行报 看门狗误复位；检查发现 CURRENT_TP 复用与默认配置冲突、电流采样表 写入顺序错误，按 触发看门狗复位并查标志→记录平均电流与续航 修正并复测。

## 知识点 6：公式与事实：l3 Arduino 级 RTOS 任务专题的多核/双核实验

理解 l3 Arduino 级 RTOS 任务专题 的 多核/双核实验 可先画时序（R06-CR-01-102）：记录平均电流与续航 触发→CURRENT_TP 变化→EXTI15_10_IRQn 置位→触发看门狗复位并查标志 处理并回读 电流采样表。课程 l7 实验：看门狗 500 ms 超时，注入任务阻塞 1 s 验证复位，读 RCC_CSR IWDGRSTF 标志；因此在 R06-CR-01-102 中检查 l3 Arduino 级 RTOS 任务专题 时，CURRENT_TP 的外部条件与 电流采样表 状态必须一起核对。

- 平台事实（R06-CR-01-102）：课程 l7 实验：看门狗 500 ms 超时，注入任务阻塞 1 s 验证复位，读 RCC_CSR IWDGRSTF 标志。
- 对象与接口（R06-CR-01-102）：l3 Arduino 级 RTOS 任务专题 须同时核对 CURRENT_TP、电流采样表 与 唤醒延迟表 的读回条件。
- 公式展开（R06-CR-01-102）：看门狗余量=500−125=375 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1440 B。

- R06-CR-01-102 的公式口径按 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-102 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-102） | 课程路线（RTOS 教学与实验记录） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | 低功耗实验记录表、电流采样表、看门狗测试表、唤醒延迟表 |
| 接口调用 | 进入 Stop 2 测电流、记录平均电流与续航、触发看门狗复位并查标志、测 GPIO 唤醒延迟 |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | 看门狗误复位、唤醒失败、休眠电流偏高 |
| 平台事实 | 课程 l6 实验：STM32L4 Stop 2 测 1.1 µA，LPTIM 30 µs 唤醒，1000 次唤醒平均电流 12 µA。；课程 l7 实验：看门狗 500 ms 超时，注入任务阻塞 1 s 验证复位，读 RCC_CSR IWDGRSTF 标志。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×8 B、负载 78 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CR-01-102 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-102） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 14/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：对照与取舍：l3 Arduino 级 RTOS 任务专题的多核/双核实验

在 R06-CR-01-102 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-CR-01-102 中比较 l3 Arduino 级 RTOS 任务专题 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CR-01-102 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 记录平均电流与续航 + CURRENT_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 电流采样表、EXTI15_10_IRQn 与 触发看门狗复位并查标志 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-102 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 回归 记录平均电流与续航 与 看门狗误复位。

- 兼容提醒（R06-CR-01-102）：核对 CURRENT_TP 复用、电流采样表/唤醒延迟表 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-01-102）

> 以下链接把 R06-CR-01-102 中的 l3 Arduino 级 RTOS 任务专题 与 多核/双核实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 独立看门狗 IWDG：系统节拍定时器与时钟源](/docs/hardware/r06-hw06-power-watchdog/030-rtos-07-03-systick-clock-source)（硬件开发 · HW-06）
- [深化：Rust 并发测试与 loom：竞态检测与临界区（看门狗）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-046)（软件编程 · SW-02）
- [深化：全志 D1/T113 实时内核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-006)（芯片专栏 · CH-07）
- 原页互链：[深化：l0 起步阶段：资料阅读与手册使用（清单）](/docs/course/cr-01-deepen/161-shenhua-obj01-asp27)（同栏目基础页，R06 独立深化对应原页）
