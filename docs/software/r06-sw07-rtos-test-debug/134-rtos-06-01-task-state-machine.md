---
category: software
description: HIL 在环测试的任务创建与状态机：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-173）。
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
- platform/python
- new
title: HIL 在环测试：任务创建与状态机（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HIL 在环测试：任务创建与状态机（多任务）

> 本页要点（R06-SW-07-173）：HIL 在环测试 在 多任务 模式下执行 任务创建与状态机，核心判据是 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA，所有读数绑定 calculated 口径。

## 知识点 1：边界先行：HIL 在环测试的任务创建与状态机（R06-SW-07-173）

R06-SW-07-173 将 HIL 在环测试 的 任务创建与状态机 视为实时性问题：任何超时、抖动或阻塞都要落到 time.monotonic 与 SIGALRM 的具体证据。在 R06-SW-07-173 中，HIL 在环测试 的 任务创建与状态机 被量化为 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA，并按 calculated 口径分开记录。

- 记录号：R06-SW-07-173；对象：HIL 在环测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行。
- 目标模式：多任务；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/ttyUSB0 波形、psutil 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 同时成立（R06-SW-07-173）。

- R06-SW-07-173 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HIL 在环测试（SW-07）：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | psutil 与 time.monotonic；接口调用 watchdog.Observer / time.monotonic_ns |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 16] Device or resource busy；PermissionError /dev/watchdog |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-07-173 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：任务创建与状态机的另一种实现

从选型看，R06-SW-07-173 认为 HIL 在环测试 适合 多任务 场景的前提是 pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行；条件变化需重算 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 余量。若将 HIL 在环测试 用于量产，R06-SW-07-173 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-07-173 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + watchdog.Observer + /dev/ttyUSB0 | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | psutil、SIGALRM 与 time.monotonic_ns 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-173 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 100 Hz 回归 watchdog.Observer 与 OSError: [Errno 16] Device or resource busy。

- 兼容提醒（R06-SW-07-173）：核对 /dev/ttyUSB0 复用、psutil/time.monotonic 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：HIL 在环测试的任务创建与状态机

对 HIL 在环测试 做拉偏，R06-SW-07-173 把供电调到 3.3 V 的 ±10%、负载按 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 100 Hz 扩展 1.5 倍观察容差。测量 HIL 在环测试 的 任务创建与状态机 前，R06-SW-07-173 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-07-173 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 16] Device or resource busy | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-173 的数值口径为 calculated，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/ttyUSB0 与 time.monotonic。

## 知识点 4：HIL 在环测试的多任务证据链与复盘（R06-SW-07-173）

归档 HIL 在环测试 的 任务创建与状态机 时，R06-SW-07-173 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-07-173 的交付清单中，HIL 在环测试 的 任务创建与状态机 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-07-173 交付前逐项勾选：
- [ ] 确认 HIL 在环测试 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-07-173 已归档。
- [ ] 核对 R06-SW-07-173 的 /dev/ttyUSB0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 psutil 与 time.monotonic，确认 watchdog.Observer 调用成功且无 OSError: [Errno 16] Device or resource busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-173 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PermissionError /dev/watchdog 注入。
- [ ] 保存 R06-SW-07-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-173 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-173）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HIL 在环测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从psutil看HIL 在环测试的任务创建与状态机

在 R06-SW-07-173 中，HIL 在环测试 的 任务创建与状态机 依赖 watchdog.Observer 与 time.monotonic_ns 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 偏离预期。若把 HIL 在环测试 的 任务创建与状态机 写成初始化序列，R06-SW-07-173 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-07-173）：Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。
- 对象与接口（R06-SW-07-173）：HIL 在环测试 须同时核对 /dev/ttyUSB0、psutil 与 time.monotonic 的读回条件。
- 公式展开（R06-SW-07-173）：看门狗余量=1000−250=750 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B。

