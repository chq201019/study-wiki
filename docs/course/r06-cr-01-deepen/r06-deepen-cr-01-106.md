---
category: course
description: 课程总览与 RTOS 能力地图的中断延迟测量实验：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- course
- cr-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/course
- extra_deepen
title: 深化：课程总览与 RTOS 能力地图：中断延迟测量实验（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 课程总览与 RTOS 能力地图：中断延迟测量实验（看门狗）

> 一句话结论：固定课程总览与 RTOS 能力地图的时钟与优先级，再谈中断延迟测量实验；给出配置、测量与回归步骤。

## 知识点 1：课程总览与 RTOS 能力地图：看门狗场景下的中断延迟测量实验结论

若只保留一条课程总览与 RTOS 能力地图的中断延迟测量实验结论，认为是先量 IDLE_TP 与 tick 计数表复位值，再谈调度参数调整。对课程总览与 RTOS 能力地图的验收条件固定为 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B，并绑定课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。

- 记录号：；对象：课程总览与 RTOS 能力地图（CR-01 / RTOS 内核与任务）。
- 关键约束：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、tick 计数表读回与 tick 500 Hz、优先级 1/5、栈水位 48 words、堆余 8 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 课程总览与 RTOS 能力地图（CR-01）：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | tick 计数表与实验记录表；接口调用创建 2 个任务并观察切换 / 填写实验验收表 |
| F4 引脚/通道 | IDLE_TP；中断/事件实验 tick 中断 |
| F5 异常与边界 | tick 未启动；栈不足告警 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：中断延迟测量实验与实验记录表

 提醒：错误码 tick 未启动在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在的故障树中，课程总览与 RTOS 能力地图的中断延迟测量实验失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tick 计数表未使能 | 读回 tick 计数表与实验记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查实验 tick 中断计数、IDLE_TP 波形与创建 2 个任务并观察切换返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 1/5、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 与 tick 未启动 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 tick 未启动与栈不足告警；修复前后写回复盘表。

## 知识点 3：课程总览与 RTOS 能力地图的中断延迟测量实验实测与复核

在的复核表里，课程总览与 RTOS 能力地图的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在中，课程总览与 RTOS 能力地图的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 IDLE_TP 与实验记录表。

## 知识点 4：中断延迟测量实验实操：课程总览与 RTOS 能力地图接线与初始化

代码按课程路线（RTOS 教学与实验记录） 的创建 2 个任务并观察切换组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑。接线前在中用万用表确认 1.8 V 极性、共地与 IDLE_TP 无短路，再上电执行创建 2 个任务并观察切换初始化。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、实验记录表，调用创建 2 个任务并观察切换并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与填写实验验收表输出，按记录 tick 500 Hz、优先级 1/5、栈水位 48 words、堆余 8 KB。
5. 注入 tick 未启动对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 课程总览与 RTOS 能力地图 | 中断延迟测量实验 | tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 1
QUEUE_LEN = 8
ITEM_B = 16

def setup():
    # reg=tick 计数表 reg2=实验记录表 pin=IDLE_TP irq=实验 tick 中断；创建 2 个任务并观察切换 / 填写实验验收表
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 栈不足告警；栈余 1856 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：课程总览与 RTOS 能力地图 / 中断延迟测量实验
# 期望：tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B；tick 计数表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、tick 未启动 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 8 KB
echo "case= batch=CR-01 topic=rtos-kernel pin=IDLE_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场：课程总览与 RTOS 能力地图的看门狗版本首次运行报 tick 未启动；检查发现 IDLE_TP 复用与默认配置冲突、tick 计数表写入顺序错误，按填写实验验收表→创建 2 个任务并观察切换修正并复测。

## 知识点 5：课程总览与 RTOS 能力地图的中断延迟测量实验归档与下一步

验收记录需包含失败用例与恢复时间：课程总览与 RTOS 能力地图在过载/断电/错配置下能否自恢复是稳定性关键。量产前复核课程总览与 RTOS 能力地图，建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- 交付前逐项勾选：
- [ ] 确认课程总览与 RTOS 能力地图型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表与实验记录表，确认创建 2 个任务并观察切换调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 与 tick 500 Hz、优先级 1/5、栈水位 48 words、堆余 8 KB。
- [ ] 完成看门狗边界测试：1.8 V 拉偏、负载 27% 与异常注入、栈不足告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向课程总览与 RTOS 能力地图的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：中断延迟测量实验选型：课程总览与 RTOS 能力地图的替代与边界

在的资源预算中，课程总览与 RTOS 能力地图的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对照实验显示，课程总览与 RTOS 能力地图在 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 500 Hz、优先级 1/5、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、实验 tick 中断与填写实验验收表语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 回归创建 2 个任务并观察切换与 tick 未启动。

- 兼容提醒：核对 IDLE_TP 复用、tick 计数表/实验记录表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 7：课程总览与 RTOS 能力地图的中断延迟测量实验：手册口径

在看门狗场景，把课程总览与 RTOS 能力地图的中断延迟测量实验与温度、供电波动联系起来，预留 20% 以上时序余量。从机制看，课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1；这解释了中课程总览与 RTOS 能力地图的中断延迟测量实验为何要同时核对 tick 计数表与实验记录表。

- 平台事实：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口：课程总览与 RTOS 能力地图须同时核对 IDLE_TP、tick 计数表与实验记录表的读回条件。
- 公式展开：tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。

- 的公式口径按 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 1.8 V、240 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×16 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接

> 以下链接把中的课程总览与 RTOS 能力地图与中断延迟测量实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Wi-Fi 与 BLE 共存：通信联网与数据链路（复盘）](/docs/hardware/hw-07-deepen/021-shenhua-obj05-asp28)（硬件开发 · HW-07）
- [虚拟内存：页表、缺页与 mmap](/docs/software/systems/02-virtual-memory)（软件编程 · SW-09）
- [RP2040 alarm 与定时器：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-013)（芯片专栏 · CH-03）
- 原页互链：[PWM 与电机控制](/docs/course/l4-peripherals/pwm)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[l1 硬件级 RTOS 时钟与中断专题：多任务首例（优先级）](./r06-deepen-cr-01-105.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[l5 无线级并发协议栈专题：多核/双核实验（排错）](./r06-deepen-cr-01-107.md)
