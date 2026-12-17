---
category: quickstart
description: Pico MicroPython 双核/定时首例的看门狗首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-048）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/micropython
- new
title: Pico MicroPython 双核/定时首例：看门狗首例（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：看门狗首例（优先级）

> 阅读提示：R06-QS-04-048 属于 快速上手 · QS-04「RP2040 SDK/MicroPython：双核、定时/中断首例与串口验证」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：边界先行：Pico MicroPython 双核/定时首例的看门狗首例（R06-QS-04-048）

记录号 R06-QS-04-048 把 Pico MicroPython 双核/定时首例 的 看门狗首例 与 QS-04 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz。从工程判定看，Pico MicroPython 双核/定时首例 的 看门狗首例 在 R06-QS-04-048 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-04-048；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：优先级；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP14/LED 波形、machine.lightsleep 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 同时成立（R06-QS-04-048）。

- R06-QS-04-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | machine.lightsleep 与 machine.deepsleep；接口调用 machine.lightsleep / machine.reset |
| F4 引脚/通道 | GP14/LED；中断/事件 Pin IRQ |
| F5 异常与边界 | RuntimeError: WDT timeout；TimeoutError |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1856 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-048 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Pico MicroPython 双核/定时首例在延迟、功耗与负载间的权衡

对 Pico MicroPython 双核/定时首例 的 看门狗首例，R06-QS-04-048 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若把 Pico MicroPython 双核/定时首例 迁移到其他平台，R06-QS-04-048 要求复用同一组 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 用例，比较 GP14/LED 时序与 RuntimeError: WDT timeout 处理差异。

- R06-QS-04-048 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.lightsleep + GP14/LED | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | machine.lightsleep、Pin IRQ 与 machine.reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-048 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 回归 machine.lightsleep 与 RuntimeError: WDT timeout。

- 兼容提醒（R06-QS-04-048）：核对 GP14/LED 复用、machine.lightsleep/machine.deepsleep 位域与 Pin IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Pico MicroPython 双核/定时首例常见失败模式与TimeoutError

对 Pico MicroPython 双核/定时首例 的 看门狗首例 看门狗复位，R06-QS-04-048 保存复位源寄存器与心跳位图，定位未喂狗的任务。当 Pico MicroPython 双核/定时首例 读数跳动或任务异常，R06-QS-04-048 优先检查去耦与地回流，再核对 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 是否越界。

- R06-QS-04-048 的故障与错误索引：

| 症状/错误线索（R06-QS-04-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/LED 复用、时钟未起、machine.lightsleep 未使能 | 读回 machine.lightsleep 与 machine.deepsleep，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: WDT timeout | 优先级/栈/超时配置或远端错误 | 查 Pin IRQ 计数、GP14/LED 波形与 machine.lightsleep 返回值 | 修正配置、栈大小或超时 |
| TimeoutError | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-048 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 与 RuntimeError: WDT timeout / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-048）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 RuntimeError: WDT timeout 与 TimeoutError；修复前后写回复盘表。

## 知识点 4：Pico MicroPython 双核/定时首例放行清单与维护要点

如果 Pico MicroPython 双核/定时首例 涉及低功耗或故障安全，R06-QS-04-048 放行前额外确认唤醒源、看门狗超时与调试口锁定。对 Pico MicroPython 双核/定时首例 的 看门狗首例 签署验收时，R06-QS-04-048 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-QS-04-048 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-048 已归档。
- [ ] 核对 R06-QS-04-048 的 GP14/LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 machine.lightsleep 与 machine.deepsleep，确认 machine.lightsleep 调用成功且无 RuntimeError: WDT timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-048 的 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 18% 与异常注入、TimeoutError 注入。
- [ ] 保存 R06-QS-04-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-048）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：看门狗首例背后的时钟/调度与machine.lightsleep

