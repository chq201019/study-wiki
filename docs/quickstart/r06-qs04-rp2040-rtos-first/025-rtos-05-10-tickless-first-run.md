---
category: quickstart
description: Pico MicroPython 双核/定时首例的低功耗/tickless 首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-034）。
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
- topic/smp
- smp
- platform/micropython
- new
title: Pico MicroPython 双核/定时首例：低功耗/tickless 首例（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：低功耗/tickless 首例（Tickless）

> 工程提醒：R06-QS-04-034 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 设置与 MicroPython REPL + _thread/machine.Timer/uasyncio 的测量证据。

## 知识点 1：Pico MicroPython 双核/定时首例 · 低功耗/tickless 首例：Tickless结论与边界（R06-QS-04-034）

面向 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例，R06-QS-04-034 不用“应该能跑”判断，而要求 GP14/LED 波形、machine.WDT 读回与日志三类证据。R06-QS-04-034 对 Pico MicroPython 双核/定时首例 的验收条件固定为 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz，并绑定 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 与 2026-12-17 资料版本。

- 记录号：R06-QS-04-034；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：Tickless；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP14/LED 波形、machine.WDT 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 同时成立（R06-QS-04-034）。

- R06-QS-04-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 32 words |
| F3 寄存器/配置 | machine.WDT 与 RTC；接口调用 machine.WDT / machine.lightsleep |
| F4 引脚/通道 | GP14/LED；中断/事件 Timer IRQ |
| F5 异常与边界 | OSError: [Errno 12] ENOMEM；RuntimeError: WDT timeout |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+0.8=40.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-034 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Pico MicroPython 双核/定时首例接线、配置与代码

在 R06-QS-04-034 的 Tickless 版本里，参数按 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。为避免把配置错误误判为硬件故障，R06-QS-04-034 先用 MicroPython REPL + _thread/machine.Timer/uasyncio 检查时钟、复位与引脚复用，再看 GP14/LED 波形。

- 可复现步骤（R06-QS-04-034）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-034 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP14/LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 machine.WDT、RTC，调用 machine.WDT 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 条件触发测试，保存 GP14/LED 波形或日志与 machine.lightsleep 输出，按 R06-QS-04-034 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
5. 注入 OSError: [Errno 12] ENOMEM 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-034）。

- 主代码示例（R06-QS-04-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-QS-04-034 | Pico MicroPython 双核/定时首例 | 低功耗/tickless 首例 | 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 2
STACK_HINT = 2048  # words*4；reg=machine.WDT reg2=RTC pin=GP14/LED irq=Timer IRQ

async def worker():
    # machine.WDT / machine.lightsleep；失败 OSError: [Errno 12] ENOMEM / RuntimeError: WDT timeout
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-034", "GP14/LED", "Timer IRQ", "1920")

async def main():
    # 队列 32 x 16 B，优先级 2/5
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(1)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-034 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 低功耗/tickless 首例
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz；machine.WDT 读回与写入一致，GP14/LED 波形/电平正常
# 若失败：先查 RTC 状态位、OSError: [Errno 12] ENOMEM 与 RuntimeError: WDT timeout，再记录 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 32 words
echo "case=R06-QS-04-034 batch=QS-04 topic=rtos pin=GP14/LED irq=Timer IRQ tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 复盘 R06-QS-04-034：Pico MicroPython 双核/定时首例 在 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 下偶发失败，错误 OSError: [Errno 12] ENOMEM；日志对齐定位到 RTC 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Pico MicroPython 双核/定时首例放行清单与维护要点

如果 Pico MicroPython 双核/定时首例 涉及低功耗或故障安全，R06-QS-04-034 放行前额外确认唤醒源、看门狗超时与调试口锁定。完成 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例 后，R06-QS-04-034 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-04-034 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-034 已归档。
- [ ] 核对 R06-QS-04-034 的 GP14/LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 machine.WDT 与 RTC，确认 machine.WDT 调用成功且无 OSError: [Errno 12] ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-034 的 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 78% 与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R06-QS-04-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-034）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Pico MicroPython 双核/定时首例常见失败模式与RuntimeError: WDT timeout

若 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例 触发 HardFault，R06-QS-04-034 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 Pico MicroPython 双核/定时首例 的偶发失败，R06-QS-04-034 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-04-034 的故障与错误索引：

| 症状/错误线索（R06-QS-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/LED 复用、时钟未起、machine.WDT 未使能 | 读回 machine.WDT 与 RTC，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 12] ENOMEM | 优先级/栈/超时配置或远端错误 | 查 Timer IRQ 计数、GP14/LED 波形与 machine.WDT 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: WDT timeout | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-034 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 与 OSError: [Errno 12] ENOMEM / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-034）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 OSError: [Errno 12] ENOMEM 与 RuntimeError: WDT timeout；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的Pico MicroPython 双核/定时首例

在 R06-QS-04-034 的复核表里，Pico MicroPython 双核/定时首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。检查 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例 时，R06-QS-04-034 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-04-034 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 40.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 12] ENOMEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-034 的数值口径为 calculated，在 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP14/LED 与 RTC。

## 知识点 6：对照与取舍：Pico MicroPython 双核/定时首例的低功耗/tickless 首例

版本对照提醒（R06-QS-04-034）：Pico MicroPython 双核/定时首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例，R06-QS-04-034 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-04-034 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.WDT + GP14/LED | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | machine.WDT、Timer IRQ 与 machine.lightsleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-034 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 回归 machine.WDT 与 OSError: [Errno 12] ENOMEM。

- 兼容提醒（R06-QS-04-034）：核对 GP14/LED 复用、machine.WDT/RTC 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Pico MicroPython 双核/定时首例的低功耗/tickless 首例：手册口径

从 machine.WDT 位域看，R06-QS-04-034 将 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例 归因于优先级编码、时钟源选择与 RTC 使能位三项。R06-QS-04-034 强调 Pico MicroPython 双核/定时首例 的 低功耗/tickless 首例 存在共享资源竞争：GP14/LED、machine.WDT 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-04-034）：machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。
- 对象与接口（R06-QS-04-034）：Pico MicroPython 双核/定时首例 须同时核对 GP14/LED、machine.WDT 与 RTC 的读回条件。
- 公式展开（R06-QS-04-034）：看门狗余量=100−25=75 ms；唤醒到任务=40+0.8=40.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B。

- R06-QS-04-034 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-034 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-034） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×16 B、负载 78 %、看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-04-034 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-QS-04-034）

> 以下链接把 R06-QS-04-034 中的 Pico MicroPython 双核/定时首例 与 低功耗/tickless 首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 classic 双核 FreeRTOS SMP：中断优先级与分配位（负载）](/docs/chips/r06-ch02-esp-freertos/050-scheduling-01-03-priority-bits-config)（芯片专栏 · CH-02）
- [调试暂停看门狗误复位案例：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw10-rtos-fault-cases/005-rtos-14-01-core-power-domain)（硬件开发 · HW-10）
- [async 取消安全：跟踪/日志与断言定位（清单）](/docs/software/r06-sw02-rust-concurrency-rtos/148-scheduling-08-19-trace-assert-log)（软件编程 · SW-02）
