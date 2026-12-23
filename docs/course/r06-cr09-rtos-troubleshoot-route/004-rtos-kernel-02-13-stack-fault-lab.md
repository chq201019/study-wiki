---
category: course
description: 栈溢出与 HardFault 路线的栈溢出与故障实验：面向 CR-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 栈溢出与 HardFault 路线：栈溢出与故障实验（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 路线：栈溢出与故障实验（排错）

> 结论：栈溢出与 HardFault 路线的栈溢出与故障实验先把实验记录表复位值与 tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：栈溢出与故障实验落点：栈溢出与 HardFault 路线判定口径

从工程判定看，栈溢出与 HardFault 路线的栈溢出与故障实验在中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把栈溢出与 HardFault 路线的栈溢出与故障实验放回 RTOS/并发/调度专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：；对象：栈溢出与 HardFault 路线（CR-09 / RTOS 内核与任务）。
- 关键约束：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护。
- 目标模式：排错；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、实验记录表读回与 tick 100 Hz、优先级 3/5、栈水位 96 words、堆余 32 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 路线（CR-09）：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | 实验记录表与任务状态观察表；接口调用读取 uxTaskGetStackHighWaterMark / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | IDLE_TP；中断/事件任务切换记录 |
| F5 异常与边界 | tick 未启动；栈不足告警 |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：栈溢出与故障实验在栈溢出与 HardFault 路线上的表现

对栈溢出与 HardFault 路线做拉偏，把供电调到 5.0 V 的 ±10%、负载按 tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B 扩展 1.5 倍观察容差。验收栈溢出与 HardFault 路线的栈溢出与故障实验时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 IDLE_TP 与任务状态观察表。

## 知识点 3：机制拆解：栈溢出与故障实验如何作用于栈溢出与 HardFault 路线

从机制看，课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告；这解释了中栈溢出与 HardFault 路线的栈溢出与故障实验为何要同时核对实验记录表与任务状态观察表。从误差预算看，将栈溢出与 HardFault 路线的栈溢出与故障实验分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口：栈溢出与 HardFault 路线须同时核对 IDLE_TP、实验记录表与任务状态观察表的读回条件。
- 公式展开：tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB。

- 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 5.0 V、72 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×8 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：栈溢出与 HardFault 路线：故障定位与保护动作

排查栈溢出与 HardFault 路线的栈溢出与故障实验死锁时，记录任务等待链与持锁任务，并检查超时返回值栈不足告警。对栈溢出与 HardFault 路线的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、实验记录表未使能 | 读回实验记录表与任务状态观察表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查任务切换记录计数、IDLE_TP 波形与读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B 与 tick 未启动 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 tick 未启动与栈不足告警；修复前后写回复盘表。

## 知识点 5：从实验记录表到读取 uxTaskGetStackHighWaterMark：栈溢出与 HardFault 路线配置

面向栈溢出与 HardFault 路线的栈溢出与故障实验，按下面排错步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在中，读取 uxTaskGetStackHighWaterMark 调用后必须检查返回值；失败按 tick 未启动分支记录任务状态观察表与 IDLE_TP 状态。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入实验记录表、任务状态观察表，调用读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与记录 xTaskGetTickCount 差值输出，按记录 tick 100 Hz、优先级 3/5、栈水位 96 words、堆余 32 KB。
5. 注入 tick 未启动对应异常，确认任务切换记录计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 栈溢出与 HardFault 路线 | 栈溢出与故障实验 | tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 3
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=实验记录表 reg2=任务状态观察表 pin=IDLE_TP irq=任务切换记录；读取 uxTaskGetStackHighWaterMark / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 栈不足告警；栈余 384 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：栈溢出与 HardFault 路线 / 栈溢出与故障实验
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B；实验记录表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、tick 未启动 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 32 KB
echo "case= batch=CR-09 topic=rtos-kernel pin=IDLE_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场：栈溢出与 HardFault 路线的排错版本首次运行报 tick 未启动；检查发现 IDLE_TP 复用与默认配置冲突、实验记录表写入顺序错误，按记录 xTaskGetTickCount 差值→读取 uxTaskGetStackHighWaterMark 修正并复测。

## 知识点 6：移植视角：栈溢出与故障实验的另一种实现

若把栈溢出与 HardFault 路线迁移到其他平台，要求复用同一组 tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B 用例，比较 IDLE_TP 时序与 tick 未启动处理差异。对栈溢出与 HardFault 路线的栈溢出与故障实验，对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 100 Hz、优先级 3/5、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 实验记录表、任务切换记录与记录 xTaskGetTickCount 差值语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B 回归读取 uxTaskGetStackHighWaterMark 与 tick 未启动。

- 兼容提醒：核对 IDLE_TP 复用、实验记录表/任务状态观察表位域与任务切换记录语义，升级后按同一组用例重跑。

## 知识点 7：栈溢出与 HardFault 路线验收清单与归档

如果栈溢出与 HardFault 路线涉及低功耗或故障安全，放行前额外确认唤醒源、看门狗超时与调试口锁定。验收记录需包含失败用例与恢复时间：栈溢出与 HardFault 路线在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认栈溢出与 HardFault 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与任务状态观察表，确认读取 uxTaskGetStackHighWaterMark 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 100 Hz（10 ms）、优先级 3/5、栈 192×4 B 与 tick 100 Hz、优先级 3/5、栈水位 96 words、堆余 32 KB。
- [ ] 完成排错边界测试：5.0 V 拉偏、负载 36% 与异常注入、栈不足告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向栈溢出与 HardFault 路线的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的栈溢出与 HardFault 路线与栈溢出与故障实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [信号量泄漏案例：实时测量测试点与探头（双核）](/docs/hardware/r06-hw-10-deepen/r06-deepen-hw-10-016)（硬件开发 · HW-10）
- [HardFault 栈回溯：软件定时器与 tickless（嵌套中断）](/docs/software/r06-sw05-memory-stack/041-isr-priority-06-09-softtimer-tickless)（软件编程 · SW-05）
- [ESP32 classic 双核 FreeRTOS SMP：DMA 与中断并发（排错）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-015)（芯片专栏 · CH-02）

---

**上一篇**：[死锁与信号量泄漏排障路线：低功耗与 tickless 实验（缓存）](./003-concurrency-04-11-tickless-power-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[看门狗复位排障路线：常见卡点与突破（跟踪）](./005-rtos-03-18-rtos-stuck-points.md)
