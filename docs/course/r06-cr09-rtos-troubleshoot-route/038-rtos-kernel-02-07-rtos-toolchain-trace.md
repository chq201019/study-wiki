---
category: course
description: 栈溢出与 HardFault 路线的工具链与跟踪环境：面向 CR-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/trace
- trace
- topic/safety
- safety
- platform/course
- new
title: 栈溢出与 HardFault 路线：工具链与跟踪环境（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 路线：工具链与跟踪环境（排错）

> 结论先行：面向 **栈溢出与 HardFault 路线** 的 **工具链与跟踪环境**，在课程路线（RTOS 教学与实验记录） 上用 tick 1000 Hz（1 ms）、优先级 1/7、栈 384×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：栈溢出与 HardFault 路线与工具链与跟踪环境的边界

 关注的不是孤立读数，而是栈溢出与 HardFault 路线从 STACK_TP 激励到实验记录表状态再到创建 2 个任务并观察切换返回值的证据链。对栈溢出与 HardFault 路线做工具链与跟踪环境时，要求记录对象型号、实验记录表复位值、STACK_TP 外围电路与排错条件。

- 记录号：；对象：栈溢出与 HardFault 路线（CR-09 / RTOS 内核与任务）。
- 关键约束：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护。
- 目标模式：排错；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、实验记录表读回与 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 路线（CR-09）：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | 实验记录表与任务状态观察表；接口调用创建 2 个任务并观察切换 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | STACK_TP；中断/事件任务切换记录 |
| F5 异常与边界 | tick 未启动；任务未创建 |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：栈溢出与 HardFault 路线的排错版本差异与兼容

版本对照提醒：栈溢出与 HardFault 路线涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。与裸机方案相比，指出栈溢出与 HardFault 路线的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 实验记录表、任务切换记录与读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 1/7、栈 384×4 B 回归创建 2 个任务并观察切换与 tick 未启动。

- 兼容提醒：核对 STACK_TP 复用、实验记录表/任务状态观察表位域与任务切换记录语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：栈溢出与 HardFault 路线的工具链与跟踪环境

对栈溢出与 HardFault 路线的工具链与跟踪环境，建议先单步运行到读取 uxTaskGetStackHighWaterMark 前后，确认任务切换记录计数与实验记录表读回一致。对栈溢出与 HardFault 路线的工具链与跟踪环境，把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入实验记录表、任务状态观察表，调用创建 2 个任务并观察切换并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 1/7、栈 384×4 B 条件触发测试，保存 STACK_TP 波形或日志与读取 uxTaskGetStackHighWaterMark 输出，按记录 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB。
5. 注入 tick 未启动对应异常，确认任务切换记录计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 栈溢出与 HardFault 路线 | 工具链与跟踪环境 | tick 1000 Hz（1 ms）、优先级 1/7、栈 384×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 1
QUEUE_LEN = 16
ITEM_B = 4

def setup():
    # reg=实验记录表 reg2=任务状态观察表 pin=STACK_TP irq=任务切换记录；创建 2 个任务并观察切换 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 任务未创建；栈余 1344 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：栈溢出与 HardFault 路线 / 工具链与跟踪环境
# 期望：tick 1000 Hz（1 ms）、优先级 1/7、栈 384×4 B；实验记录表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、tick 未启动 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 8 KB
echo "case= batch=CR-09 topic=rtos-kernel pin=STACK_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场：栈溢出与 HardFault 路线的排错版本首次运行报 tick 未启动；检查发现 STACK_TP 复用与默认配置冲突、实验记录表写入顺序错误，按读取 uxTaskGetStackHighWaterMark→创建 2 个任务并观察切换修正并复测。

## 知识点 4：公式与事实：栈溢出与 HardFault 路线的工具链与跟踪环境

对栈溢出与 HardFault 路线的工具链与跟踪环境，把执行链拆成时钟、实验记录表配置、读取 uxTaskGetStackHighWaterMark 任务逻辑与任务切换记录通知四段。在排错场景，把栈溢出与 HardFault 路线的工具链与跟踪环境与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口：栈溢出与 HardFault 路线须同时核对 STACK_TP、实验记录表与任务状态观察表的读回条件。
- 公式展开：tick 周期=1/1000 s=1000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB。

- 的公式口径按 tick 1000 Hz（1 ms）、优先级 1/7、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 5.0 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×4 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：栈溢出与 HardFault 路线验收清单与归档

最后检查栈溢出与 HardFault 路线的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明与当前页面一致。放行前确认栈溢出与 HardFault 路线的工具链与跟踪环境在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认栈溢出与 HardFault 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与任务状态观察表，确认创建 2 个任务并观察切换调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1000 Hz（1 ms）、优先级 1/7、栈 384×4 B 与 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB。
- [ ] 完成排错边界测试：5.0 V 拉偏、负载 78% 与异常注入、任务未创建注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向栈溢出与 HardFault 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：栈溢出与 HardFault 路线的工具链与跟踪环境：期望值、容差与读数

测栈溢出与 HardFault 路线的工具链与跟踪环境时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。检查栈溢出与 HardFault 路线的工具链与跟踪环境时，用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 1/7、栈 384×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 STACK_TP 与任务状态观察表。

## 知识点 7：栈溢出与 HardFault 路线常见失败模式与任务未创建

若栈溢出与 HardFault 路线的工具链与跟踪环境触发 HardFault，读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在的故障树中，栈溢出与 HardFault 路线的工具链与跟踪环境失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、实验记录表未使能 | 读回实验记录表与任务状态观察表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查任务切换记录计数、STACK_TP 波形与创建 2 个任务并观察切换返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 1/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 1/7、栈 384×4 B 与 tick 未启动 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 tick 未启动与任务未创建；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的栈溢出与 HardFault 路线与工具链与跟踪环境放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 双核 RISC-V/ARM 中断：复位源与启动时序（嵌套中断）](/docs/hardware/r06-hw01-rtos-board-intro/156-rtos-kernel-06-15-reset-sequence)（硬件开发 · HW-01）
- [调度器启动与中断屏蔽：MPU 与内存保护（压测）](/docs/software/r06-sw03-kernel-scheduler/030-rtos-kernel-13-13-mpu-mem-protect)（软件编程 · SW-03）
- [全志 D1/T113 实时内核：定时器/PWM 触发同步（多任务）](/docs/chips/r06-ch07-linux-soc-realtime/011-scheduling-03-14-timer-pwm-trigger)（芯片专栏 · CH-07）

---

**上一篇**：[死锁与信号量泄漏排障路线：栈溢出与故障实验（缓存）](./037-concurrency-04-13-stack-fault-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[栈溢出与 HardFault 路线：中英术语与文档阅读（多任务）](./039-rtos-kernel-02-19-bilingual-datasheet-terms.md)
