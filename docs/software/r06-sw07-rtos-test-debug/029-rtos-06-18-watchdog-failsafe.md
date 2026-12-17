---
category: software
description: HIL 在环测试的看门狗与故障安全：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-068）。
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
title: HIL 在环测试：看门狗与故障安全（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HIL 在环测试：看门狗与故障安全（排错）

> 工程提醒：R06-SW-07-068 要求同时留存固件/SDK 版本、看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 设置与 Python 3.11 + threading/asyncio + pytest + pyserial 的测量证据。

## 知识点 1：HIL 在环测试：排错场景下的看门狗与故障安全结论

R06-SW-07-068 将 HIL 在环测试 的 看门狗与故障安全 视为实时性问题：任何超时、抖动或阻塞都要落到 psutil 与 SIGALRM 的具体证据。记录号 R06-SW-07-068 把 HIL 在环测试 的 看门狗与故障安全 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz。

- 记录号：R06-SW-07-068；对象：HIL 在环测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行。
- 目标模式：排错；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：GPIO21/WDI 波形、watchdog 读回与 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 同时成立（R06-SW-07-068）。

- R06-SW-07-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HIL 在环测试（SW-07）：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行 |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | watchdog 与 psutil；接口调用 time.monotonic_ns / watchdog.Observer |
| F4 引脚/通道 | GPIO21/WDI；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 16] Device or resource busy；TimeoutError |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-07-068 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：HIL 在环测试原理与看门狗与故障安全机制

对 HIL 在环测试 的 看门狗与故障安全，R06-SW-07-068 把执行链拆成时钟、watchdog 配置、watchdog.Observer 任务逻辑与 SIGALRM 通知四段。时钟与任务共享时间基准时，R06-SW-07-068 要求先算预算：WDT 余量 375 ms、唤醒 28.2 µs、续航 7639 天。

- 平台事实（R06-SW-07-068）：threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。
- 对象与接口（R06-SW-07-068）：HIL 在环测试 须同时核对 GPIO21/WDI、watchdog 与 psutil 的读回条件。
- 公式展开（R06-SW-07-068）：看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B。

- R06-SW-07-068 的公式口径按 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-068 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-068） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 1.8 V、168 MHz、tick 100 Hz（10000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×16 B、负载 27 %、看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-07-068 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-07-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：HIL 在环测试在延迟、功耗与负载间的权衡

跨平台移植检查（R06-SW-07-068）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从选型看，R06-SW-07-068 认为 HIL 在环测试 适合 排错 场景的前提是 pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行；条件变化需重算 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 余量。

- R06-SW-07-068 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + time.monotonic_ns + GPIO21/WDI | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | watchdog、SIGALRM 与 watchdog.Observer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-068 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 回归 time.monotonic_ns 与 OSError: [Errno 16] Device or resource busy。

- 兼容提醒（R06-SW-07-068）：核对 GPIO21/WDI 复用、watchdog/psutil 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：HIL 在环测试的看门狗与故障安全

若 HIL 在环测试 的 看门狗与故障安全 涉及临界区，R06-SW-07-068 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。在 R06-SW-07-068 中，time.monotonic_ns 调用后必须检查返回值；失败按 OSError: [Errno 16] Device or resource busy 分支记录 psutil 与 GPIO21/WDI 状态。

- 可复现步骤（R06-SW-07-068）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-07-068 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO21/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 watchdog、psutil，调用 time.monotonic_ns 并立即读回。
4. 以 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 GPIO21/WDI 波形或日志与 watchdog.Observer 输出，按 R06-SW-07-068 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
5. 注入 OSError: [Errno 16] Device or resource busy 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-068）。

- 主代码示例（R06-SW-07-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-07-068 | HIL 在环测试 | 看门狗与故障安全 | 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 100
PRIO_USER = 2
QUEUE_LEN = 8
ITEM_B = 16

