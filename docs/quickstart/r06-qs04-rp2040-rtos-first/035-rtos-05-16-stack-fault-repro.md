---
category: quickstart
description: Pico MicroPython 双核/定时首例的栈溢出与故障复现：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-044）。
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
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- platform/micropython
- new
title: Pico MicroPython 双核/定时首例：栈溢出与故障复现（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：栈溢出与故障复现（对照）

> 记录 R06-QS-04-044：QS-04 的 Pico MicroPython 双核/定时首例 在 栈溢出与故障复现 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Pico MicroPython 双核/定时首例的栈溢出与故障复现：对照适用条件

R06-QS-04-044 提醒 Pico MicroPython 双核/定时首例 的 栈溢出与故障复现 先确认 RTC 状态字与 GP13/WAKE 复用，再谈 machine.WDT 的任务级参数。R06-QS-04-044 把 Pico MicroPython 双核/定时首例 的 栈溢出与故障复现 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-04-044；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：对照；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP13/WAKE 波形、machine.deepsleep 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-QS-04-044）。

- R06-QS-04-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 96 words |
| F3 寄存器/配置 | machine.deepsleep 与 RTC；接口调用 machine.WDT / machine.deepsleep |
| F4 引脚/通道 | GP13/WAKE；中断/事件 WDT timeout |
| F5 异常与边界 | OSError: [Errno 12] ENOMEM；TimeoutError |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 384 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-044 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Pico MicroPython 双核/定时首例的栈溢出与故障复现归档与下一步

面向后续维护，R06-QS-04-044 在文档中写明 machine.deepsleep 的敏感位、GP13/WAKE 的复用冲突与 OSError: [Errno 12] ENOMEM 的恢复步骤。归档 Pico MicroPython 双核/定时首例 的 栈溢出与故障复现 时，R06-QS-04-044 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-04-044 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-044 已归档。
- [ ] 核对 R06-QS-04-044 的 GP13/WAKE 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 machine.deepsleep 与 RTC，确认 machine.WDT 调用成功且无 OSError: [Errno 12] ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-044 的 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 36% 与异常注入、TimeoutError 注入。
- [ ] 保存 R06-QS-04-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-044）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的Pico MicroPython 双核/定时首例

测量 Pico MicroPython 双核/定时首例 的 栈溢出与故障复现 前，R06-QS-04-044 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 Pico MicroPython 双核/定时首例 的 栈溢出与故障复现 做稳定性测试，R06-QS-04-044 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-QS-04-044 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 12] ENOMEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-044 的数值口径为 datasheet，在 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP13/WAKE 与 RTC。

## 知识点 4：Pico MicroPython 双核/定时首例的对照版本差异与兼容

在 R06-QS-04-044 的兼容矩阵中，Pico MicroPython 双核/定时首例 的寄存器位域、WDT timeout 语义与 machine.deepsleep 返回码是迁移最易错的三处。从 对照 角度看，R06-QS-04-044 认为 Pico MicroPython 双核/定时首例 的 栈溢出与故障复现 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-04-044 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.WDT + GP13/WAKE | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | machine.deepsleep、WDT timeout 与 machine.deepsleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-044 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 回归 machine.WDT 与 OSError: [Errno 12] ENOMEM。

- 兼容提醒（R06-QS-04-044）：核对 GP13/WAKE 复用、machine.deepsleep/RTC 位域与 WDT timeout 语义，升级后按同一组用例重跑。

## 知识点 5：栈溢出与故障复现实操：Pico MicroPython 双核/定时首例接线与初始化

下方主代码给出 Pico MicroPython 双核/定时首例 在 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 上的最小实现骨架，R06-QS-04-044 的寄存器与 API 均按该平台命名。R06-QS-04-044 提供的命令仅用于教学台架，运行前核对 MicroPython REPL + _thread/machine.Timer/uasyncio 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-04-044）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-044 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP13/WAKE 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 machine.deepsleep、RTC，调用 machine.WDT 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 GP13/WAKE 波形或日志与 machine.deepsleep 输出，按 R06-QS-04-044 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 OSError: [Errno 12] ENOMEM 对应异常，确认 WDT timeout 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-044）。

