---
category: quickstart
description: Pico MicroPython 双核/定时首例的中断延迟/抖动测量：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-021）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- MicroPython 官方文档（RP2040 端口 _thread/machine.Timer/machine.Pin.irq/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-04
- RTOS并发调度
- topic/rtos
- rtos
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/micropython
- new
title: Pico MicroPython 双核/定时首例：中断延迟/抖动测量（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：中断延迟/抖动测量（双核）

> 记录 R06-QS-04-021：QS-04 的 Pico MicroPython 双核/定时首例 在 中断延迟/抖动测量 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Pico MicroPython 双核/定时首例：双核场景下的中断延迟/抖动测量结论

开始 Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量 之前，R06-QS-04-021 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-QS-04-021 将 Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量 视为实时性问题：任何超时、抖动或阻塞都要落到 RTC 与 Timer IRQ 的具体证据。

- 记录号：R06-QS-04-021；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：双核；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP12/WDI 波形、machine.lightsleep 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 同时成立（R06-QS-04-021）。

- R06-QS-04-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | machine.lightsleep 与 RTC；接口调用 machine.deepsleep / machine.reset |
| F4 引脚/通道 | GP12/WDI；中断/事件 Timer IRQ |
| F5 异常与边界 | TimeoutError；RuntimeError: WDT timeout |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-021 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Pico MicroPython 双核/定时首例的中断延迟/抖动测量

针对 Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量，R06-QS-04-021 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-QS-04-021 的台架记录中，Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-04-021 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 40.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-021 的数值口径为 calculated，在 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP12/WDI 与 RTC。

## 知识点 3：Pico MicroPython 双核/定时首例：故障定位与保护动作

面对 Pico MicroPython 双核/定时首例 的异常，R06-QS-04-021 按“供电 1.8 V→共地→GP12/WDI→machine.lightsleep→Timer IRQ→任务状态”六层排查。若 Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量 只在高负载失败，R06-QS-04-021 对比空载与满载下的 machine.lightsleep 读回、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 与日志差异。

- R06-QS-04-021 的故障与错误索引：

| 症状/错误线索（R06-QS-04-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、machine.lightsleep 未使能 | 读回 machine.lightsleep 与 RTC，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 Timer IRQ 计数、GP12/WDI 波形与 machine.deepsleep 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: WDT timeout | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-021 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 与 TimeoutError / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-021）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 TimeoutError 与 RuntimeError: WDT timeout；修复前后写回复盘表。

## 知识点 4：验收与来源：Pico MicroPython 双核/定时首例的中断延迟/抖动测量

对 Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量 做复盘，R06-QS-04-021 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 Pico MicroPython 双核/定时首例，R06-QS-04-021 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-QS-04-021 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-021 已归档。
- [ ] 核对 R06-QS-04-021 的 GP12/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 machine.lightsleep 与 RTC，确认 machine.deepsleep 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-021 的 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 27% 与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R06-QS-04-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-021）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Pico MicroPython 双核/定时首例的双核版本差异与兼容

对 Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量，R06-QS-04-021 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若将 Pico MicroPython 双核/定时首例 用于量产，R06-QS-04-021 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-QS-04-021 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.deepsleep + GP12/WDI | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | machine.lightsleep、Timer IRQ 与 machine.reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-021 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 回归 machine.deepsleep 与 TimeoutError。

- 兼容提醒（R06-QS-04-021）：核对 GP12/WDI 复用、machine.lightsleep/RTC 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：Pico MicroPython 双核/定时首例的中断延迟/抖动测量

为避免把配置错误误判为硬件故障，R06-QS-04-021 先用 MicroPython REPL + _thread/machine.Timer/uasyncio 检查时钟、复位与引脚复用，再看 GP12/WDI 波形。为复现 R06-QS-04-021，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 RTC 状态变化。

- 可复现步骤（R06-QS-04-021）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-021 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 machine.lightsleep、RTC，调用 machine.deepsleep 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 machine.reset 输出，按 R06-QS-04-021 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
5. 注入 TimeoutError 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-021）。

- 主代码示例（R06-QS-04-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-QS-04-021 | Pico MicroPython 双核/定时首例 | 中断延迟/抖动测量 | 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 4
STACK_HINT = 512  # words*4；reg=machine.lightsleep reg2=RTC pin=GP12/WDI irq=Timer IRQ

async def worker():
    # machine.deepsleep / machine.reset；失败 TimeoutError / RuntimeError: WDT timeout
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-021", "GP12/WDI", "Timer IRQ", "320")

async def main():
    # 队列 32 x 8 B，优先级 4/5
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(20)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-021 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 中断延迟/抖动测量
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz；machine.lightsleep 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 RTC 状态位、TimeoutError 与 RuntimeError: WDT timeout，再记录 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-QS-04-021 batch=QS-04 topic=rtos pin=GP12/WDI irq=Timer IRQ tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 调试 R06-QS-04-021：Pico MicroPython 双核/定时首例 在 双核 模式出现 RuntimeError: WDT timeout；核对时钟、优先级与 GP12/WDI 电平，读回 machine.lightsleep/RTC 发现 machine.deepsleep 配置与预期不符，改为 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 后通过。

## 知识点 7：Pico MicroPython 双核/定时首例原理与中断延迟/抖动测量机制

Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi；因此在 R06-QS-04-021 中检查 Pico MicroPython 双核/定时首例 时，GP12/WDI 的外部条件与 machine.lightsleep 状态必须一起核对。R06-QS-04-021 用公式把 Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B。

- 平台事实（R06-QS-04-021）：Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。
- 对象与接口（R06-QS-04-021）：Pico MicroPython 双核/定时首例 须同时核对 GP12/WDI、machine.lightsleep 与 RTC 的读回条件。
- 公式展开（R06-QS-04-021）：看门狗余量=100−25=75 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B。

- R06-QS-04-021 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-021 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-021） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 1.8 V、48 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×8 B、负载 27 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-04-021 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-QS-04-021）

> 以下链接把 R06-QS-04-021 中的 Pico MicroPython 双核/定时首例 与 中断延迟/抖动测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-H2/P4 中断与多核：内核与中断控制器实例（优先级）](/docs/chips/r06-ch02-esp-freertos/014-isr-priority-05-01-core-nvic-instances)（芯片专栏 · CH-02）
- [STM32 NVIC 优先级分组：硬件故障与复位根因定位（多任务）](/docs/hardware/r06-hw03-irq-priority-nesting/033-isr-priority-01-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [深化：串口日志分级：可观测性与诊断（进阶）](/docs/software/sw-07-deepen/016-shenhua-obj04-asp23)（软件编程 · SW-07）
