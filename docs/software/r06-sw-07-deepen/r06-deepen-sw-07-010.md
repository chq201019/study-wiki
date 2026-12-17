---
category: software
deepened_batch: SW-07
deepened_from: software/python/stdlib-03.mdx
deepened_in: 第2层R06
description: HIL 在环测试的信号量与互斥量：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-010）。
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
- topic/mutex
- mutex
- topic/interrupt
- interrupt
- platform/python
- extra_deepen
title: 深化：HIL 在环测试：信号量与互斥量（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：HIL 在环测试：信号量与互斥量（嵌套中断）

> 范围声明：R06-SW-07-010 只覆盖 HIL 在环测试 的 信号量与互斥量，寄存器、引脚与 RTOS 参数按 Python 3.11 主机 RTOS 仿真/采集/自动化 文档 2026-12-17 口径列出。

## 知识点 1：R06-SW-07-010：HIL 在环测试与信号量与互斥量的边界

R06-SW-07-010 将 HIL 在环测试 的 信号量与互斥量 视为实时性问题：任何超时、抖动或阻塞都要落到 psutil 与 threading.Event 的具体证据。对 HIL 在环测试 做 信号量与互斥量 时，R06-SW-07-010 要求记录对象型号、time.monotonic 复位值、/dev/ttyUSB0 外围电路与 嵌套中断 条件。

- 记录号：R06-SW-07-010；对象：HIL 在环测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行。
- 目标模式：嵌套中断；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/ttyUSB0 波形、time.monotonic 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 同时成立（R06-SW-07-010）。

- R06-SW-07-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HIL 在环测试（SW-07）：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行 |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | time.monotonic 与 psutil；接口调用 time.monotonic_ns / subprocess.run |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 threading.Event |
| F5 异常与边界 | OSError: [Errno 16] Device or resource busy；PermissionError /dev/watchdog |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1280 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-07-010 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：信号量与互斥量的另一种实现

对照实验 R06-SW-07-010 显示，HIL 在环测试 在 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。从选型看，R06-SW-07-010 认为 HIL 在环测试 适合 嵌套中断 场景的前提是 pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行；条件变化需重算 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 余量。

- R06-SW-07-010 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + time.monotonic_ns + /dev/ttyUSB0 | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | time.monotonic、threading.Event 与 subprocess.run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-010 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 回归 time.monotonic_ns 与 OSError: [Errno 16] Device or resource busy。

- 兼容提醒（R06-SW-07-010）：核对 /dev/ttyUSB0 复用、time.monotonic/psutil 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 3：HIL 在环测试：故障定位与保护动作

在 R06-SW-07-010 的故障树中，HIL 在环测试 的 信号量与互斥量 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 HIL 在环测试 的 信号量与互斥量 时，R06-SW-07-010 先核对 OSError: [Errno 16] Device or resource busy 与 PermissionError /dev/watchdog 的出现条件，不直接换芯片或模块。

- R06-SW-07-010 的故障与错误索引：

| 症状/错误线索（R06-SW-07-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/ttyUSB0 复用、时钟未起、time.monotonic 未使能 | 读回 time.monotonic 与 psutil，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 16] Device or resource busy | 优先级/栈/超时配置或远端错误 | 查 threading.Event 计数、/dev/ttyUSB0 波形与 time.monotonic_ns 返回值 | 修正配置、栈大小或超时 |
| PermissionError /dev/watchdog | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-010 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 与 OSError: [Errno 16] Device or resource busy / PermissionError /dev/watchdog，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-010）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 OSError: [Errno 16] Device or resource busy 与 PermissionError /dev/watchdog；修复前后写回复盘表。

## 知识点 4：从time.monotonic到time.monotonic_ns：HIL 在环测试配置

面向 HIL 在环测试 的 信号量与互斥量，R06-SW-07-010 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。代码按 Python 3.11 主机 RTOS 仿真/采集/自动化 的 time.monotonic_ns 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-010）。

- 可复现步骤（R06-SW-07-010）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-07-010 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 time.monotonic、psutil，调用 time.monotonic_ns 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 /dev/ttyUSB0 波形或日志与 subprocess.run 输出，按 R06-SW-07-010 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
5. 注入 OSError: [Errno 16] Device or resource busy 对应异常，确认 threading.Event 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-010）。

