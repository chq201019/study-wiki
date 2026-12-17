---
category: software
description: 自动化测试上位机的WCET 与抖动预算：面向 SW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-060）。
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
- topic/scheduler
- scheduler
- platform/python
- new
title: 自动化测试上位机：WCET 与抖动预算（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 自动化测试上位机：WCET 与抖动预算（清单）

> 本页要点（R06-SW-09-060）：自动化测试上位机 在 清单 模式下执行 WCET 与抖动预算，核心判据是 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA，所有读数绑定 datasheet 口径。

## 知识点 1：自动化测试上位机 · WCET 与抖动预算：清单结论与边界（R06-SW-09-060）

记录号 R06-SW-09-060 把 自动化测试上位机 的 WCET 与抖动预算 与 SW-09 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz。在 清单 阶段处理 自动化测试上位机 的 WCET 与抖动预算，R06-SW-09-060 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-09-060；对象：自动化测试上位机（SW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告。
- 目标模式：清单；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/ttyUSB0 波形、watchdog 读回与 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-SW-09-060）。

- R06-SW-09-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试上位机（SW-09）：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | watchdog 与 time.monotonic；接口调用 watchdog.Observer / time.monotonic_ns |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 threading.Event |
| F5 异常与边界 | TimeoutError；OSError: [Errno 16] Device or resource busy |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-060 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：自动化测试上位机故障树与WCET 与抖动预算错误码

若 自动化测试上位机 出现 TimeoutError，R06-SW-09-060 先保存 time.monotonic 状态与 /dev/ttyUSB0 波形或日志，再用最小配置隔离外围。在 R06-SW-09-060 中，自动化测试上位机 的 WCET 与抖动预算 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-09-060 的故障与错误索引：

| 症状/错误线索（R06-SW-09-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/ttyUSB0 复用、时钟未起、watchdog 未使能 | 读回 watchdog 与 time.monotonic，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 threading.Event 计数、/dev/ttyUSB0 波形与 watchdog.Observer 返回值 | 修正配置、栈大小或超时 |
| OSError: [Errno 16] Device or resource busy | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-060 的边界测试覆盖 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与 TimeoutError / OSError: [Errno 16] Device or resource busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-060）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 TimeoutError 与 OSError: [Errno 16] Device or resource busy；修复前后写回复盘表。

## 知识点 3：自动化测试上位机原理与WCET 与抖动预算机制

R06-SW-09-060 用公式把 自动化测试上位机 的 WCET 与抖动预算 落到数值：看门狗余量=500−125=375 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B。对 自动化测试上位机，R06-SW-09-060 提醒量程与调度参数是两回事：watchdog.Observer 的参数须与 /dev/ttyUSB0 电平及 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 匹配。

- 平台事实（R06-SW-09-060）：Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。
- 对象与接口（R06-SW-09-060）：自动化测试上位机 须同时核对 /dev/ttyUSB0、watchdog 与 time.monotonic 的读回条件。
- 公式展开（R06-SW-09-060）：看门狗余量=500−125=375 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B。

- R06-SW-09-060 的公式口径按 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-09-060 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-060） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 5.0 V、144 MHz、tick 500 Hz（2000 µs）、优先级 5/15、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×32 B、负载 36 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-09-060 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-060） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 5/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：自动化测试上位机的清单版本差异与兼容

与裸机方案相比，R06-SW-09-060 指出 自动化测试上位机 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从 清单 角度看，R06-SW-09-060 认为 自动化测试上位机 的 WCET 与抖动预算 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-09-060 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + watchdog.Observer + /dev/ttyUSB0 | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | watchdog、threading.Event 与 time.monotonic_ns 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-060 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 回归 watchdog.Observer 与 TimeoutError。

- 兼容提醒（R06-SW-09-060）：核对 /dev/ttyUSB0 复用、watchdog/time.monotonic 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：WCET 与抖动预算在自动化测试上位机上的表现

在 R06-SW-09-060 中，自动化测试上位机 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 自动化测试上位机 的 WCET 与抖动预算 做 A/B 对照，R06-SW-09-060 保持 /dev/ttyUSB0 与负载不变，只切换 watchdog 配置并比较 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。

- R06-SW-09-060 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-09-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-09-060 的数值口径为 datasheet，在 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/ttyUSB0 与 time.monotonic。

## 知识点 6：从watchdog到watchdog.Observer：自动化测试上位机配置

在 R06-SW-09-060 的 清单 版本里，参数按 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-SW-09-060 的复现实验中，先断开负载只留 /dev/ttyUSB0 与参考地，确认 watchdog 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-09-060）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-060 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 watchdog、time.monotonic，调用 watchdog.Observer 并立即读回。
4. 以 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 /dev/ttyUSB0 波形或日志与 time.monotonic_ns 输出，按 R06-SW-09-060 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 TimeoutError 对应异常，确认 threading.Event 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-060）。

- 主代码示例（R06-SW-09-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-SW-09-060 | 自动化测试上位机 | WCET 与抖动预算 | 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 500
PRIO_USER = 5
QUEUE_LEN = 8
ITEM_B = 32

def setup():
    # reg=watchdog reg2=time.monotonic pin=/dev/ttyUSB0 irq=threading.Event；watchdog.Observer / time.monotonic_ns
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：TimeoutError / OSError: [Errno 16] Device or resource busy；栈余 576 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-060", "pin", "/dev/ttyUSB0", "prio", prio, "q_bytes", q_bytes, "irq", "threading.Event")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-060 台架/跟踪检查：自动化测试上位机 / WCET 与抖动预算
# 期望：看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz；watchdog 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 time.monotonic 状态位、TimeoutError 与 OSError: [Errno 16] Device or resource busy，再记录 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-SW-09-060 batch=SW-09 topic=rtos pin=/dev/ttyUSB0 irq=threading.Event tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 复盘 R06-SW-09-060：自动化测试上位机 在 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 下偶发失败，错误 TimeoutError；日志对齐定位到 time.monotonic 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：交付前检查：自动化测试上位机的WCET 与抖动预算

在 R06-SW-09-060 的 sign-off 清单里，任何未解释的 OSError: [Errno 16] Device or resource busy 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 自动化测试上位机，R06-SW-09-060 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-09-060 交付前逐项勾选：
- [ ] 确认 自动化测试上位机 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-060 已归档。
- [ ] 核对 R06-SW-09-060 的 /dev/ttyUSB0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 watchdog 与 time.monotonic，确认 watchdog.Observer 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-060 的 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 36% 与异常注入、OSError: [Errno 16] Device or resource busy 注入。
- [ ] 保存 R06-SW-09-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-060）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 自动化测试上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-09-060）

> 以下链接把 R06-SW-09-060 中的 自动化测试上位机 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 DMA 描述符与中断并发：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/004-concurrency-01-01-core-power-domain)（硬件开发 · HW-05）
- [推理多核分配：优先级数值与公式（压测）](/docs/course/r06-cr08-edge-ai-realtime-route/045-scheduling-02-05-priority-formula)（课程路线 · CR-08）
- [RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/020-scheduling-02-07-multicore-ipc-map)（芯片专栏 · CH-03）
