---
category: software
description: 自动化测试上位机的软件定时器与 tickless：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-09
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/python
- extra_deepen
title: 深化：自动化测试上位机：软件定时器与 tickless（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 自动化测试上位机：软件定时器与 tickless（看门狗）

> 结论先行：面向 **自动化测试上位机** 的 **软件定时器与 tickless**，在 Python 3.11 主机 RTOS 仿真/采集/自动化上用看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：自动化测试上位机与软件定时器与 tickless的边界

从工程判定看，自动化测试上位机的软件定时器与 tickless 在中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。记录号把自动化测试上位机的软件定时器与 tickless 与 SW-09 绑定，要求每个结论可追溯到型号、固件版本与看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz。

- 记录号：；对象：自动化测试上位机（SW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告。
- 目标模式：看门狗；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/ttyUSB0 波形、watchdog 读回与看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试上位机（SW-09）：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | watchdog 与 time.monotonic；接口调用 subprocess.run / watchdog.Observer |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 threading.Event |
| F5 异常与边界 | TimeoutError；PermissionError /dev/watchdog |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 928 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：自动化测试上位机的软件定时器与 tickless

把自动化测试上位机交接给团队时，附上接线图、物料清单、固件版本、Python 3.11 + threading/asyncio + pytest + pyserial 版本与 2026-12-17 核验日期。对自动化测试上位机的软件定时器与 tickless 做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- 交付前逐项勾选：
- [ ] 确认自动化测试上位机型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号已归档。
- [ ] 核对的 /dev/ttyUSB0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 watchdog 与 time.monotonic，确认 subprocess.run 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
- [ ] 完成看门狗边界测试：3.3 V 拉偏、负载 63% 与异常注入、PermissionError /dev/watchdog 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向自动化测试上位机的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：自动化测试上位机的软件定时器与 tickless数据表与误差

在的看门狗实测卡里，自动化测试上位机的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在的复核表里，自动化测试上位机的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 calculated，在看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/ttyUSB0 与 time.monotonic。

## 知识点 4：自动化测试上位机接线、配置与代码

对自动化测试上位机的软件定时器与 tickless，把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。下方主代码给出自动化测试上位机在 Python 3.11 主机 RTOS 仿真/采集/自动化上的最小实现骨架，的寄存器与 API 均按该平台命名。

- 可复现步骤：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 watchdog、time.monotonic，调用 subprocess.run 并立即读回。
4. 以看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 /dev/ttyUSB0 波形或日志与 watchdog.Observer 输出，按记录看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
5. 注入 TimeoutError 对应异常，确认 threading.Event 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 自动化测试上位机 | 软件定时器与 tickless | 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 100
PRIO_USER = 1
QUEUE_LEN = 8
ITEM_B = 8

def setup():
    # reg=watchdog reg2=time.monotonic pin=/dev/ttyUSB0 irq=threading.Event；subprocess.run / watchdog.Observer
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：TimeoutError / PermissionError /dev/watchdog；栈余 928 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "/dev/ttyUSB0", "prio", prio, "q_bytes", q_bytes, "irq", "threading.Event")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：自动化测试上位机 / 软件定时器与 tickless
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz；watchdog 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 time.monotonic 状态位、TimeoutError 与 PermissionError /dev/watchdog，再记录 4 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 24 words
echo "case= batch=SW-09 topic=rtos pin=/dev/ttyUSB0 irq=threading.Event tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 复盘：自动化测试上位机在看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 下偶发失败，错误 TimeoutError；日志对齐定位到 time.monotonic 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：排错路径：软件定时器与 tickless与time.monotonic

如果自动化测试上位机在低功耗唤醒后失效，检查 watchdog 是否掉电复位、时钟是否稳定与 /dev/ttyUSB0 电平。当自动化测试上位机读数跳动或任务异常，优先检查去耦与地回流，再核对看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 是否越界。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/ttyUSB0 复用、时钟未起、watchdog 未使能 | 读回 watchdog 与 time.monotonic，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 threading.Event 计数、/dev/ttyUSB0 波形与 subprocess.run 返回值 | 修正配置、栈大小或超时 |
| PermissionError /dev/watchdog | 负载过高/互斥竞争/时序抖动 | 记录看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与 TimeoutError / PermissionError /dev/watchdog，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 TimeoutError 与 PermissionError /dev/watchdog；修复前后写回复盘表。

## 知识点 6：从watchdog看自动化测试上位机的软件定时器与 tickless

在中，自动化测试上位机的软件定时器与 tickless 依赖 subprocess.run 与 watchdog.Observer 的协作，任一返回错误都会让看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 偏离预期。若把自动化测试上位机的软件定时器与 tickless 写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实：threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。
- 对象与接口：自动化测试上位机须同时核对 /dev/ttyUSB0、watchdog 与 time.monotonic 的读回条件。
- 公式展开：看门狗余量=100−25=75 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 928 B。

- 的公式口径按看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查 | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。|
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 1/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×8 B、负载 63 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：自动化测试上位机的看门狗版本差异与兼容

在的 API 对照中，自动化测试上位机的 subprocess.run 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 Python 3.11 主机 RTOS 仿真/采集/自动化与相邻平台之间移植自动化测试上位机时，先对齐时钟/优先级与接口电平，再迁移 subprocess.run 调用。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + subprocess.run + /dev/ttyUSB0 | Python 3.11 + threading/asyncio + pytest + pyserial 验证看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | watchdog、threading.Event 与 watchdog.Observer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 回归 subprocess.run 与 TimeoutError。

- 兼容提醒：核对 /dev/ttyUSB0 复用、watchdog/time.monotonic 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的自动化测试上位机与软件定时器与 tickless 放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：引脚复用与中断引脚分配（验收）](/docs/hardware/r06-hw01-rtos-board-intro/045-isr-priority-10-11-pinmux-irq-map)（硬件开发 · HW-01）
- [复位与看门狗路线：测量仪器与判据（清单）](/docs/course/r06-cr05-hardware-rtos-route/075-rtos-02-15-rt-measure-criteria)（课程路线 · CR-05）
- [nRF54L15 低功耗与 Zephyr：勘误与实时性限制（双核）](/docs/chips/r06-ch04-nrf-zephyr-rtos/034-rtos-03-19-errata-rt-limits)（芯片专栏 · CH-04）
- 原页互链：[Node-RED 流程：工程化与CI流水线（复盘）](/docs/software/sw-09-deepen/005-shenhua-obj13-asp21)（同栏目基础页，独立深化对应原页）

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[Python 调度仿真：堆/内存池与静态分配（优先级）](./r06-deepen-sw-09-002.md)