def setup():
    # reg=watchdog reg2=psutil pin=GPIO21/WDI irq=SIGALRM；time.monotonic_ns / watchdog.Observer
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：OSError: [Errno 16] Device or resource busy / TimeoutError；栈余 768 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-07-068", "pin", "GPIO21/WDI", "prio", prio, "q_bytes", q_bytes, "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-07-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-068 台架/跟踪检查：HIL 在环测试 / 看门狗与故障安全
# 期望：看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz；watchdog 读回与写入一致，GPIO21/WDI 波形/电平正常
# 若失败：先查 psutil 状态位、OSError: [Errno 16] Device or resource busy 与 TimeoutError，再记录 3 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-SW-07-068 batch=SW-07 topic=rtos pin=GPIO21/WDI irq=SIGALRM tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 调试 R06-SW-07-068：HIL 在环测试 在 排错 模式出现 TimeoutError；核对时钟、优先级与 GPIO21/WDI 电平，读回 watchdog/psutil 发现 time.monotonic_ns 配置与预期不符，改为 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 后通过。

## 知识点 5：从SIGALRM查HIL 在环测试的看门狗与故障安全异常

对 HIL 在环测试 的 看门狗与故障安全 看门狗复位，R06-SW-07-068 保存复位源寄存器与心跳位图，定位未喂狗的任务。当 HIL 在环测试 读数跳动或任务异常，R06-SW-07-068 优先检查去耦与地回流，再核对 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 是否越界。

- R06-SW-07-068 的故障与错误索引：

| 症状/错误线索（R06-SW-07-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO21/WDI 复用、时钟未起、watchdog 未使能 | 读回 watchdog 与 psutil，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 16] Device or resource busy | 优先级/栈/超时配置或远端错误 | 查 SIGALRM 计数、GPIO21/WDI 波形与 time.monotonic_ns 返回值 | 修正配置、栈大小或超时 |
| TimeoutError | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-068 的边界测试覆盖 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 与 OSError: [Errno 16] Device or resource busy / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-068）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 OSError: [Errno 16] Device or resource busy 与 TimeoutError；修复前后写回复盘表。

## 知识点 6：测量记录：看门狗与故障安全在HIL 在环测试上的表现

复核 HIL 在环测试 的 看门狗与故障安全 时，R06-SW-07-068 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。对 HIL 在环测试 的 看门狗与故障安全 做稳定性测试，R06-SW-07-068 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-07-068 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 16] Device or resource busy | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-068 的数值口径为 calculated，在 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 GPIO21/WDI 与 psutil。

## 知识点 7：HIL 在环测试的看门狗与故障安全归档与下一步

面向后续维护，R06-SW-07-068 在文档中写明 watchdog 的敏感位、GPIO21/WDI 的复用冲突与 OSError: [Errno 16] Device or resource busy 的恢复步骤。量产前复核 HIL 在环测试，R06-SW-07-068 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-07-068 交付前逐项勾选：
- [ ] 确认 HIL 在环测试 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-07-068 已归档。
- [ ] 核对 R06-SW-07-068 的 GPIO21/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 watchdog 与 psutil，确认 time.monotonic_ns 调用成功且无 OSError: [Errno 16] Device or resource busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-068 的 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 27% 与异常注入、TimeoutError 注入。
- [ ] 保存 R06-SW-07-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-068）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HIL 在环测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-068）

> 以下链接把 R06-SW-07-068 中的 HIL 在环测试 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P 中断与嵌套：中断控制器与中断响应（排错）](/docs/hardware/r06-hw03-irq-priority-nesting/157-isr-priority-08-02-nvic-priority-group)（硬件开发 · HW-03）
- [核间通信故障排障路线：学习计划与面试复盘（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/034-concurrency-05-20-study-plan-interview)（课程路线 · CR-09）
- [GD32F4 FreeRTOS 移植：跨系列移植差异（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/009-rtos-kernel-01-18-cross-series-port-diff)（芯片专栏 · CH-06）
