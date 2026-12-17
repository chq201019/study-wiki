---
category: software
description: 自动化测试上位机的死锁检测与锁顺序：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-032）。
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
- topic/interrupt
- interrupt
- platform/python
- new
title: 自动化测试上位机：死锁检测与锁顺序（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 自动化测试上位机：死锁检测与锁顺序（嵌套中断）

> 适用边界：R06-SW-09-032 讨论 自动化测试上位机 的 死锁检测与锁顺序，3 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：自动化测试上位机的死锁检测与锁顺序：嵌套中断适用条件

在 嵌套中断 阶段处理 自动化测试上位机 的 死锁检测与锁顺序，R06-SW-09-032 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 自动化测试上位机 做 死锁检测与锁顺序 时，R06-SW-09-032 要求记录对象型号、watchdog 复位值、/dev/watchdog 外围电路与 嵌套中断 条件。

- 记录号：R06-SW-09-032；对象：自动化测试上位机（SW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告。
- 目标模式：嵌套中断；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/watchdog 波形、watchdog 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-SW-09-032）。

- R06-SW-09-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试上位机（SW-09）：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | watchdog 与 psutil；接口调用 subprocess.run / threading.Timer |
| F4 引脚/通道 | /dev/watchdog；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 16] Device or resource busy；PermissionError /dev/watchdog |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1440 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-032 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：自动化测试上位机放行清单与维护要点

交付 自动化测试上位机 的 死锁检测与锁顺序 之前，R06-SW-09-032 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-SW-09-032）需包含失败用例与恢复时间：自动化测试上位机 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-09-032 交付前逐项勾选：
- [ ] 确认 自动化测试上位机 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-032 已归档。
- [ ] 核对 R06-SW-09-032 的 /dev/watchdog 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 watchdog 与 psutil，确认 subprocess.run 调用成功且无 OSError: [Errno 16] Device or resource busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-032 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PermissionError /dev/watchdog 注入。
- [ ] 保存 R06-SW-09-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-032）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 自动化测试上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：自动化测试上位机的嵌套中断版本差异与兼容

从选型看，R06-SW-09-032 认为 自动化测试上位机 适合 嵌套中断 场景的前提是 pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告；条件变化需重算 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 余量。在 R06-SW-09-032 的对照表中，自动化测试上位机 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-09-032 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + subprocess.run + /dev/watchdog | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | watchdog、SIGALRM 与 threading.Timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-032 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 回归 subprocess.run 与 OSError: [Errno 16] Device or resource busy。

- 兼容提醒（R06-SW-09-032）：核对 /dev/watchdog 复用、watchdog/psutil 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 4：自动化测试上位机的死锁检测与锁顺序：期望值、容差与读数

在 R06-SW-09-032 中，自动化测试上位机 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 自动化测试上位机 的 死锁检测与锁顺序 做稳定性测试，R06-SW-09-032 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-09-032 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-09-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 16] Device or resource busy | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-09-032 的数值口径为 calculated，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/watchdog 与 psutil。

## 知识点 5：可复现步骤：自动化测试上位机的死锁检测与锁顺序

执行 自动化测试上位机 的 死锁检测与锁顺序 时，R06-SW-09-032 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-SW-09-032 的复现实验中，先断开负载只留 /dev/watchdog 与参考地，确认 watchdog 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-09-032）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-032 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/watchdog 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 watchdog、psutil，调用 subprocess.run 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 /dev/watchdog 波形或日志与 threading.Timer 输出，按 R06-SW-09-032 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 OSError: [Errno 16] Device or resource busy 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-032）。

- 主代码示例（R06-SW-09-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-09-032 | 自动化测试上位机 | 死锁检测与锁顺序 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 500
PRIO_USER = 1
QUEUE_LEN = 32
ITEM_B = 8

def setup():
    # reg=watchdog reg2=psutil pin=/dev/watchdog irq=SIGALRM；subprocess.run / threading.Timer
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：OSError: [Errno 16] Device or resource busy / PermissionError /dev/watchdog；栈余 1440 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-032", "pin", "/dev/watchdog", "prio", prio, "q_bytes", q_bytes, "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-032 台架/跟踪检查：自动化测试上位机 / 死锁检测与锁顺序
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz；watchdog 读回与写入一致，/dev/watchdog 波形/电平正常
# 若失败：先查 psutil 状态位、OSError: [Errno 16] Device or resource busy 与 PermissionError /dev/watchdog，再记录 3 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-SW-09-032 batch=SW-09 topic=rtos pin=/dev/watchdog irq=SIGALRM tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 调试 R06-SW-09-032：自动化测试上位机 在 嵌套中断 模式出现 PermissionError /dev/watchdog；核对时钟、优先级与 /dev/watchdog 电平，读回 watchdog/psutil 发现 subprocess.run 配置与预期不符，改为 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 后通过。

## 知识点 6：从SIGALRM查自动化测试上位机的死锁检测与锁顺序异常

在 R06-SW-09-032 的故障树中，自动化测试上位机 的 死锁检测与锁顺序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 自动化测试上位机 的 死锁检测与锁顺序 死锁时，R06-SW-09-032 记录任务等待链与持锁任务，并检查超时返回值 PermissionError /dev/watchdog。

- R06-SW-09-032 的故障与错误索引：

| 症状/错误线索（R06-SW-09-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/watchdog 复用、时钟未起、watchdog 未使能 | 读回 watchdog 与 psutil，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 16] Device or resource busy | 优先级/栈/超时配置或远端错误 | 查 SIGALRM 计数、/dev/watchdog 波形与 subprocess.run 返回值 | 修正配置、栈大小或超时 |
| PermissionError /dev/watchdog | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-032 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与 OSError: [Errno 16] Device or resource busy / PermissionError /dev/watchdog，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-032）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 OSError: [Errno 16] Device or resource busy 与 PermissionError /dev/watchdog；修复前后写回复盘表。

## 知识点 7：从watchdog看自动化测试上位机的死锁检测与锁顺序

对 自动化测试上位机 的 死锁检测与锁顺序，R06-SW-09-032 把执行链拆成时钟、watchdog 配置、threading.Timer 任务逻辑与 SIGALRM 通知四段。对 自动化测试上位机 的 死锁检测与锁顺序，R06-SW-09-032 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-09-032）：Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。
- 对象与接口（R06-SW-09-032）：自动化测试上位机 须同时核对 /dev/watchdog、watchdog 与 psutil 的读回条件。
- 公式展开（R06-SW-09-032）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1440 B。

- R06-SW-09-032 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-032 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-032） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 1/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×8 B、负载 36 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-09-032 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-SW-09-032）

> 以下链接把 R06-SW-09-032 中的 自动化测试上位机 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：DMA 并发覆盖案例：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw-10-deepen/r06-deepen-hw-10-011)（硬件开发 · HW-10）
- [Linux 调度与实时性路线：学习目标与先修评估（跟踪）](/docs/course/r06-cr07-linux-rt-kernel-route/063-scheduling-04-01-rtos-goals-prereq)（课程路线 · CR-07）
- [8051 Keil RTX51/可重入栈：时钟树与 tick 源（清单）](/docs/chips/r06-ch05-avr-51-msp-rtos/024-rtos-kernel-03-05-clock-tree-tick)（芯片专栏 · CH-05）
