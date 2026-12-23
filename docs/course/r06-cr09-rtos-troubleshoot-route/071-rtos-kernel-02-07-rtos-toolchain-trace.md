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
title: 栈溢出与 HardFault 路线：工具链与跟踪环境（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 路线：工具链与跟踪环境（清单）

> 本页要点：栈溢出与 HardFault 路线在清单模式下执行工具链与跟踪环境，核心判据是 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB，所有读数绑定 calculated 口径。

## 知识点 1：栈溢出与 HardFault 路线的工具链与跟踪环境：清单适用条件

把栈溢出与 HardFault 路线用于清单场景前，先界定边界：tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B，且 0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护。将栈溢出与 HardFault 路线的工具链与跟踪环境视为实时性问题：任何超时、抖动或阻塞都要落到实验记录表与实验 tick 中断的具体证据。

- 记录号：；对象：栈溢出与 HardFault 路线（CR-09 / RTOS 内核与任务）。
- 关键约束：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护。
- 目标模式：清单；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、栈水位记录表读回与 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 路线（CR-09）：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | 栈水位记录表与实验记录表；接口调用读取 uxTaskGetStackHighWaterMark / 填写实验验收表 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件实验 tick 中断 |
| F5 异常与边界 | 栈不足告警；tick 未启动 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：工具链与跟踪环境最终检查：栈溢出与 HardFault 路线

放行前确认栈溢出与 HardFault 路线的工具链与跟踪环境在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在的最终归档中，栈溢出与 HardFault 路线的工具链与跟踪环境必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- 交付前逐项勾选：
- [ ] 确认栈溢出与 HardFault 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的实验板 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回栈水位记录表与实验记录表，确认读取 uxTaskGetStackHighWaterMark 调用成功且无栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB。
- [ ] 完成清单边界测试：1.8 V 拉偏、负载 36% 与异常注入、tick 未启动注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向栈溢出与 HardFault 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从栈水位记录表看栈溢出与 HardFault 路线的工具链与跟踪环境

在清单场景，把栈溢出与 HardFault 路线的工具链与跟踪环境与温度、供电波动联系起来，预留 20% 以上时序余量。用公式把栈溢出与 HardFault 路线的工具链与跟踪环境落到数值：tick 周期=1/500 s=2000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB。

- 平台事实：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口：栈溢出与 HardFault 路线须同时核对实验板 TASK_TP、栈水位记录表与实验记录表的读回条件。
- 公式展开：tick 周期=1/500 s=2000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB。

- 的公式口径按 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 1.8 V、80 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×4 B、负载 36 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：示波器/逻辑分析仪下的栈溢出与 HardFault 路线

 的测量顺序是：静态电压与共地，再实验板 TASK_TP 波形与实验 tick 中断计数，然后带载测 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB，最后做异常与恢复。在中，栈溢出与 HardFault 路线的工具链与跟踪环境读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对实验板 TASK_TP 与实验记录表。

## 知识点 5：可复现步骤：栈溢出与 HardFault 路线的工具链与跟踪环境

对栈溢出与 HardFault 路线的工具链与跟踪环境，建议先单步运行到填写实验验收表前后，确认实验 tick 中断计数与栈水位记录表读回一致。若栈溢出与 HardFault 路线的工具链与跟踪环境涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-09 基线与 2026-12-17 资料版本。
2. 核对实验板 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入栈水位记录表、实验记录表，调用读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 条件触发测试，保存实验板 TASK_TP 波形或日志与填写实验验收表输出，按记录 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB。
5. 注入栈不足告警对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 栈溢出与 HardFault 路线 | 工具链与跟踪环境 | tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 3
QUEUE_LEN = 64
ITEM_B = 4

def setup():
    # reg=栈水位记录表 reg2=实验记录表 pin=实验板 TASK_TP irq=实验 tick 中断；读取 uxTaskGetStackHighWaterMark / 填写实验验收表
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / tick 未启动；栈余 672 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：栈溢出与 HardFault 路线 / 工具链与跟踪环境
# 期望：tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B；栈水位记录表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、栈不足告警 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 12 KB
echo "case= batch=CR-09 topic=rtos-kernel pin=实验板 TASK_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例：清单验证中栈溢出与 HardFault 路线触发“栈不足告警”；现场先量 1.8 V 与实验板 TASK_TP，再用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器观察实验 tick 中断与日志，读回栈水位记录表发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B。

## 知识点 6：对照与取舍：栈溢出与 HardFault 路线的工具链与跟踪环境

跨平台移植检查：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对栈溢出与 HardFault 路线的工具链与跟踪环境，对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、实验 tick 中断与填写实验验收表语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 回归读取 uxTaskGetStackHighWaterMark 与栈不足告警。

- 兼容提醒：核对实验板 TASK_TP 复用、栈水位记录表/实验记录表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：工具链与跟踪环境与实验记录表

若栈溢出与 HardFault 路线的工具链与跟踪环境触发 HardFault，读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。面对栈溢出与 HardFault 路线的异常，按“供电 1.8 V→共地→实验板 TASK_TP→栈水位记录表→实验 tick 中断→任务状态”六层排查。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、栈水位记录表未使能 | 读回栈水位记录表与实验记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查实验 tick 中断计数、实验板 TASK_TP 波形与读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与栈不足告警 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常栈不足告警与 tick 未启动；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的栈溢出与 HardFault 路线与工具链与跟踪环境放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试器连接失败排错：实时测量测试点与探头（优先级）](/docs/hardware/r06-hw08-debug-trace/059-rtos-kernel-12-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [事件组多条件等待：软件定时器与 tickless（嵌套中断）](/docs/software/r06-sw04-sync-comm/107-concurrency-05-09-softtimer-tickless)（软件编程 · SW-04）
- [MSP430G2553：复位源与启动模式（清单）](/docs/chips/ch-05-deepen/006-shenhua-obj16-asp05)（芯片专栏 · CH-05）

---

**上一篇**：[看门狗复位排障路线：测量仪器与判据（多任务）](./070-rtos-03-15-rt-measure-criteria.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[看门狗复位排障路线：工具链与跟踪环境](./072-rtos-03-07-rtos-toolchain-trace.md)
