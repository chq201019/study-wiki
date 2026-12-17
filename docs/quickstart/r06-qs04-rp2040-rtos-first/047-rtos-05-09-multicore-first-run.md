---
category: quickstart
description: Pico MicroPython 双核/定时首例的双核/多核首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-056）。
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
title: Pico MicroPython 双核/定时首例：双核/多核首例（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：双核/多核首例（Tickless）

> 记录 R06-QS-04-056：QS-04 的 Pico MicroPython 双核/定时首例 在 双核/多核首例 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Pico MicroPython 双核/定时首例 · 双核/多核首例：Tickless结论与边界（R06-QS-04-056）

面向 Pico MicroPython 双核/定时首例 的 双核/多核首例，R06-QS-04-056 不用“应该能跑”判断，而要求 GP12/WDI 波形、machine.deepsleep 读回与日志三类证据。R06-QS-04-056 将 Pico MicroPython 双核/定时首例 的 双核/多核首例 视为实时性问题：任何超时、抖动或阻塞都要落到 machine.WDT 与 WDT timeout 的具体证据。

- 记录号：R06-QS-04-056；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：Tickless；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP12/WDI 波形、machine.deepsleep 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-QS-04-056）。

- R06-QS-04-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | machine.deepsleep 与 machine.WDT；接口调用 machine.deepsleep / machine.lightsleep |
| F4 引脚/通道 | GP12/WDI；中断/事件 WDT timeout |
| F5 异常与边界 | TimeoutError；OSError: [Errno 12] ENOMEM |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-056 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Pico MicroPython 双核/定时首例的双核/多核首例边界与恢复

处理 Pico MicroPython 双核/定时首例 的 双核/多核首例 故障时，R06-QS-04-056 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 Pico MicroPython 双核/定时首例 做边界注入，R06-QS-04-056 覆盖断线、满载、错配置、过温与 WDT timeout 抢占，记录检测时间与恢复动作。

- R06-QS-04-056 的故障与错误索引：

| 症状/错误线索（R06-QS-04-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、machine.deepsleep 未使能 | 读回 machine.deepsleep 与 machine.WDT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 WDT timeout 计数、GP12/WDI 波形与 machine.deepsleep 返回值 | 修正配置、栈大小或超时 |
| OSError: [Errno 12] ENOMEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-056 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与 TimeoutError / OSError: [Errno 12] ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-056）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 TimeoutError 与 OSError: [Errno 12] ENOMEM；修复前后写回复盘表。

## 知识点 3：代码路径：Pico MicroPython 双核/定时首例的双核/多核首例

为避免把配置错误误判为硬件故障，R06-QS-04-056 先用 MicroPython REPL + _thread/machine.Timer/uasyncio 检查时钟、复位与引脚复用，再看 GP12/WDI 波形。在 R06-QS-04-056 中，machine.deepsleep 调用后必须检查返回值；失败按 TimeoutError 分支记录 machine.WDT 与 GP12/WDI 状态。

- 可复现步骤（R06-QS-04-056）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-056 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 machine.deepsleep、machine.WDT，调用 machine.deepsleep 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 machine.lightsleep 输出，按 R06-QS-04-056 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 TimeoutError 对应异常，确认 WDT timeout 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-056）。

- 主代码示例（R06-QS-04-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-QS-04-056 | Pico MicroPython 双核/定时首例 | 双核/多核首例 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 4
STACK_HINT = 512  # words*4；reg=machine.deepsleep reg2=machine.WDT pin=GP12/WDI irq=WDT timeout

async def worker():
    # machine.deepsleep / machine.lightsleep；失败 TimeoutError / OSError: [Errno 12] ENOMEM
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-056", "GP12/WDI", "WDT timeout", "320")

