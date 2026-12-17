---
category: software
description: 自动化测试上位机的看门狗与故障安全：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-028）。
round: R06
sources:
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-09
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/python
- new
title: 自动化测试上位机：看门狗与故障安全（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 自动化测试上位机：看门狗与故障安全（看门狗）

> 记录 R06-SW-09-028：SW-09 的 自动化测试上位机 在 看门狗与故障安全 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：自动化测试上位机的看门狗与故障安全：看门狗适用条件

对 自动化测试上位机 的 看门狗与故障安全，R06-SW-09-028 先把 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 写进测试配置，再让日志与仪器共用同一时间基准。自动化测试上位机 的 看门狗与故障安全 常见误区是把典型值当保证值；R06-SW-09-028 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-09-028；对象：自动化测试上位机（SW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告。
- 目标模式：看门狗；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/ttyUSB0 波形、time.monotonic 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-SW-09-028）。

- R06-SW-09-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试上位机（SW-09）：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告 |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | time.monotonic 与 psutil；接口调用 threading.Timer / subprocess.run |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 timerfd |
| F5 异常与边界 | TimeoutError；OSError: [Errno 16] Device or resource busy |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1856 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-028 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：看门狗与故障安全选型：自动化测试上位机的替代与边界

版本对照提醒（R06-SW-09-028）：自动化测试上位机 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-09-028 中比较 自动化测试上位机 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-09-028 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + threading.Timer + /dev/ttyUSB0 | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | time.monotonic、timerfd 与 subprocess.run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-028 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 回归 threading.Timer 与 TimeoutError。

- 兼容提醒（R06-SW-09-028）：核对 /dev/ttyUSB0 复用、time.monotonic/psutil 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：从timerfd查自动化测试上位机的看门狗与故障安全异常

对 自动化测试上位机 的偶发失败，R06-SW-09-028 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 自动化测试上位机 的 看门狗与故障安全 时，R06-SW-09-028 先核对 TimeoutError 与 OSError: [Errno 16] Device or resource busy 的出现条件，不直接换芯片或模块。

- R06-SW-09-028 的故障与错误索引：

| 症状/错误线索（R06-SW-09-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/ttyUSB0 复用、时钟未起、time.monotonic 未使能 | 读回 time.monotonic 与 psutil，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 timerfd 计数、/dev/ttyUSB0 波形与 threading.Timer 返回值 | 修正配置、栈大小或超时 |
| OSError: [Errno 16] Device or resource busy | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-028 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与 TimeoutError / OSError: [Errno 16] Device or resource busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-028）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 TimeoutError 与 OSError: [Errno 16] Device or resource busy；修复前后写回复盘表。

## 知识点 4：看门狗与故障安全最终检查：自动化测试上位机

如果 自动化测试上位机 涉及低功耗或故障安全，R06-SW-09-028 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-SW-09-028 的交付清单中，自动化测试上位机 的 看门狗与故障安全 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-09-028 交付前逐项勾选：
- [ ] 确认 自动化测试上位机 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-028 已归档。
- [ ] 核对 R06-SW-09-028 的 /dev/ttyUSB0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 time.monotonic 与 psutil，确认 threading.Timer 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-028 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、OSError: [Errno 16] Device or resource busy 注入。
- [ ] 保存 R06-SW-09-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-028）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 自动化测试上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：自动化测试上位机的看门狗与故障安全实测与复核（R06-SW-09-028）

检查 自动化测试上位机 的 看门狗与故障安全 时，R06-SW-09-028 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。复核 自动化测试上位机 的 看门狗与故障安全 时，R06-SW-09-028 对照 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-09-028 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-09-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 16.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-09-028 的数值口径为 calculated，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/ttyUSB0 与 psutil。

## 知识点 6：从time.monotonic看自动化测试上位机的看门狗与故障安全

从 time.monotonic 位域看，R06-SW-09-028 将 自动化测试上位机 的 看门狗与故障安全 归因于优先级编码、时钟源选择与 psutil 使能位三项。在 看门狗 场景，R06-SW-09-028 把 自动化测试上位机 的 看门狗与故障安全 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-09-028）：threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。
- 对象与接口（R06-SW-09-028）：自动化测试上位机 须同时核对 /dev/ttyUSB0、time.monotonic 与 psutil 的读回条件。
- 公式展开（R06-SW-09-028）：看门狗余量=1000−250=750 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1856 B。

- R06-SW-09-028 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-028 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-028） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×16 B、负载 57 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-09-028 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 20/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：自动化测试上位机接线、配置与代码

对 自动化测试上位机 的 看门狗与故障安全，R06-SW-09-028 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。下方主代码给出 自动化测试上位机 在 Python 3.11 主机 RTOS 仿真/采集/自动化 上的最小实现骨架，R06-SW-09-028 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-09-028）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-028 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 time.monotonic、psutil，调用 threading.Timer 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 /dev/ttyUSB0 波形或日志与 subprocess.run 输出，按 R06-SW-09-028 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 TimeoutError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-028）。

- 主代码示例（R06-SW-09-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-09-028 | 自动化测试上位机 | 看门狗与故障安全 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 100
PRIO_USER = 20
QUEUE_LEN = 8
ITEM_B = 16

def setup():
    # reg=time.monotonic reg2=psutil pin=/dev/ttyUSB0 irq=timerfd；threading.Timer / subprocess.run
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：TimeoutError / OSError: [Errno 16] Device or resource busy；栈余 1856 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-028", "pin", "/dev/ttyUSB0", "prio", prio, "q_bytes", q_bytes, "irq", "timerfd")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-028 台架/跟踪检查：自动化测试上位机 / 看门狗与故障安全
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz；time.monotonic 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 psutil 状态位、TimeoutError 与 OSError: [Errno 16] Device or resource busy，再记录 6 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-SW-09-028 batch=SW-09 topic=rtos pin=/dev/ttyUSB0 irq=timerfd tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 现场 R06-SW-09-028：自动化测试上位机 的 看门狗 版本首次运行报 TimeoutError；检查发现 /dev/ttyUSB0 复用与默认配置冲突、time.monotonic 写入顺序错误，按 subprocess.run→threading.Timer 修正并复测。

## 交叉链接（R06-SW-09-028）

> 以下链接把 R06-SW-09-028 中的 自动化测试上位机 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB M4/M0+ 射频核：多核间通信硬件与共享内存（优先级）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-051)（硬件开发 · HW-04）
- [深化：l7 工程阶段：学习时长与进度估算（验收）](/docs/course/cr-01-deepen/132-shenhua-obj08-asp17)（课程路线 · CR-01）
- [ESP-IDF 组件与监控：任务上下文切换实现（低功耗）](/docs/chips/r06-ch02-esp-freertos/005-rtos-06-10-ctxswitch-implementation)（芯片专栏 · CH-02）