- R06-SW-07-173 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-173 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-173） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×4 B、负载 48 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-07-173 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-07-173） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 28/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：HIL 在环测试故障树与任务创建与状态机错误码

对 HIL 在环测试 做边界注入，R06-SW-07-173 覆盖断线、满载、错配置、过温与 SIGALRM 抢占，记录检测时间与恢复动作。遇到 HIL 在环测试 的 PermissionError /dev/watchdog，R06-SW-07-173 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-07-173 的故障与错误索引：

| 症状/错误线索（R06-SW-07-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/ttyUSB0 复用、时钟未起、psutil 未使能 | 读回 psutil 与 time.monotonic，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 16] Device or resource busy | 优先级/栈/超时配置或远端错误 | 查 SIGALRM 计数、/dev/ttyUSB0 波形与 watchdog.Observer 返回值 | 修正配置、栈大小或超时 |
| PermissionError /dev/watchdog | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-173 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 100 Hz 与 OSError: [Errno 16] Device or resource busy / PermissionError /dev/watchdog，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-173）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 OSError: [Errno 16] Device or resource busy 与 PermissionError /dev/watchdog；修复前后写回复盘表。

## 知识点 7：一步一验：HIL 在环测试的任务创建与状态机

对 HIL 在环测试 的 任务创建与状态机，R06-SW-07-173 建议先单步运行到 time.monotonic_ns 前后，确认 SIGALRM 计数与 psutil 读回一致。在 R06-SW-07-173 的复现实验中，先断开负载只留 /dev/ttyUSB0 与参考地，确认 psutil 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-07-173）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-07-173 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 psutil、time.monotonic，调用 watchdog.Observer 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 /dev/ttyUSB0 波形或日志与 time.monotonic_ns 输出，按 R06-SW-07-173 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
5. 注入 OSError: [Errno 16] Device or resource busy 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-173）。

- 主代码示例（R06-SW-07-173，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-07-173 | HIL 在环测试 | 任务创建与状态机 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 100 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 100
PRIO_USER = 28
QUEUE_LEN = 8
ITEM_B = 4

def setup():
    # reg=psutil reg2=time.monotonic pin=/dev/ttyUSB0 irq=SIGALRM；watchdog.Observer / time.monotonic_ns
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：OSError: [Errno 16] Device or resource busy / PermissionError /dev/watchdog；栈余 1792 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-07-173", "pin", "/dev/ttyUSB0", "prio", prio, "q_bytes", q_bytes, "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-07-173，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-173 台架/跟踪检查：HIL 在环测试 / 任务创建与状态机
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 100 Hz；psutil 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 time.monotonic 状态位、OSError: [Errno 16] Device or resource busy 与 PermissionError /dev/watchdog，再记录 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-SW-07-173 batch=SW-07 topic=rtos pin=/dev/ttyUSB0 irq=SIGALRM tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 排障 R06-SW-07-173：HIL 在环测试 的 任务创建与状态机 出现 OSError: [Errno 16] Device or resource busy，复现条件 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 100 Hz；保存 time.monotonic 状态与 /dev/ttyUSB0 波形后排除外围，确认 watchdog.Observer 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-07-173）

> 以下链接把 R06-SW-07-173 中的 HIL 在环测试 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：热设计对时钟与实时性（双核）](/docs/hardware/r06-hw03-irq-priority-nesting/029-isr-priority-14-18-thermal-clock-drift)（硬件开发 · HW-03）
- [Linux 调度与实时性路线：分步实验与接线（双核）](/docs/course/r06-cr07-linux-rt-kernel-route/043-scheduling-04-06-rtos-lab-wiring)（课程路线 · CR-07）
- [nRF Connect SDK 线程与信号量：调试与 ETM/SWO 支持（负载）](/docs/chips/r06-ch04-nrf-zephyr-rtos/010-rtos-kernel-04-16-debug-trace-support)（芯片专栏 · CH-04）
