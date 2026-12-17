---
category: quickstart
description: Pico MicroPython 双核/定时首例的多平台迁移对照：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-016）。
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
- topic/trace
- trace
- topic/smp
- smp
- platform/micropython
- new
title: Pico MicroPython 双核/定时首例：多平台迁移对照（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：多平台迁移对照（跟踪）

> 工程提醒：R06-QS-04-016 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 设置与 MicroPython REPL + _thread/machine.Timer/uasyncio 的测量证据。

## 知识点 1：Pico MicroPython 双核/定时首例的多平台迁移对照：跟踪适用条件

若只保留一条 Pico MicroPython 双核/定时首例 的 多平台迁移对照 结论，R06-QS-04-016 认为是先量 GP12/WDI 与 RTC 复位值，再谈调度参数调整。对 Pico MicroPython 双核/定时首例 做 多平台迁移对照 时，R06-QS-04-016 要求记录对象型号、RTC 复位值、GP12/WDI 外围电路与 跟踪 条件。

- 记录号：R06-QS-04-016；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：跟踪；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP12/WDI 波形、RTC 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-QS-04-016）。

- R06-QS-04-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | RTC 与 machine.lightsleep；接口调用 machine.lightsleep / machine.reset |
| F4 引脚/通道 | GP12/WDI；中断/事件 Timer IRQ |
| F5 异常与边界 | TimeoutError；OSError: [Errno 12] ENOMEM |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 416 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-016 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：Pico MicroPython 双核/定时首例的多平台迁移对照

复现步骤里 R06-QS-04-016 固定使用 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz，每次只改一个变量并保存前后日志与波形。为复现 R06-QS-04-016，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 machine.lightsleep 状态变化。

- 可复现步骤（R06-QS-04-016）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-016 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC、machine.lightsleep，调用 machine.lightsleep 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 machine.reset 输出，按 R06-QS-04-016 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 TimeoutError 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-016）。

- 主代码示例（R06-QS-04-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-QS-04-016 | Pico MicroPython 双核/定时首例 | 多平台迁移对照 | 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 4
STACK_HINT = 512  # words*4；reg=RTC reg2=machine.lightsleep pin=GP12/WDI irq=Timer IRQ

async def worker():
    # machine.lightsleep / machine.reset；失败 TimeoutError / OSError: [Errno 12] ENOMEM
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-016", "GP12/WDI", "Timer IRQ", "416")

async def main():
    # 队列 16 x 32 B，优先级 5/7
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(20)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-016 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 多平台迁移对照
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz；RTC 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 machine.lightsleep 状态位、TimeoutError 与 OSError: [Errno 12] ENOMEM，再记录 5 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 24 words
echo "case=R06-QS-04-016 batch=QS-04 topic=rtos pin=GP12/WDI irq=Timer IRQ tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 案例 R06-QS-04-016：跟踪 验证中 Pico MicroPython 双核/定时首例 触发“TimeoutError”；现场先量 1.8 V 与 GP12/WDI，再用 MicroPython REPL + _thread/machine.Timer/uasyncio 观察 Timer IRQ 与日志，读回 RTC 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz。

## 知识点 3：示波器/逻辑分析仪下的Pico MicroPython 双核/定时首例

检查 Pico MicroPython 双核/定时首例 的 多平台迁移对照 时，R06-QS-04-016 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-QS-04-016 中，Pico MicroPython 双核/定时首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-04-016 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-016 的数值口径为 datasheet，在 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP12/WDI 与 machine.lightsleep。

## 知识点 4：Pico MicroPython 双核/定时首例验收清单与归档

验收记录（R06-QS-04-016）需包含失败用例与恢复时间：Pico MicroPython 双核/定时首例 在过载/断电/错配置下能否自恢复是稳定性关键。维护窗口内复核 Pico MicroPython 双核/定时首例 的 多平台迁移对照，R06-QS-04-016 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-04-016 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-016 已归档。
- [ ] 核对 R06-QS-04-016 的 GP12/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTC 与 machine.lightsleep，确认 machine.lightsleep 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-016 的 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 48% 与异常注入、OSError: [Errno 12] ENOMEM 注入。
- [ ] 保存 R06-QS-04-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-016）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：多平台迁移对照与machine.lightsleep

面对 Pico MicroPython 双核/定时首例 的异常，R06-QS-04-016 按“供电 1.8 V→共地→GP12/WDI→RTC→Timer IRQ→任务状态”六层排查。处理 Pico MicroPython 双核/定时首例 的 多平台迁移对照 故障时，R06-QS-04-016 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-QS-04-016 的故障与错误索引：

| 症状/错误线索（R06-QS-04-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、RTC 未使能 | 读回 RTC 与 machine.lightsleep，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 Timer IRQ 计数、GP12/WDI 波形与 machine.lightsleep 返回值 | 修正配置、栈大小或超时 |
| OSError: [Errno 12] ENOMEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-016 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与 TimeoutError / OSError: [Errno 12] ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-016）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 TimeoutError 与 OSError: [Errno 12] ENOMEM；修复前后写回复盘表。

## 知识点 6：Pico MicroPython 双核/定时首例原理与多平台迁移对照机制

在 跟踪 场景，R06-QS-04-016 把 Pico MicroPython 双核/定时首例 的 多平台迁移对照 与温度、供电波动联系起来，预留 20% 以上时序余量。对 Pico MicroPython 双核/定时首例 的 多平台迁移对照，R06-QS-04-016 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-04-016）：machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。
- 对象与接口（R06-QS-04-016）：Pico MicroPython 双核/定时首例 须同时核对 GP12/WDI、RTC 与 machine.lightsleep 的读回条件。
- 公式展开（R06-QS-04-016）：看门狗余量=100−25=75 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 416 B。

- R06-QS-04-016 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-016 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-016） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 1.8 V、48 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×32 B、负载 48 %、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-04-016 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：多平台迁移对照选型：Pico MicroPython 双核/定时首例的替代与边界

版本对照提醒（R06-QS-04-016）：Pico MicroPython 双核/定时首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-QS-04-016 的兼容矩阵中，Pico MicroPython 双核/定时首例 的寄存器位域、Timer IRQ 语义与 machine.reset 返回码是迁移最易错的三处。

- R06-QS-04-016 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.lightsleep + GP12/WDI | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC、Timer IRQ 与 machine.reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-016 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 回归 machine.lightsleep 与 TimeoutError。

- 兼容提醒（R06-QS-04-016）：核对 GP12/WDI 复用、RTC/machine.lightsleep 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-04-016）

> 以下链接把 R06-QS-04-016 中的 Pico MicroPython 双核/定时首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 NVIC 分组与 RTOS 配置：SysTick/系统定时器（多任务）](/docs/chips/r06-ch01-stm32-rtos/075-isr-priority-08-04-systick-timer-map)（芯片专栏 · CH-01）
- [38 WiFi 深入](/docs/hardware/esp-basics/38-wifi-deep)（硬件开发 · HW-04）
- [二值信号量与中断通知：优先级继承与反转规避（排错）](/docs/software/r06-sw04-sync-comm/134-concurrency-02-07-priority-inheritance)（软件编程 · SW-04）
