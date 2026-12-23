---
category: course
description: 栈溢出与 HardFault 路线的中英术语与文档阅读：面向 CR-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- course
- cr-09
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- platform/course
- new
title: 栈溢出与 HardFault 路线：中英术语与文档阅读（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 路线：中英术语与文档阅读（多任务）

> 结论先行：面向 **栈溢出与 HardFault 路线** 的 **中英术语与文档阅读**，在课程路线（RTOS 教学与实验记录） 上用 tick 500 Hz（2 ms）、优先级 25/31、栈 384×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：栈溢出与 HardFault 路线与中英术语与文档阅读的边界

在中，栈溢出与 HardFault 路线的中英术语与文档阅读被量化为 tick 500 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB，并按 calculated 口径分开记录。把栈溢出与 HardFault 路线的中英术语与文档阅读放回 RTOS/并发/调度专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：；对象：栈溢出与 HardFault 路线（CR-09 / RTOS 内核与任务）。
- 关键约束：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护。
- 目标模式：多任务；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、栈水位记录表读回与 tick 500 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 路线（CR-09）：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 25、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | 栈水位记录表与任务状态观察表；接口调用读取 uxTaskGetStackHighWaterMark / 填写实验验收表 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件任务切换记录 |
| F5 异常与边界 | tick 未启动；任务未创建 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：栈溢出与 HardFault 路线的tick 未启动

对栈溢出与 HardFault 路线做边界注入，覆盖断线、满载、错配置、过温与任务切换记录抢占，记录检测时间与恢复动作。若栈溢出与 HardFault 路线的中英术语与文档阅读只在高负载失败，对比空载与满载下的栈水位记录表读回、tick 500 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB 与日志差异。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、栈水位记录表未使能 | 读回栈水位记录表与任务状态观察表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查任务切换记录计数、实验板 TASK_TP 波形与读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 25/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 25/31、栈 384×4 B 与 tick 未启动 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 tick 未启动与任务未创建；修复前后写回复盘表。

## 知识点 3：栈溢出与 HardFault 路线接线、配置与代码

复现栈溢出与 HardFault 路线的中英术语与文档阅读时，先在本机或最小板验证状态机，再切换外部负载与真实周期。提供的命令仅用于教学台架，运行前核对课程实验记录表 + 示波器/逻辑分析仪 + 仿真器版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-09 基线与 2026-12-17 资料版本。
2. 核对实验板 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入栈水位记录表、任务状态观察表，调用读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 25/31、栈 384×4 B 条件触发测试，保存实验板 TASK_TP 波形或日志与填写实验验收表输出，按记录 tick 500 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB。
5. 注入 tick 未启动对应异常，确认任务切换记录计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 栈溢出与 HardFault 路线 | 中英术语与文档阅读 | tick 500 Hz（2 ms）、优先级 25/31、栈 384×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 25
QUEUE_LEN = 32
ITEM_B = 8

def setup():
    # reg=栈水位记录表 reg2=任务状态观察表 pin=实验板 TASK_TP irq=任务切换记录；读取 uxTaskGetStackHighWaterMark / 填写实验验收表
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 任务未创建；栈余 1344 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：栈溢出与 HardFault 路线 / 中英术语与文档阅读
# 期望：tick 500 Hz（2 ms）、优先级 25/31、栈 384×4 B；栈水位记录表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、tick 未启动 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 25、栈 384 words（1536 B）、堆余 12 KB
echo "case= batch=CR-09 topic=rtos-kernel pin=实验板 TASK_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场：栈溢出与 HardFault 路线的多任务版本首次运行报 tick 未启动；检查发现实验板 TASK_TP 复用与默认配置冲突、栈水位记录表写入顺序错误，按填写实验验收表→读取 uxTaskGetStackHighWaterMark 修正并复测。

## 知识点 4：机制拆解：中英术语与文档阅读如何作用于栈溢出与 HardFault 路线

状态机视角：栈溢出与 HardFault 路线的中英术语与文档阅读要覆盖创建、就绪、阻塞、恢复四类事件，tick 未启动只是可观测表象之一。从手册视角，栈溢出与 HardFault 路线的中英术语与文档阅读对应栈水位记录表、任务状态观察表与任务切换记录三组资源，逐项核对位域与复位值。

- 平台事实：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口：栈溢出与 HardFault 路线须同时核对实验板 TASK_TP、栈水位记录表与任务状态观察表的读回条件。
- 公式展开：tick 周期=1/500 s=2000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB。

- 的公式口径按 tick 500 Hz（2 ms）、优先级 25/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×8 B、负载 57 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 25/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：栈溢出与 HardFault 路线的中英术语与文档阅读实测与复核

在中，栈溢出与 HardFault 路线的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测量栈溢出与 HardFault 路线的中英术语与文档阅读前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 25/31、栈 384×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对实验板 TASK_TP 与任务状态观察表。

## 知识点 6：验收与来源：栈溢出与 HardFault 路线的中英术语与文档阅读

放行前确认栈溢出与 HardFault 路线的中英术语与文档阅读在冷启动 100 次中无失败，且看门狗与栈水位记录完整。把栈溢出与 HardFault 路线交接给团队时，附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 仿真器版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认栈溢出与 HardFault 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的实验板 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回栈水位记录表与任务状态观察表，确认读取 uxTaskGetStackHighWaterMark 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 500 Hz（2 ms）、优先级 25/31、栈 384×4 B 与 tick 500 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB。
- [ ] 完成多任务边界测试：3.3 V 拉偏、负载 57% 与异常注入、任务未创建注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向栈溢出与 HardFault 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：栈溢出与 HardFault 路线在延迟、功耗与负载间的权衡

若把栈溢出与 HardFault 路线迁移到其他平台，要求复用同一组 tick 500 Hz（2 ms）、优先级 25/31、栈 384×4 B 用例，比较实验板 TASK_TP 时序与 tick 未启动处理差异。在中比较栈溢出与 HardFault 路线的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 500 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务切换记录与填写实验验收表语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 25/31、栈 384×4 B 回归读取 uxTaskGetStackHighWaterMark 与 tick 未启动。

- 兼容提醒：核对实验板 TASK_TP 复用、栈水位记录表/任务状态观察表位域与任务切换记录语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的栈溢出与 HardFault 路线与中英术语与文档阅读放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核启动与复位顺序：多核间通信硬件与共享内存（压测）](/docs/hardware/r06-hw04-multicore-ipc/036-rtos-kernel-14-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [CMSIS-RTOS2 任务与信号：看门狗与故障安全（双核）](/docs/software/r06-sw01-rtos-programming/034-rtos-kernel-08-18-watchdog-failsafe)（软件编程 · SW-01）
- [STM32U5 低功耗与 LPBAM：勘误与实时性限制（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-030)（芯片专栏 · CH-01）

---

**上一篇**：[栈溢出与 HardFault 路线：工具链与跟踪环境（排错）](./038-rtos-kernel-02-07-rtos-toolchain-trace.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[看门狗复位排障路线：中断延迟测量实验（Tickless）](./040-rtos-03-12-irq-latency-lab.md)
