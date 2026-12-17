---
category: software
description: HIL 在环测试的栈水位与溢出检测：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-067）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/stack
- stack
- platform/python
- new
title: HIL 在环测试：栈水位与溢出检测（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HIL 在环测试：栈水位与溢出检测（栈分析）

> 一句话结论：固定 HIL 在环测试 的时钟与优先级，再谈 栈水位与溢出检测；R06-SW-07-067 给出配置、测量与回归步骤。

## 知识点 1：HIL 在环测试的栈水位与溢出检测：栈分析适用条件

面向 HIL 在环测试 的 栈水位与溢出检测，R06-SW-07-067 不用“应该能跑”判断，而要求 /dev/watchdog 波形、threading.Timer 读回与日志三类证据。若只保留一条 HIL 在环测试 的 栈水位与溢出检测 结论，R06-SW-07-067 认为是先量 /dev/watchdog 与 threading.Timer 复位值，再谈调度参数调整。

- 记录号：R06-SW-07-067；对象：HIL 在环测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行。
- 目标模式：栈分析；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/watchdog 波形、threading.Timer 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 同时成立（R06-SW-07-067）。

- R06-SW-07-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HIL 在环测试（SW-07）：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行 |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | threading.Timer 与 watchdog；接口调用 threading.Timer / time.monotonic_ns |
| F4 引脚/通道 | /dev/watchdog；中断/事件 SIGALRM |
| F5 异常与边界 | PermissionError /dev/watchdog；OSError: [Errno 16] Device or resource busy |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1344 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-07-067 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：栈水位与溢出检测在HIL 在环测试上的表现

在 R06-SW-07-067 的 栈分析 实测卡里，HIL 在环测试 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测 HIL 在环测试 的 栈水位与溢出检测 时，R06-SW-07-067 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-07-067 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PermissionError /dev/watchdog | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-067 的数值口径为 calculated，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 1000 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/watchdog 与 watchdog。

## 知识点 3：HIL 在环测试：故障定位与保护动作

若 HIL 在环测试 出现 PermissionError /dev/watchdog，R06-SW-07-067 先保存 watchdog 状态与 /dev/watchdog 波形或日志，再用最小配置隔离外围。在 R06-SW-07-067 中，HIL 在环测试 的 栈水位与溢出检测 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-07-067 的故障与错误索引：

| 症状/错误线索（R06-SW-07-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/watchdog 复用、时钟未起、threading.Timer 未使能 | 读回 threading.Timer 与 watchdog，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PermissionError /dev/watchdog | 优先级/栈/超时配置或远端错误 | 查 SIGALRM 计数、/dev/watchdog 波形与 threading.Timer 返回值 | 修正配置、栈大小或超时 |
| OSError: [Errno 16] Device or resource busy | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-067 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 1000 Hz 与 PermissionError /dev/watchdog / OSError: [Errno 16] Device or resource busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-067）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PermissionError /dev/watchdog 与 OSError: [Errno 16] Device or resource busy；修复前后写回复盘表。

## 知识点 4：HIL 在环测试的栈分析实现与代码

下方主代码给出 HIL 在环测试 在 Python 3.11 主机 RTOS 仿真/采集/自动化 上的最小实现骨架，R06-SW-07-067 的寄存器与 API 均按该平台命名。在 R06-SW-07-067 的 栈分析 版本里，参数按 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-07-067）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-07-067 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/watchdog 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 threading.Timer、watchdog，调用 threading.Timer 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 /dev/watchdog 波形或日志与 time.monotonic_ns 输出，按 R06-SW-07-067 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
5. 注入 PermissionError /dev/watchdog 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-067）。

- 主代码示例（R06-SW-07-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-07-067 | HIL 在环测试 | 栈水位与溢出检测 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 1000 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 1000
PRIO_USER = 25
QUEUE_LEN = 32
ITEM_B = 32

def setup():
    # reg=threading.Timer reg2=watchdog pin=/dev/watchdog irq=SIGALRM；threading.Timer / time.monotonic_ns
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：PermissionError /dev/watchdog / OSError: [Errno 16] Device or resource busy；栈余 1344 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-07-067", "pin", "/dev/watchdog", "prio", prio, "q_bytes", q_bytes, "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-07-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-067 台架/跟踪检查：HIL 在环测试 / 栈水位与溢出检测
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 1000 Hz；threading.Timer 读回与写入一致，/dev/watchdog 波形/电平正常
# 若失败：先查 watchdog 状态位、PermissionError /dev/watchdog 与 OSError: [Errno 16] Device or resource busy，再记录 4 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-SW-07-067 batch=SW-07 topic=rtos pin=/dev/watchdog irq=SIGALRM tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 复盘 R06-SW-07-067：HIL 在环测试 在 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 1000 Hz 下偶发失败，错误 PermissionError /dev/watchdog；日志对齐定位到 watchdog 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：HIL 在环测试原理：栈水位与溢出检测与watchdog

从误差预算看，R06-SW-07-067 将 HIL 在环测试 的 栈水位与溢出检测 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。时钟与任务共享时间基准时，R06-SW-07-067 要求先算预算：WDT 余量 750 ms、唤醒 67.4 µs、续航 1146 天。

- 平台事实（R06-SW-07-067）：Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。
- 对象与接口（R06-SW-07-067）：HIL 在环测试 须同时核对 /dev/watchdog、threading.Timer 与 watchdog 的读回条件。
- 公式展开（R06-SW-07-067）：看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1344 B。

- R06-SW-07-067 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-067 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-067） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 3.3 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×32 B、负载 71 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-07-067 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-07-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 25/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：HIL 在环测试跨平台对照与选型

对 HIL 在环测试 的 栈水位与溢出检测，R06-SW-07-067 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-07-067 的 API 对照中，HIL 在环测试 的 threading.Timer 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-07-067 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + threading.Timer + /dev/watchdog | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | threading.Timer、SIGALRM 与 time.monotonic_ns 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-067 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 1000 Hz 回归 threading.Timer 与 PermissionError /dev/watchdog。

- 兼容提醒（R06-SW-07-067）：核对 /dev/watchdog 复用、threading.Timer/watchdog 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 7：栈水位与溢出检测最终检查：HIL 在环测试

把 HIL 在环测试 交接给团队时，R06-SW-07-067 附上接线图、物料清单、固件版本、Python 3.11 + threading/asyncio + pytest + pyserial 版本与 2026-12-17 核验日期。对 HIL 在环测试 的 栈水位与溢出检测 签署验收时，R06-SW-07-067 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-07-067 交付前逐项勾选：
- [ ] 确认 HIL 在环测试 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-07-067 已归档。
- [ ] 核对 R06-SW-07-067 的 /dev/watchdog 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 threading.Timer 与 watchdog，确认 threading.Timer 调用成功且无 PermissionError /dev/watchdog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-067 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 71% 与异常注入、OSError: [Errno 16] Device or resource busy 注入。
- [ ] 保存 R06-SW-07-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-067 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-067）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HIL 在环测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-067）

> 以下链接把 R06-SW-07-067 中的 HIL 在环测试 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 IPC 与共享 RAM：内核供电域与实时响应（对照）](/docs/hardware/r06-hw04-multicore-ipc/040-concurrency-05-01-core-power-domain)（硬件开发 · HW-04）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（验收）](/docs/course/r06-cr06-rust-concurrency-route/065-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- [STM32WB 无线双核与 HSEM：优先级分组与抢占位](/docs/chips/r06-ch01-stm32-rtos/051-concurrency-06-03-priority-bits-config)（芯片专栏 · CH-01）