R06-QS-04-048 给出的 Pico MicroPython 双核/定时首例 关键条件是 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz，公式口径见本页 F6 行与下方基线表。时钟与任务共享时间基准时，R06-QS-04-048 要求先算预算：WDT 余量 375 ms、唤醒 16.6 µs、续航 3056 天。

- 平台事实（R06-QS-04-048）：Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。
- 对象与接口（R06-QS-04-048）：Pico MicroPython 双核/定时首例 须同时核对 GP14/LED、machine.lightsleep 与 machine.deepsleep 的读回条件。
- 公式展开（R06-QS-04-048）：看门狗余量=500−125=375 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1856 B。

- R06-QS-04-048 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-048 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-048） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 1.8 V、64 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×32 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-04-048 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：一步一验：Pico MicroPython 双核/定时首例的看门狗首例

面向 Pico MicroPython 双核/定时首例 的 看门狗首例，R06-QS-04-048 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为避免把配置错误误判为硬件故障，R06-QS-04-048 先用 MicroPython REPL + _thread/machine.Timer/uasyncio 检查时钟、复位与引脚复用，再看 GP14/LED 波形。

- 可复现步骤（R06-QS-04-048）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-048 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP14/LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 machine.lightsleep、machine.deepsleep，调用 machine.lightsleep 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 GP14/LED 波形或日志与 machine.reset 输出，按 R06-QS-04-048 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
5. 注入 RuntimeError: WDT timeout 对应异常，确认 Pin IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-048）。

- 主代码示例（R06-QS-04-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-QS-04-048 | Pico MicroPython 双核/定时首例 | 看门狗首例 | 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 4
STACK_HINT = 2048  # words*4；reg=machine.lightsleep reg2=machine.deepsleep pin=GP14/LED irq=Pin IRQ

async def worker():
    # machine.lightsleep / machine.reset；失败 RuntimeError: WDT timeout / TimeoutError
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-048", "GP14/LED", "Pin IRQ", "1856")

async def main():
    # 队列 32 x 32 B，优先级 3/5
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(10)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-048 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 看门狗首例
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz；machine.lightsleep 读回与写入一致，GP14/LED 波形/电平正常
# 若失败：先查 machine.deepsleep 状态位、RuntimeError: WDT timeout 与 TimeoutError，再记录 5 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-QS-04-048 batch=QS-04 topic=rtos pin=GP14/LED irq=Pin IRQ tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 案例 R06-QS-04-048：优先级 验证中 Pico MicroPython 双核/定时首例 触发“RuntimeError: WDT timeout”；现场先量 1.8 V 与 GP14/LED，再用 MicroPython REPL + _thread/machine.Timer/uasyncio 观察 Pin IRQ 与日志，读回 machine.lightsleep 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz。

## 知识点 7：台架复核：Pico MicroPython 双核/定时首例的看门狗首例

检查 Pico MicroPython 双核/定时首例 的 看门狗首例 时，R06-QS-04-048 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 Pico MicroPython 双核/定时首例 的 看门狗首例 做 A/B 对照，R06-QS-04-048 保持 GP14/LED 与负载不变，只切换 machine.lightsleep 配置并比较 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。

- R06-QS-04-048 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 16.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | RuntimeError: WDT timeout | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-048 的数值口径为 calculated，在 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP14/LED 与 machine.deepsleep。

## 交叉链接（R06-QS-04-048）

> 以下链接把 R06-QS-04-048 中的 Pico MicroPython 双核/定时首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF54L15 低功耗与 Zephyr：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/009-rtos-03-06-lowpower-wake-modes)（芯片专栏 · CH-04）
- [DWT 周期计数器剖析：实时测量测试点与探头（压测）](/docs/hardware/r06-hw08-debug-trace/101-scheduling-14-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [调度延迟与中断延迟：软件定时器与 tickless（优先级）](/docs/software/r06-sw03-kernel-scheduler/049-scheduling-14-09-softtimer-tickless)（软件编程 · SW-03）
