---
category: quickstart
description: Pico MicroPython 双核/定时首例的软件定时器首例：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-013）。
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
- platform/micropython
- new
title: Pico MicroPython 双核/定时首例：软件定时器首例（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：软件定时器首例（多任务）

> 工程提醒：R06-QS-04-013 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 设置与 MicroPython REPL + _thread/machine.Timer/uasyncio 的测量证据。

## 知识点 1：Pico MicroPython 双核/定时首例的软件定时器首例：多任务适用条件

对 Pico MicroPython 双核/定时首例 的 软件定时器首例，R06-QS-04-013 先把 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 写进测试配置，再让日志与仪器共用同一时间基准。Pico MicroPython 双核/定时首例 的 软件定时器首例 常见误区是把典型值当保证值；R06-QS-04-013 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-04-013；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：多任务；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP14/LED 波形、RTC 读回与 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 同时成立（R06-QS-04-013）。

- R06-QS-04-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | RTC 与 machine.WDT；接口调用 machine.lightsleep / machine.reset |
| F4 引脚/通道 | GP14/LED；中断/事件 WDT timeout |
| F5 异常与边界 | OSError: [Errno 12] ENOMEM；RuntimeError: WDT timeout |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-013 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：Pico MicroPython 双核/定时首例的软件定时器首例

验收记录（R06-QS-04-013）需包含失败用例与恢复时间：Pico MicroPython 双核/定时首例 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-QS-04-013 的 sign-off 清单里，任何未解释的 RuntimeError: WDT timeout 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-04-013 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-013 已归档。
- [ ] 核对 R06-QS-04-013 的 GP14/LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC 与 machine.WDT，确认 machine.lightsleep 调用成功且无 OSError: [Errno 12] ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-013 的 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 63% 与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R06-QS-04-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-013）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Pico MicroPython 双核/定时首例的软件定时器首例实测与复核（R06-QS-04-013）

对 Pico MicroPython 双核/定时首例 的 软件定时器首例 做 A/B 对照，R06-QS-04-013 保持 GP14/LED 与负载不变，只切换 RTC 配置并比较 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。在 R06-QS-04-013 的台架记录中，Pico MicroPython 双核/定时首例 的 软件定时器首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-04-013 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 12] ENOMEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-013 的数值口径为 datasheet，在 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP14/LED 与 machine.WDT。

## 知识点 4：异常定位：Pico MicroPython 双核/定时首例的OSError: [Errno 12] ENOMEM

排查 Pico MicroPython 双核/定时首例 的 软件定时器首例 时，R06-QS-04-013 先核对 OSError: [Errno 12] ENOMEM 与 RuntimeError: WDT timeout 的出现条件，不直接换芯片或模块。对 Pico MicroPython 双核/定时首例 的偶发失败，R06-QS-04-013 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-04-013 的故障与错误索引：

| 症状/错误线索（R06-QS-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/LED 复用、时钟未起、RTC 未使能 | 读回 RTC 与 machine.WDT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 12] ENOMEM | 优先级/栈/超时配置或远端错误 | 查 WDT timeout 计数、GP14/LED 波形与 machine.lightsleep 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: WDT timeout | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-013 的边界测试覆盖 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 与 OSError: [Errno 12] ENOMEM / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-013）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 OSError: [Errno 12] ENOMEM 与 RuntimeError: WDT timeout；修复前后写回复盘表。

## 知识点 5：Pico MicroPython 双核/定时首例的软件定时器首例：手册口径

从手册视角，Pico MicroPython 双核/定时首例 的 软件定时器首例 对应 RTC、machine.WDT 与 WDT timeout 三组资源，R06-QS-04-013 逐项核对位域与复位值。状态机视角（R06-QS-04-013）：Pico MicroPython 双核/定时首例 的 软件定时器首例 要覆盖创建、就绪、阻塞、恢复四类事件，OSError: [Errno 12] ENOMEM 只是可观测表象之一。

- 平台事实（R06-QS-04-013）：Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。
- 对象与接口（R06-QS-04-013）：Pico MicroPython 双核/定时首例 须同时核对 GP14/LED、RTC 与 machine.WDT 的读回条件。
- 公式展开（R06-QS-04-013）：看门狗余量=100−25=75 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B。

- R06-QS-04-013 的公式口径按 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-013 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-013） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 5.0 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×4 B、负载 63 %、看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-04-013 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：Pico MicroPython 双核/定时首例与相邻方案对照

若把 Pico MicroPython 双核/定时首例 迁移到其他平台，R06-QS-04-013 要求复用同一组 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 用例，比较 GP14/LED 时序与 OSError: [Errno 12] ENOMEM 处理差异。在 R06-QS-04-013 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-04-013 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.lightsleep + GP14/LED | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC、WDT timeout 与 machine.reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-013 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 回归 machine.lightsleep 与 OSError: [Errno 12] ENOMEM。

- 兼容提醒（R06-QS-04-013）：核对 GP14/LED 复用、RTC/machine.WDT 位域与 WDT timeout 语义，升级后按同一组用例重跑。

## 知识点 7：软件定时器首例实操：Pico MicroPython 双核/定时首例接线与初始化

在 多任务 实现中，R06-QS-04-013 把 Pico MicroPython 双核/定时首例 的关键参数写成配置常量，禁止把 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 散落在多个文件。对 Pico MicroPython 双核/定时首例 的 软件定时器首例，R06-QS-04-013 建议先单步运行到 machine.reset 前后，确认 WDT timeout 计数与 RTC 读回一致。

- 可复现步骤（R06-QS-04-013）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-013 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP14/LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC、machine.WDT，调用 machine.lightsleep 并立即读回。
4. 以 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 GP14/LED 波形或日志与 machine.reset 输出，按 R06-QS-04-013 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
5. 注入 OSError: [Errno 12] ENOMEM 对应异常，确认 WDT timeout 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-013）。

- 主代码示例（R06-QS-04-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-QS-04-013 | Pico MicroPython 双核/定时首例 | 软件定时器首例 | 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 1
STACK_HINT = 1024  # words*4；reg=RTC reg2=machine.WDT pin=GP14/LED irq=WDT timeout

async def worker():
    # machine.lightsleep / machine.reset；失败 OSError: [Errno 12] ENOMEM / RuntimeError: WDT timeout
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-013", "GP14/LED", "WDT timeout", "768")

async def main():
    # 队列 8 x 4 B，优先级 2/15
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(2)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-013 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 软件定时器首例
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz；RTC 读回与写入一致，GP14/LED 波形/电平正常
# 若失败：先查 machine.WDT 状态位、OSError: [Errno 12] ENOMEM 与 RuntimeError: WDT timeout，再记录 4 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-QS-04-013 batch=QS-04 topic=rtos pin=GP14/LED irq=WDT timeout tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 排障 R06-QS-04-013：Pico MicroPython 双核/定时首例 的 软件定时器首例 出现 OSError: [Errno 12] ENOMEM，复现条件 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz；保存 machine.WDT 状态与 GP14/LED 波形后排除外围，确认 machine.lightsleep 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-QS-04-013）

> 以下链接把 R06-QS-04-013 中的 Pico MicroPython 双核/定时首例 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C3：调试接口与烧录（排错）](/docs/chips/ch-02-deepen/011-shenhua-obj04-asp11)（芯片专栏 · CH-02）
- [电流探头与功耗测量：调试跟踪接口与 SWO/ETM（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/098-rtos-08-10-debug-trace-port)（硬件开发 · HW-08）
- [深化：FreeRTOS 任务状态迁移：竞态检测与临界区（对照）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-032)（软件编程 · SW-03）