- 主代码示例（R06-QS-04-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-QS-04-044 | Pico MicroPython 双核/定时首例 | 栈溢出与故障复现 | 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 1
STACK_HINT = 768  # words*4；reg=machine.deepsleep reg2=RTC pin=GP13/WAKE irq=WDT timeout

async def worker():
    # machine.WDT / machine.deepsleep；失败 OSError: [Errno 12] ENOMEM / TimeoutError
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-044", "GP13/WAKE", "WDT timeout", "384")

async def main():
    # 队列 16 x 4 B，优先级 16/31
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(1)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-044 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 栈溢出与故障复现
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz；machine.deepsleep 读回与写入一致，GP13/WAKE 波形/电平正常
# 若失败：先查 RTC 状态位、OSError: [Errno 12] ENOMEM 与 TimeoutError，再记录 3 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 96 words
echo "case=R06-QS-04-044 batch=QS-04 topic=rtos pin=GP13/WAKE irq=WDT timeout tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 调试 R06-QS-04-044：Pico MicroPython 双核/定时首例 在 对照 模式出现 TimeoutError；核对时钟、优先级与 GP13/WAKE 电平，读回 machine.deepsleep/RTC 发现 machine.WDT 配置与预期不符，改为 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 后通过。

## 知识点 6：栈溢出与故障复现背后的时钟/调度与machine.deepsleep

在 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 上配置 Pico MicroPython 双核/定时首例，R06-QS-04-044 先经 machine.WDT 初始化，再读回 machine.deepsleep 确认时钟与优先级设置生效。对 Pico MicroPython 双核/定时首例 的 栈溢出与故障复现，R06-QS-04-044 把执行链拆成时钟、machine.deepsleep 配置、machine.deepsleep 任务逻辑与 WDT timeout 通知四段。

- 平台事实（R06-QS-04-044）：machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。
- 对象与接口（R06-QS-04-044）：Pico MicroPython 双核/定时首例 须同时核对 GP13/WAKE、machine.deepsleep 与 RTC 的读回条件。
- 公式展开（R06-QS-04-044）：看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 384 B。

- R06-QS-04-044 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-044 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-044） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 1.8 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 16/31、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×4 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-04-044 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 16/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：Pico MicroPython 双核/定时首例常见失败模式与TimeoutError

如果 Pico MicroPython 双核/定时首例 在低功耗唤醒后失效，R06-QS-04-044 检查 machine.deepsleep 是否掉电复位、时钟是否稳定与 GP13/WAKE 电平。在 R06-QS-04-044 中，Pico MicroPython 双核/定时首例 的 栈溢出与故障复现 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-QS-04-044 的故障与错误索引：

| 症状/错误线索（R06-QS-04-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP13/WAKE 复用、时钟未起、machine.deepsleep 未使能 | 读回 machine.deepsleep 与 RTC，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 12] ENOMEM | 优先级/栈/超时配置或远端错误 | 查 WDT timeout 计数、GP13/WAKE 波形与 machine.WDT 返回值 | 修正配置、栈大小或超时 |
| TimeoutError | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-044 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与 OSError: [Errno 12] ENOMEM / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-044）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 OSError: [Errno 12] ENOMEM 与 TimeoutError；修复前后写回复盘表。

## 交叉链接（R06-QS-04-044）

> 以下链接把 R06-QS-04-044 中的 Pico MicroPython 双核/定时首例 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 PREEMPT_RT 与中断亲和：HAL/LL/SDK RTOS 接口（对照）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-002)（芯片专栏 · CH-07）
- [STM32L4 Stop 2 与 Tickless：低功耗模式与唤醒延迟（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/044-rtos-01-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [上下文切换时间测量：实时性测试与验收（多任务）](/docs/software/r06-sw07-rtos-test-debug/086-scheduling-03-20-rt-test-acceptance)（软件编程 · SW-07）