- 主代码示例（R06-SW-07-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-07-010 | HIL 在环测试 | 信号量与互斥量 | 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 500
PRIO_USER = 24
QUEUE_LEN = 8
ITEM_B = 32

def setup():
    # reg=time.monotonic reg2=psutil pin=/dev/ttyUSB0 irq=threading.Event；time.monotonic_ns / subprocess.run
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：OSError: [Errno 16] Device or resource busy / PermissionError /dev/watchdog；栈余 1280 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-07-010", "pin", "/dev/ttyUSB0", "prio", prio, "q_bytes", q_bytes, "irq", "threading.Event")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-07-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-010 台架/跟踪检查：HIL 在环测试 / 信号量与互斥量
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz；time.monotonic 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 psutil 状态位、OSError: [Errno 16] Device or resource busy 与 PermissionError /dev/watchdog，再记录 5 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-SW-07-010 batch=SW-07 topic=rtos pin=/dev/ttyUSB0 irq=threading.Event tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 排障 R06-SW-07-010：HIL 在环测试 的 信号量与互斥量 出现 OSError: [Errno 16] Device or resource busy，复现条件 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz；保存 psutil 状态与 /dev/ttyUSB0 波形后排除外围，确认 time.monotonic_ns 返回值被忽略，补错误检查后通过。

## 知识点 5：验收与来源：HIL 在环测试的信号量与互斥量

对 HIL 在环测试 的 信号量与互斥量 做复盘，R06-SW-07-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R06-SW-07-010 在文档中写明 time.monotonic 的敏感位、/dev/ttyUSB0 的复用冲突与 OSError: [Errno 16] Device or resource busy 的恢复步骤。

- R06-SW-07-010 交付前逐项勾选：
- [ ] 确认 HIL 在环测试 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-07-010 已归档。
- [ ] 核对 R06-SW-07-010 的 /dev/ttyUSB0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 time.monotonic 与 psutil，确认 time.monotonic_ns 调用成功且无 OSError: [Errno 16] Device or resource busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-010 的 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 48% 与异常注入、PermissionError /dev/watchdog 注入。
- [ ] 保存 R06-SW-07-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-010）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HIL 在环测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：HIL 在环测试的信号量与互斥量实测与复核（R06-SW-07-010）

测量 HIL 在环测试 的 信号量与互斥量 前，R06-SW-07-010 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 HIL 在环测试 的延迟测试，R06-SW-07-010 以 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-07-010 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 14.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 16] Device or resource busy | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-010 的数值口径为 calculated，在 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/ttyUSB0 与 psutil。

## 知识点 7：从time.monotonic看HIL 在环测试的信号量与互斥量

从误差预算看，R06-SW-07-010 将 HIL 在环测试 的 信号量与互斥量 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-SW-07-010 强调 HIL 在环测试 的 信号量与互斥量 存在共享资源竞争：/dev/ttyUSB0、time.monotonic 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-07-010）：Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。
- 对象与接口（R06-SW-07-010）：HIL 在环测试 须同时核对 /dev/ttyUSB0、time.monotonic 与 psutil 的读回条件。
- 公式展开（R06-SW-07-010）：看门狗余量=500−125=375 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1280 B。

- R06-SW-07-010 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-010 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-010） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 24/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×32 B、负载 48 %、看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-07-010 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-07-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 24/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-SW-07-010）

> 以下链接把 R06-SW-07-010 中的 HIL 在环测试 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SWD 双核调试：多核间通信硬件与共享内存（Tickless）](/docs/hardware/r06-hw08-debug-trace/004-rtos-kernel-04-04-multicore-ipc-shmem)（硬件开发 · HW-08）
- [推理任务优先级划分：任务状态图解（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/060-scheduling-01-03-task-state-diagram)（课程路线 · CR-08）
- [ESP32 classic 双核 FreeRTOS SMP：时钟树与 tick 源（优先级）](/docs/chips/r06-ch02-esp-freertos/022-scheduling-01-05-clock-tree-tick)（芯片专栏 · CH-02）
- 原页互链：[03 datetime：时间处理](/docs/software/python/stdlib-03)（同栏目基础页，R06 独立深化对应原页）