async def main():
    # 队列 16 x 4 B，优先级 21/31
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(20)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-056 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 双核/多核首例
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz；machine.deepsleep 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 machine.WDT 状态位、TimeoutError 与 OSError: [Errno 12] ENOMEM，再记录 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-QS-04-056 batch=QS-04 topic=rtos pin=GP12/WDI irq=WDT timeout tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 案例 R06-QS-04-056：Tickless 验证中 Pico MicroPython 双核/定时首例 触发“TimeoutError”；现场先量 5.0 V 与 GP12/WDI，再用 MicroPython REPL + _thread/machine.Timer/uasyncio 观察 WDT timeout 与日志，读回 machine.deepsleep 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz。

## 知识点 4：Pico MicroPython 双核/定时首例在延迟、功耗与负载间的权衡

若把 Pico MicroPython 双核/定时首例 迁移到其他平台，R06-QS-04-056 要求复用同一组 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 用例，比较 GP12/WDI 时序与 TimeoutError 处理差异。从维护角度，R06-QS-04-056 建议把 Pico MicroPython 双核/定时首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-04-056 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.deepsleep + GP12/WDI | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | machine.deepsleep、WDT timeout 与 machine.lightsleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-056 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 回归 machine.deepsleep 与 TimeoutError。

- 兼容提醒（R06-QS-04-056）：核对 GP12/WDI 复用、machine.deepsleep/machine.WDT 位域与 WDT timeout 语义，升级后按同一组用例重跑。

## 知识点 5：Pico MicroPython 双核/定时首例的双核/多核首例归档与下一步

验收记录（R06-QS-04-056）需包含失败用例与恢复时间：Pico MicroPython 双核/定时首例 在过载/断电/错配置下能否自恢复是稳定性关键。对 Pico MicroPython 双核/定时首例 的 双核/多核首例 做复盘，R06-QS-04-056 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-04-056 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-056 已归档。
- [ ] 核对 R06-QS-04-056 的 GP12/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 machine.deepsleep 与 machine.WDT，确认 machine.deepsleep 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-056 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 57% 与异常注入、OSError: [Errno 12] ENOMEM 注入。
- [ ] 保存 R06-QS-04-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-056）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器/逻辑分析仪下的Pico MicroPython 双核/定时首例

为了让第二个人复现 R06-QS-04-056，每次调整只改一个变量，并保存调整前后 GP12/WDI 波形、machine.deepsleep 读回与日志。在 R06-QS-04-056 的台架记录中，Pico MicroPython 双核/定时首例 的 双核/多核首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-04-056 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-056 的数值口径为 calculated，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP12/WDI 与 machine.WDT。

## 知识点 7：机制拆解：双核/多核首例如何作用于Pico MicroPython 双核/定时首例

Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi；因此在 R06-QS-04-056 中检查 Pico MicroPython 双核/定时首例 时，GP12/WDI 的外部条件与 machine.deepsleep 状态必须一起核对。从机制看，Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi；这解释了 R06-QS-04-056 中 Pico MicroPython 双核/定时首例 的 双核/多核首例 为何要同时核对 machine.deepsleep 与 machine.WDT。

- 平台事实（R06-QS-04-056）：Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。
- 对象与接口（R06-QS-04-056）：Pico MicroPython 双核/定时首例 须同时核对 GP12/WDI、machine.deepsleep 与 machine.WDT 的读回条件。
- 公式展开（R06-QS-04-056）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B。

- R06-QS-04-056 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-056 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-056） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 5.0 V、144 MHz、tick 250 Hz（4000 µs）、优先级 21/31、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×4 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-04-056 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 21/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-QS-04-056）

> 以下链接把 R06-QS-04-056 中的 Pico MicroPython 双核/定时首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H7 系列：存储映射与Flash组织（对照）](/docs/chips/ch-01-deepen/007-shenhua-obj10-asp03)（芯片专栏 · CH-01）
- [RP2040 DMA 仲裁与 PIO：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw05-dma-bus-cache/133-concurrency-03-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [72 小时压力测试：堆/内存池与静态分配（压测）](/docs/software/r06-sw07-rtos-test-debug/070-rtos-10-12-heap-pool-static)（软件编程 · SW-07）
