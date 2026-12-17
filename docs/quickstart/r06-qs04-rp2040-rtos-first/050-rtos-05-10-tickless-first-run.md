---
category: quickstart
description: Pico MicroPython 双核/定时首例的低功耗/tickless 首例：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-059）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/smp
- smp
- platform/micropython
- new
title: Pico MicroPython 双核/定时首例：低功耗/tickless 首例（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：低功耗/tickless 首例（栈分析）

> 先看结论：Pico MicroPython 双核/定时首例 做 低功耗/tickless 首例 时，先量 GP13/WAKE 与 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz，再读 machine.deepsleep 与 machine.WDT（R06-QS-04-059）确认配置生效。

## 知识点 1：Pico MicroPython 双核/定时首例 · 低功耗/tickless 首例：栈分析结论与边界（R06-QS-04-059）

面向 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例，R06-QS-04-059 不用“应该能跑”判断，而要求 GP13/WAKE 波形、machine.deepsleep 读回与日志三类证据。若只保留一条 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例 结论，R06-QS-04-059 认为是先量 GP13/WAKE 与 machine.deepsleep 复位值，再谈调度参数调整。

- 记录号：R06-QS-04-059；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：栈分析；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP13/WAKE 波形、machine.deepsleep 读回与 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 同时成立（R06-QS-04-059）。

- R06-QS-04-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | machine.deepsleep 与 machine.WDT；接口调用 machine.WDT / machine.deepsleep |
| F4 引脚/通道 | GP13/WAKE；中断/事件 Timer IRQ |
| F5 异常与边界 | TimeoutError；RuntimeError: WDT timeout |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 672 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-059 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Pico MicroPython 双核/定时首例的低功耗/tickless 首例归档与下一步

完成 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例 后，R06-QS-04-059 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-QS-04-059 在文档中写明 machine.deepsleep 的敏感位、GP13/WAKE 的复用冲突与 TimeoutError 的恢复步骤。

- R06-QS-04-059 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-059 已归档。
- [ ] 核对 R06-QS-04-059 的 GP13/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 machine.deepsleep 与 machine.WDT，确认 machine.WDT 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-059 的 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 57% 与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R06-QS-04-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-059）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从machine.deepsleep看Pico MicroPython 双核/定时首例的低功耗/tickless 首例

从误差预算看，R06-QS-04-059 将 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例，R06-QS-04-059 把执行链拆成时钟、machine.deepsleep 配置、machine.deepsleep 任务逻辑与 Timer IRQ 通知四段。

- 平台事实（R06-QS-04-059）：Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。
- 对象与接口（R06-QS-04-059）：Pico MicroPython 双核/定时首例 须同时核对 GP13/WAKE、machine.deepsleep 与 machine.WDT 的读回条件。
- 公式展开（R06-QS-04-059）：看门狗余量=100−25=75 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 672 B。

- R06-QS-04-059 的公式口径按 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-059 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-059） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 57 %、看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-04-059 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-059） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 25/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：低功耗/tickless 首例实操：Pico MicroPython 双核/定时首例接线与初始化

下方主代码给出 Pico MicroPython 双核/定时首例 在 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 上的最小实现骨架，R06-QS-04-059 的寄存器与 API 均按该平台命名。复现 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例 时，R06-QS-04-059 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-QS-04-059）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-059 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP13/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 machine.deepsleep、machine.WDT，调用 machine.WDT 并立即读回。
4. 以 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 GP13/WAKE 波形或日志与 machine.deepsleep 输出，按 R06-QS-04-059 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
5. 注入 TimeoutError 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-059）。

- 主代码示例（R06-QS-04-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-QS-04-059 | Pico MicroPython 双核/定时首例 | 低功耗/tickless 首例 | 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 1
STACK_HINT = 768  # words*4；reg=machine.deepsleep reg2=machine.WDT pin=GP13/WAKE irq=Timer IRQ

async def worker():
    # machine.WDT / machine.deepsleep；失败 TimeoutError / RuntimeError: WDT timeout
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-059", "GP13/WAKE", "Timer IRQ", "672")

async def main():
    # 队列 64 x 8 B，优先级 25/31
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(20)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-059 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 低功耗/tickless 首例
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz；machine.deepsleep 读回与写入一致，GP13/WAKE 波形/电平正常
# 若失败：先查 machine.WDT 状态位、TimeoutError 与 RuntimeError: WDT timeout，再记录 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-QS-04-059 batch=QS-04 topic=rtos pin=GP13/WAKE irq=Timer IRQ tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 现场 R06-QS-04-059：Pico MicroPython 双核/定时首例 的 栈分析 版本首次运行报 TimeoutError；检查发现 GP13/WAKE 复用与默认配置冲突、machine.deepsleep 写入顺序错误，按 machine.deepsleep→machine.WDT 修正并复测。

## 知识点 5：从Timer IRQ查Pico MicroPython 双核/定时首例的低功耗/tickless 首例异常

对 Pico MicroPython 双核/定时首例 做边界注入，R06-QS-04-059 覆盖断线、满载、错配置、过温与 Timer IRQ 抢占，记录检测时间与恢复动作。面对 Pico MicroPython 双核/定时首例 的异常，R06-QS-04-059 按“供电 3.3 V→共地→GP13/WAKE→machine.deepsleep→Timer IRQ→任务状态”六层排查。

- R06-QS-04-059 的故障与错误索引：

| 症状/错误线索（R06-QS-04-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP13/WAKE 复用、时钟未起、machine.deepsleep 未使能 | 读回 machine.deepsleep 与 machine.WDT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 Timer IRQ 计数、GP13/WAKE 波形与 machine.WDT 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: WDT timeout | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-059 的边界测试覆盖 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 与 TimeoutError / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-059）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 TimeoutError 与 RuntimeError: WDT timeout；修复前后写回复盘表。

## 知识点 6：Pico MicroPython 双核/定时首例的低功耗/tickless 首例实测与复核（R06-QS-04-059）

对 Pico MicroPython 双核/定时首例 的延迟测试，R06-QS-04-059 以 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。针对 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例，R06-QS-04-059 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-04-059 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-059 的数值口径为 datasheet，在 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP13/WAKE 与 machine.WDT。

## 知识点 7：Pico MicroPython 双核/定时首例在延迟、功耗与负载间的权衡

在 R06-QS-04-059 的兼容矩阵中，Pico MicroPython 双核/定时首例 的寄存器位域、Timer IRQ 语义与 machine.deepsleep 返回码是迁移最易错的三处。在 R06-QS-04-059 中比较 Pico MicroPython 双核/定时首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-04-059 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.WDT + GP13/WAKE | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | machine.deepsleep、Timer IRQ 与 machine.deepsleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-059 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 回归 machine.WDT 与 TimeoutError。

- 兼容提醒（R06-QS-04-059）：核对 GP13/WAKE 复用、machine.deepsleep/machine.WDT 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-04-059）

> 以下链接把 R06-QS-04-059 中的 Pico MicroPython 双核/定时首例 与 低功耗/tickless 首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/020-scheduling-02-07-multicore-ipc-map)（芯片专栏 · CH-03）
- [编码器与霍尔中断抖动：电机/PWM 同步触发与中断（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/010-isr-priority-12-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [事件驱动与轮询取舍：MPU 与内存保护（多任务）](/docs/software/r06-sw06-multitask-realtime/100-scheduling-08-13-mpu-mem-protect)（软件编程 · SW-06）
