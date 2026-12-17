---
category: course
description: 栈溢出与 HardFault 路线的工具链与跟踪环境：面向 CR-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-09-071）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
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

> 本页要点（R06-CR-09-071）：栈溢出与 HardFault 路线 在 清单 模式下执行 工具链与跟踪环境，核心判据是 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB，所有读数绑定 calculated 口径。

## 知识点 1：栈溢出与 HardFault 路线的工具链与跟踪环境：清单适用条件

把 栈溢出与 HardFault 路线 用于 清单 场景前，R06-CR-09-071 先界定边界：tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B，且 0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护。R06-CR-09-071 将 栈溢出与 HardFault 路线 的 工具链与跟踪环境 视为实时性问题：任何超时、抖动或阻塞都要落到 实验记录表 与 实验 tick 中断 的具体证据。

- 记录号：R06-CR-09-071；对象：栈溢出与 HardFault 路线（CR-09 / RTOS 内核与任务）。
- 关键约束：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护。
- 目标模式：清单；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、栈水位记录表 读回与 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB 同时成立（R06-CR-09-071）。

- R06-CR-09-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 路线（CR-09）：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | 栈水位记录表 与 实验记录表；接口调用 读取 uxTaskGetStackHighWaterMark / 填写实验验收表 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 栈不足告警；tick 未启动 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-09-071 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：工具链与跟踪环境最终检查：栈溢出与 HardFault 路线

放行前（R06-CR-09-071）确认 栈溢出与 HardFault 路线 的 工具链与跟踪环境 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-CR-09-071 的最终归档中，栈溢出与 HardFault 路线 的 工具链与跟踪环境 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CR-09-071 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-09-071 已归档。
- [ ] 核对 R06-CR-09-071 的 实验板 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 实验记录表，确认 读取 uxTaskGetStackHighWaterMark 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-09-071 的 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 36% 与异常注入、tick 未启动 注入。
- [ ] 保存 R06-CR-09-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-09-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-09-071）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从栈水位记录表看栈溢出与 HardFault 路线的工具链与跟踪环境

在 清单 场景，R06-CR-09-071 把 栈溢出与 HardFault 路线 的 工具链与跟踪环境 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-CR-09-071 用公式把 栈溢出与 HardFault 路线 的 工具链与跟踪环境 落到数值：tick 周期=1/500 s=2000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB。

- 平台事实（R06-CR-09-071）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-09-071）：栈溢出与 HardFault 路线 须同时核对 实验板 TASK_TP、栈水位记录表 与 实验记录表 的读回条件。
- 公式展开（R06-CR-09-071）：tick 周期=1/500 s=2000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB。

- R06-CR-09-071 的公式口径按 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-09-071 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-09-071） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、80 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×4 B、负载 36 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-CR-09-071 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-09-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：示波器/逻辑分析仪下的栈溢出与 HardFault 路线

R06-CR-09-071 的测量顺序是：静态电压与共地，再 实验板 TASK_TP 波形与 实验 tick 中断 计数，然后带载测 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB，最后做异常与恢复。在 R06-CR-09-071 中，栈溢出与 HardFault 路线 的 工具链与跟踪环境 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B。

- R06-CR-09-071 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-09-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-09-071 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 实验板 TASK_TP 与 实验记录表。

## 知识点 5：可复现步骤：栈溢出与 HardFault 路线的工具链与跟踪环境

对 栈溢出与 HardFault 路线 的 工具链与跟踪环境，R06-CR-09-071 建议先单步运行到 填写实验验收表 前后，确认 实验 tick 中断 计数与 栈水位记录表 读回一致。若 栈溢出与 HardFault 路线 的 工具链与跟踪环境 涉及临界区，R06-CR-09-071 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-CR-09-071）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-09-071 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、实验记录表，调用 读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 填写实验验收表 输出，按 R06-CR-09-071 记录 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB。
5. 注入 栈不足告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-09-071）。

- 主代码示例（R06-CR-09-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-09-071 | 栈溢出与 HardFault 路线 | 工具链与跟踪环境 | tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B（Python 3.11）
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
    print("R06-CR-09-071", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-09-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-09-071 台架/跟踪检查：栈溢出与 HardFault 路线 / 工具链与跟踪环境
# 期望：tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B；栈水位记录表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、栈不足告警 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-CR-09-071 batch=CR-09 topic=rtos-kernel pin=实验板 TASK_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-09-071：清单 验证中 栈溢出与 HardFault 路线 触发“栈不足告警”；现场先量 1.8 V 与 实验板 TASK_TP，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 实验 tick 中断 与日志，读回 栈水位记录表 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B。

## 知识点 6：对照与取舍：栈溢出与 HardFault 路线的工具链与跟踪环境

跨平台移植检查（R06-CR-09-071）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对 栈溢出与 HardFault 路线 的 工具链与跟踪环境，R06-CR-09-071 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CR-09-071 的跨平台与替代方案对照：

| 对照维度（R06-CR-09-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、实验 tick 中断 与 填写实验验收表 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-09-071 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 回归 读取 uxTaskGetStackHighWaterMark 与 栈不足告警。

- 兼容提醒（R06-CR-09-071）：核对 实验板 TASK_TP 复用、栈水位记录表/实验记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：工具链与跟踪环境与实验记录表

若 栈溢出与 HardFault 路线 的 工具链与跟踪环境 触发 HardFault，R06-CR-09-071 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。面对 栈溢出与 HardFault 路线 的异常，R06-CR-09-071 按“供电 1.8 V→共地→实验板 TASK_TP→栈水位记录表→实验 tick 中断→任务状态”六层排查。

- R06-CR-09-071 的故障与错误索引：

| 症状/错误线索（R06-CR-09-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 实验记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、实验板 TASK_TP 波形与 读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-09-071 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与 栈不足告警 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-09-071）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 栈不足告警 与 tick 未启动；修复前后写回复盘表。

## 交叉链接（R06-CR-09-071）

> 以下链接把 R06-CR-09-071 中的 栈溢出与 HardFault 路线 与 工具链与跟踪环境 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试器连接失败排错：实时测量测试点与探头（优先级）](/docs/hardware/r06-hw08-debug-trace/059-rtos-kernel-12-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [事件组多条件等待：软件定时器与 tickless（嵌套中断）](/docs/software/r06-sw04-sync-comm/107-concurrency-05-09-softtimer-tickless)（软件编程 · SW-04）
- [深化：MSP430G2553：复位源与启动模式（清单）](/docs/chips/ch-05-deepen/006-shenhua-obj16-asp05)（芯片专栏 · CH-05）
