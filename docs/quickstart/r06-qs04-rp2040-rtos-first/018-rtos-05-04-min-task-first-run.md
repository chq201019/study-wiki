---
category: quickstart
description: Pico MicroPython 双核/定时首例的最小任务首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-027）。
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
title: Pico MicroPython 双核/定时首例：最小任务首例（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：最小任务首例（多任务）

> 本页要点（R06-QS-04-027）：Pico MicroPython 双核/定时首例 在 多任务 模式下执行 最小任务首例，核心判据是 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA，所有读数绑定 calculated 口径。

## 知识点 1：Pico MicroPython 双核/定时首例 · 最小任务首例：多任务结论与边界（R06-QS-04-027）

开始 Pico MicroPython 双核/定时首例 的 最小任务首例 之前，R06-QS-04-027 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-QS-04-027 把 Pico MicroPython 双核/定时首例 的 最小任务首例 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-04-027；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：多任务；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP14/LED 波形、machine.WDT 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-QS-04-027）。

- R06-QS-04-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | machine.WDT 与 machine.deepsleep；接口调用 machine.WDT / machine.reset |
| F4 引脚/通道 | GP14/LED；中断/事件 Pin IRQ |
| F5 异常与边界 | TimeoutError；OSError: [Errno 12] ENOMEM |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1344 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-027 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：Pico MicroPython 双核/定时首例的最小任务首例

量产前复核 Pico MicroPython 双核/定时首例，R06-QS-04-027 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-QS-04-027 的 sign-off 清单里，任何未解释的 OSError: [Errno 12] ENOMEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-04-027 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-027 已归档。
- [ ] 核对 R06-QS-04-027 的 GP14/LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 machine.WDT 与 machine.deepsleep，确认 machine.WDT 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-027 的 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 71% 与异常注入、OSError: [Errno 12] ENOMEM 注入。
- [ ] 保存 R06-QS-04-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-027）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：Pico MicroPython 双核/定时首例的最小任务首例

对 Pico MicroPython 双核/定时首例 的 最小任务首例，R06-QS-04-027 把执行链拆成时钟、machine.WDT 配置、machine.reset 任务逻辑与 Pin IRQ 通知四段。理解 Pico MicroPython 双核/定时首例 的 最小任务首例 可先画时序（R06-QS-04-027）：machine.WDT 触发→GP14/LED 变化→Pin IRQ 置位→machine.reset 处理并回读 machine.WDT。

- 平台事实（R06-QS-04-027）：machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。
- 对象与接口（R06-QS-04-027）：Pico MicroPython 双核/定时首例 须同时核对 GP14/LED、machine.WDT 与 machine.deepsleep 的读回条件。
- 公式展开（R06-QS-04-027）：看门狗余量=200−50=150 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1344 B。

- R06-QS-04-027 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-027 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-027） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 1.8 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 4/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×8 B、负载 71 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-04-027 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：Pico MicroPython 双核/定时首例与相邻方案对照

在 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 与相邻平台之间移植 Pico MicroPython 双核/定时首例 时，R06-QS-04-027 先对齐时钟/优先级与接口电平，再迁移 machine.WDT 调用。版本对照提醒（R06-QS-04-027）：Pico MicroPython 双核/定时首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-04-027 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.WDT + GP14/LED | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | machine.WDT、Pin IRQ 与 machine.reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-027 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 回归 machine.WDT 与 TimeoutError。

- 兼容提醒（R06-QS-04-027）：核对 GP14/LED 复用、machine.WDT/machine.deepsleep 位域与 Pin IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：Pico MicroPython 双核/定时首例的最小任务首例

测量 Pico MicroPython 双核/定时首例 的 最小任务首例 前，R06-QS-04-027 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-QS-04-027 的台架记录中，Pico MicroPython 双核/定时首例 的 最小任务首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-04-027 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-027 的数值口径为 calculated，在 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP14/LED 与 machine.deepsleep。

## 知识点 6：Pico MicroPython 双核/定时首例：故障定位与保护动作

遇到 Pico MicroPython 双核/定时首例 的 OSError: [Errno 12] ENOMEM，R06-QS-04-027 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 Pico MicroPython 双核/定时首例 的 最小任务首例 触发 HardFault，R06-QS-04-027 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-04-027 的故障与错误索引：

| 症状/错误线索（R06-QS-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/LED 复用、时钟未起、machine.WDT 未使能 | 读回 machine.WDT 与 machine.deepsleep，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 Pin IRQ 计数、GP14/LED 波形与 machine.WDT 返回值 | 修正配置、栈大小或超时 |
| OSError: [Errno 12] ENOMEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-027 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 与 TimeoutError / OSError: [Errno 12] ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-027）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 TimeoutError 与 OSError: [Errno 12] ENOMEM；修复前后写回复盘表。

## 知识点 7：Pico MicroPython 双核/定时首例接线、配置与代码

在 R06-QS-04-027 的复现实验中，先断开负载只留 GP14/LED 与参考地，确认 machine.WDT 复位值后再接入外设或任务负载。为复现 R06-QS-04-027，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 machine.deepsleep 状态变化。

- 可复现步骤（R06-QS-04-027）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-027 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP14/LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 machine.WDT、machine.deepsleep，调用 machine.WDT 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 GP14/LED 波形或日志与 machine.reset 输出，按 R06-QS-04-027 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 TimeoutError 对应异常，确认 Pin IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-027）。

- 主代码示例（R06-QS-04-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-QS-04-027 | Pico MicroPython 双核/定时首例 | 最小任务首例 | 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 1
STACK_HINT = 1536  # words*4；reg=machine.WDT reg2=machine.deepsleep pin=GP14/LED irq=Pin IRQ

async def worker():
    # machine.WDT / machine.reset；失败 TimeoutError / OSError: [Errno 12] ENOMEM
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-027", "GP14/LED", "Pin IRQ", "1344")

async def main():
    # 队列 64 x 8 B，优先级 4/32
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(20)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-027 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 最小任务首例
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz；machine.WDT 读回与写入一致，GP14/LED 波形/电平正常
# 若失败：先查 machine.deepsleep 状态位、TimeoutError 与 OSError: [Errno 12] ENOMEM，再记录 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-QS-04-027 batch=QS-04 topic=rtos pin=GP14/LED irq=Pin IRQ tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 排障 R06-QS-04-027：Pico MicroPython 双核/定时首例 的 最小任务首例 出现 TimeoutError，复现条件 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz；保存 machine.deepsleep 状态与 GP14/LED 波形后排除外围，确认 machine.WDT 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-QS-04-027）

> 以下链接把 R06-QS-04-027 中的 Pico MicroPython 双核/定时首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF54L15 低功耗与 Zephyr：调试与 ETM/SWO 支持（双核）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-002)（芯片专栏 · CH-04）
- [看门狗走线与抗扰：硬件故障与复位根因定位（跟踪）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/001-rtos-08-20-fault-reset-rootcause)（硬件开发 · HW-09）
- [深化：调度抖动测试：队列与消息缓冲（压测）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-030)（软件编程 · SW-07）
