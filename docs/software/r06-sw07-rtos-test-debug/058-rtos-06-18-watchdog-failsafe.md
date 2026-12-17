---
category: software
description: HIL 在环测试的看门狗与故障安全：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-097）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/python
- new
title: HIL 在环测试：看门狗与故障安全（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HIL 在环测试：看门狗与故障安全（多任务）

> 先看结论：HIL 在环测试 做 看门狗与故障安全 时，先量 /dev/ttyUSB0 与 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz，再读 time.monotonic 与 threading.Timer（R06-SW-07-097）确认配置生效。

## 知识点 1：HIL 在环测试：多任务场景下的看门狗与故障安全结论

HIL 在环测试 的 看门狗与故障安全 常见误区是把典型值当保证值；R06-SW-07-097 区分手册典型值、公式计算值与台架复核基线。记录号 R06-SW-07-097 把 HIL 在环测试 的 看门狗与故障安全 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz。

- 记录号：R06-SW-07-097；对象：HIL 在环测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行。
- 目标模式：多任务；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/ttyUSB0 波形、time.monotonic 读回与 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 同时成立（R06-SW-07-097）。

- R06-SW-07-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HIL 在环测试（SW-07）：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | time.monotonic 与 threading.Timer；接口调用 threading.Timer / time.monotonic_ns |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 threading.Event |
| F5 异常与边界 | TimeoutError；PermissionError /dev/watchdog |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1920 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-07-097 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：HIL 在环测试的多任务实现与代码

R06-SW-07-097 提供的命令仅用于教学台架，运行前核对 Python 3.11 + threading/asyncio + pytest + pyserial 版本、目标型号与接线图，避免地址误用。在 多任务 实现中，R06-SW-07-097 把 HIL 在环测试 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 散落在多个文件。

- 可复现步骤（R06-SW-07-097）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-07-097 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 time.monotonic、threading.Timer，调用 threading.Timer 并立即读回。
4. 以 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 /dev/ttyUSB0 波形或日志与 time.monotonic_ns 输出，按 R06-SW-07-097 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
5. 注入 TimeoutError 对应异常，确认 threading.Event 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-097）。

- 主代码示例（R06-SW-07-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-07-097 | HIL 在环测试 | 看门狗与故障安全 | 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 100
PRIO_USER = 29
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=time.monotonic reg2=threading.Timer pin=/dev/ttyUSB0 irq=threading.Event；threading.Timer / time.monotonic_ns
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：TimeoutError / PermissionError /dev/watchdog；栈余 1920 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-07-097", "pin", "/dev/ttyUSB0", "prio", prio, "q_bytes", q_bytes, "irq", "threading.Event")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-07-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-097 台架/跟踪检查：HIL 在环测试 / 看门狗与故障安全
# 期望：看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz；time.monotonic 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 threading.Timer 状态位、TimeoutError 与 PermissionError /dev/watchdog，再记录 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-SW-07-097 batch=SW-07 topic=rtos pin=/dev/ttyUSB0 irq=threading.Event tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 排障 R06-SW-07-097：HIL 在环测试 的 看门狗与故障安全 出现 TimeoutError，复现条件 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz；保存 threading.Timer 状态与 /dev/ttyUSB0 波形后排除外围，确认 threading.Timer 返回值被忽略，补错误检查后通过。

## 知识点 3：HIL 在环测试的看门狗与故障安全：手册口径

R06-SW-07-097 用公式把 HIL 在环测试 的 看门狗与故障安全 落到数值：看门狗余量=500−125=375 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1920 B。理解 HIL 在环测试 的 看门狗与故障安全 可先画时序（R06-SW-07-097）：threading.Timer 触发→/dev/ttyUSB0 变化→threading.Event 置位→time.monotonic_ns 处理并回读 time.monotonic。

- 平台事实（R06-SW-07-097）：Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。
- 对象与接口（R06-SW-07-097）：HIL 在环测试 须同时核对 /dev/ttyUSB0、time.monotonic 与 threading.Timer 的读回条件。
- 公式展开（R06-SW-07-097）：看门狗余量=500−125=375 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1920 B。

- R06-SW-07-097 的公式口径按 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-097 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-097） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 29/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×8 B、负载 71 %、看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-07-097 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-07-097） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 29/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：移植视角：看门狗与故障安全的另一种实现

从 多任务 角度看，R06-SW-07-097 认为 HIL 在环测试 的 看门狗与故障安全 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-07-097 的对照表中，HIL 在环测试 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-07-097 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + threading.Timer + /dev/ttyUSB0 | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | time.monotonic、threading.Event 与 time.monotonic_ns 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-097 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 回归 threading.Timer 与 TimeoutError。

- 兼容提醒（R06-SW-07-097）：核对 /dev/ttyUSB0 复用、time.monotonic/threading.Timer 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 5：HIL 在环测试的多任务台架与判据

检查 HIL 在环测试 的 看门狗与故障安全 时，R06-SW-07-097 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-SW-07-097 的台架记录中，HIL 在环测试 的 看门狗与故障安全 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-07-097 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-097 的数值口径为 calculated，在 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/ttyUSB0 与 threading.Timer。

## 知识点 6：HIL 在环测试的多任务证据链与复盘（R06-SW-07-097）

量产前复核 HIL 在环测试，R06-SW-07-097 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收记录（R06-SW-07-097）需包含失败用例与恢复时间：HIL 在环测试 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-07-097 交付前逐项勾选：
- [ ] 确认 HIL 在环测试 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-07-097 已归档。
- [ ] 核对 R06-SW-07-097 的 /dev/ttyUSB0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 time.monotonic 与 threading.Timer，确认 threading.Timer 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-097 的 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 71% 与异常注入、PermissionError /dev/watchdog 注入。
- [ ] 保存 R06-SW-07-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-097）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HIL 在环测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：HIL 在环测试：故障定位与保护动作

对 HIL 在环测试 做边界注入，R06-SW-07-097 覆盖断线、满载、错配置、过温与 threading.Event 抢占，记录检测时间与恢复动作。在 R06-SW-07-097 的排错记录里，HIL 在环测试 的 看门狗与故障安全 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-07-097 的故障与错误索引：

| 症状/错误线索（R06-SW-07-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/ttyUSB0 复用、时钟未起、time.monotonic 未使能 | 读回 time.monotonic 与 threading.Timer，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 threading.Event 计数、/dev/ttyUSB0 波形与 threading.Timer 返回值 | 修正配置、栈大小或超时 |
| PermissionError /dev/watchdog | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-097 的边界测试覆盖 看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 与 TimeoutError / PermissionError /dev/watchdog，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-097）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 TimeoutError 与 PermissionError /dev/watchdog；修复前后写回复盘表。

## 交叉链接（R06-SW-07-097）

> 以下链接把 R06-SW-07-097 中的 HIL 在环测试 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 中断优先级与电平：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw03-irq-priority-nesting/117-isr-priority-03-01-core-power-domain)（硬件开发 · HW-03）
- [Rust Embassy 嵌入式路线：工具链与跟踪环境（低功耗）](/docs/course/r06-cr06-rust-concurrency-route/066-rtos-kernel-03-07-rtos-toolchain-trace)（课程路线 · CR-06）
- [STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/073-rtos-05-06-lowpower-wake-modes)（芯片专栏 · CH-01）
