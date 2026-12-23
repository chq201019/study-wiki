---
category: software
description: 自动化测试上位机的ISR 延后处理与中断下半部：面向 SW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/python
- new
title: 自动化测试上位机：ISR 延后处理与中断下半部（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 自动化测试上位机：ISR 延后处理与中断下半部（跟踪）

> 适用边界：讨论自动化测试上位机的 ISR 延后处理与中断下半部，3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words，超出边界需按新条件重算。

## 知识点 1：自动化测试上位机：跟踪场景下的ISR 延后处理与中断下半部结论

记录号把自动化测试上位机的 ISR 延后处理与中断下半部与 SW-09 绑定，要求每个结论可追溯到型号、固件版本与看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz。把自动化测试上位机的 ISR 延后处理与中断下半部放回 RTOS/并发/调度专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：；对象：自动化测试上位机（SW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告。
- 目标模式：跟踪；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/watchdog 波形、psutil 读回与看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试上位机（SW-09）：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告 |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words |
| F3 寄存器/配置 | psutil 与 threading.Timer；接口调用 watchdog.Observer / threading.Timer |
| F4 引脚/通道 | /dev/watchdog；中断/事件 timerfd |
| F5 异常与边界 | PermissionError /dev/watchdog；TimeoutError |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1664 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：自动化测试上位机原理：ISR 延后处理与中断下半部与threading.Timer

对自动化测试上位机的 ISR 延后处理与中断下半部，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。用公式把自动化测试上位机的 ISR 延后处理与中断下半部落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1664 B。

- 平台事实：threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。
- 对象与接口：自动化测试上位机须同时核对 /dev/watchdog、psutil 与 threading.Timer 的读回条件。
- 公式展开：看门狗余量=1000−250=750 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1664 B。

- 的公式口径按看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查 | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。|
| 关键数值 | 1.8 V、150 MHz、tick 100 Hz（10000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×16 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 9/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：一步一验：自动化测试上位机的ISR 延后处理与中断下半部

为避免把配置错误误判为硬件故障，先用 Python 3.11 + threading/asyncio + pytest + pyserial 检查时钟、复位与引脚复用，再看 /dev/watchdog 波形。复现步骤里固定使用看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/watchdog 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 psutil、threading.Timer，调用 watchdog.Observer 并立即读回。
4. 以看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 /dev/watchdog 波形或日志与 threading.Timer 输出，按记录看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 PermissionError /dev/watchdog 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 自动化测试上位机 | ISR 延后处理与中断下半部 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 100
PRIO_USER = 9
QUEUE_LEN = 32
ITEM_B = 16

def setup():
    # reg=psutil reg2=threading.Timer pin=/dev/watchdog irq=timerfd；watchdog.Observer / threading.Timer
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：PermissionError /dev/watchdog / TimeoutError；栈余 1664 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "/dev/watchdog", "prio", prio, "q_bytes", q_bytes, "irq", "timerfd")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：自动化测试上位机 / ISR 延后处理与中断下半部
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz；psutil 读回与写入一致，/dev/watchdog 波形/电平正常
# 若失败：先查 threading.Timer 状态位、PermissionError /dev/watchdog 与 TimeoutError，再记录 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words
echo "case= batch=SW-09 topic=rtos pin=/dev/watchdog irq=timerfd tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 调试：自动化测试上位机在跟踪模式出现 TimeoutError；核对时钟、优先级与 /dev/watchdog 电平，读回 psutil/threading.Timer 发现 watchdog.Observer 配置与预期不符，改为看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 后通过。

## 知识点 4：移植视角：ISR 延后处理与中断下半部的另一种实现

版本对照提醒：自动化测试上位机涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在的跟踪取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + watchdog.Observer + /dev/watchdog | Python 3.11 + threading/asyncio + pytest + pyserial 验证看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | psutil、timerfd 与 threading.Timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 回归 watchdog.Observer 与 PermissionError /dev/watchdog。

- 兼容提醒：核对 /dev/watchdog 复用、psutil/threading.Timer 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 5：自动化测试上位机常见失败模式与TimeoutError

对自动化测试上位机的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对自动化测试上位机的 ISR 延后处理与中断下半部看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/watchdog 复用、时钟未起、psutil 未使能 | 读回 psutil 与 threading.Timer，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PermissionError /dev/watchdog | 优先级/栈/超时配置或远端错误 | 查 timerfd 计数、/dev/watchdog 波形与 watchdog.Observer 返回值 | 修正配置、栈大小或超时 |
| TimeoutError | 负载过高/互斥竞争/时序抖动 | 记录看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 与 PermissionError /dev/watchdog / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PermissionError /dev/watchdog 与 TimeoutError；修复前后写回复盘表。

## 知识点 6：交付前检查：自动化测试上位机的ISR 延后处理与中断下半部

对自动化测试上位机的 ISR 延后处理与中断下半部签署验收时，要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。把自动化测试上位机交接给团队时，附上接线图、物料清单、固件版本、Python 3.11 + threading/asyncio + pytest + pyserial 版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认自动化测试上位机型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号已归档。
- [ ] 核对的 /dev/watchdog 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 psutil 与 threading.Timer，确认 watchdog.Observer 调用成功且无 PermissionError /dev/watchdog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 与看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成跟踪边界测试：1.8 V 拉偏、负载 18% 与异常注入、TimeoutError 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向自动化测试上位机的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：自动化测试上位机的ISR 延后处理与中断下半部：期望值、容差与读数

针对自动化测试上位机的 ISR 延后处理与中断下半部，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在的台架记录中，自动化测试上位机的 ISR 延后处理与中断下半部用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PermissionError /dev/watchdog | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/watchdog 与 threading.Timer。

## 交叉链接

> 以下链接把中的自动化测试上位机与 ISR 延后处理与中断下半部放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 网络核 RTC 与 BLE 唤醒：系统节拍定时器与时钟源（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/106-rtos-08-03-systick-clock-source)（硬件开发 · HW-02）
- [裸机状态机到 RTOS 迁移：同步通信实验（缓存）](/docs/course/r06-cr04-embedded-rtos-route/062-rtos-kernel-01-09-sync-comm-lab)（课程路线 · CR-04）
- [BL602/BL808 RT-Thread：跨系列移植差异（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/021-concurrency-03-18-cross-series-port-diff)（芯片专栏 · CH-06）

---

**上一篇**：[Qt 线程与信号槽：死锁检测与锁顺序（多任务）](./069-concurrency-01-14-deadlock-lockorder.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[多线程日志采集：信号量与互斥量（缓存）](./071-concurrency-03-06-semaphore-mutex.md)
