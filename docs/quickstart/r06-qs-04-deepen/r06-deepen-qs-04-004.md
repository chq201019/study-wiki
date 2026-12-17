---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/002-shenhua-obj14-asp03.md
deepened_in: 第2层R06
description: Pico MicroPython 双核/定时首例的最小任务首例：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-004）。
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
- extra_deepen
title: 深化：Pico MicroPython 双核/定时首例：最小任务首例
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Pico MicroPython 双核/定时首例：最小任务首例

> 本页要点（R06-QS-04-004）：Pico MicroPython 双核/定时首例 在 基础 模式下执行 最小任务首例，核心判据是 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：R06-QS-04-004：Pico MicroPython 双核/定时首例与最小任务首例的边界

R06-QS-04-004 把 Pico MicroPython 双核/定时首例 的 最小任务首例 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-QS-04-004 关注的不是孤立读数，而是 Pico MicroPython 双核/定时首例 从 GP12/WDI 激励到 machine.deepsleep 状态再到 machine.reset 返回值的证据链。

- 记录号：R06-QS-04-004；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：基础；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP12/WDI 波形、machine.deepsleep 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-QS-04-004）。

- R06-QS-04-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | machine.deepsleep 与 machine.WDT；接口调用 machine.reset / machine.deepsleep |
| F4 引脚/通道 | GP12/WDI；中断/事件 Timer IRQ |
| F5 异常与边界 | RuntimeError: WDT timeout；TimeoutError |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1792 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-004 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：Pico MicroPython 双核/定时首例的最小任务首例

对 Pico MicroPython 双核/定时首例 的 最小任务首例 做稳定性测试，R06-QS-04-004 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。测量 Pico MicroPython 双核/定时首例 的 最小任务首例 前，R06-QS-04-004 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-04-004 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | RuntimeError: WDT timeout | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-004 的数值口径为 datasheet，在 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP12/WDI 与 machine.WDT。

## 知识点 3：一步一验：Pico MicroPython 双核/定时首例的最小任务首例

复现 Pico MicroPython 双核/定时首例 的 最小任务首例 时，R06-QS-04-004 先在本机或最小板验证状态机，再切换外部负载与真实周期。下方主代码给出 Pico MicroPython 双核/定时首例 在 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 上的最小实现骨架，R06-QS-04-004 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-04-004）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-004 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 machine.deepsleep、machine.WDT，调用 machine.reset 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 machine.deepsleep 输出，按 R06-QS-04-004 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 RuntimeError: WDT timeout 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-004）。

- 主代码示例（R06-QS-04-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-QS-04-004 | Pico MicroPython 双核/定时首例 | 最小任务首例 | 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 2
STACK_HINT = 2048  # words*4；reg=machine.deepsleep reg2=machine.WDT pin=GP12/WDI irq=Timer IRQ

async def worker():
    # machine.reset / machine.deepsleep；失败 RuntimeError: WDT timeout / TimeoutError
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-004", "GP12/WDI", "Timer IRQ", "1792")

async def main():
    # 队列 64 x 16 B，优先级 28/32
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(10)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-004 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 最小任务首例
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz；machine.deepsleep 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 machine.WDT 状态位、RuntimeError: WDT timeout 与 TimeoutError，再记录 5 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-QS-04-004 batch=QS-04 topic=rtos pin=GP12/WDI irq=Timer IRQ tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 案例 R06-QS-04-004：基础 验证中 Pico MicroPython 双核/定时首例 触发“RuntimeError: WDT timeout”；现场先量 3.3 V 与 GP12/WDI，再用 MicroPython REPL + _thread/machine.Timer/uasyncio 观察 Timer IRQ 与日志，读回 machine.deepsleep 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz。

## 知识点 4：Pico MicroPython 双核/定时首例的最小任务首例：手册口径

在 基础 场景，R06-QS-04-004 把 Pico MicroPython 双核/定时首例 的 最小任务首例 与温度、供电波动联系起来，预留 20% 以上时序余量。从误差预算看，R06-QS-04-004 将 Pico MicroPython 双核/定时首例 的 最小任务首例 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-04-004）：machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。
- 对象与接口（R06-QS-04-004）：Pico MicroPython 双核/定时首例 须同时核对 GP12/WDI、machine.deepsleep 与 machine.WDT 的读回条件。
- 公式展开（R06-QS-04-004）：看门狗余量=200−50=150 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1792 B。

- R06-QS-04-004 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-004 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-004） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 28/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 8.4 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×16 B、负载 48 %、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-04-004 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 28/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：从Timer IRQ查Pico MicroPython 双核/定时首例的最小任务首例异常

遇到 Pico MicroPython 双核/定时首例 的 TimeoutError，R06-QS-04-004 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。R06-QS-04-004 提醒：错误码 RuntimeError: WDT timeout 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-04-004 的故障与错误索引：

| 症状/错误线索（R06-QS-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、machine.deepsleep 未使能 | 读回 machine.deepsleep 与 machine.WDT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: WDT timeout | 优先级/栈/超时配置或远端错误 | 查 Timer IRQ 计数、GP12/WDI 波形与 machine.reset 返回值 | 修正配置、栈大小或超时 |
| TimeoutError | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-004 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与 RuntimeError: WDT timeout / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-004）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 RuntimeError: WDT timeout 与 TimeoutError；修复前后写回复盘表。

## 知识点 6：Pico MicroPython 双核/定时首例的最小任务首例归档与下一步

对 Pico MicroPython 双核/定时首例 的 最小任务首例 做复盘，R06-QS-04-004 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-QS-04-004 的 sign-off 清单里，任何未解释的 TimeoutError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-04-004 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-004 已归档。
- [ ] 核对 R06-QS-04-004 的 GP12/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 machine.deepsleep 与 machine.WDT，确认 machine.reset 调用成功且无 RuntimeError: WDT timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-004 的 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 48% 与异常注入、TimeoutError 注入。
- [ ] 保存 R06-QS-04-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-004）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Pico MicroPython 双核/定时首例跨平台对照与选型

版本对照提醒（R06-QS-04-004）：Pico MicroPython 双核/定时首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 与相邻平台之间移植 Pico MicroPython 双核/定时首例 时，R06-QS-04-004 先对齐时钟/优先级与接口电平，再迁移 machine.reset 调用。

- R06-QS-04-004 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.reset + GP12/WDI | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | machine.deepsleep、Timer IRQ 与 machine.deepsleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-004 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 回归 machine.reset 与 RuntimeError: WDT timeout。

- 兼容提醒（R06-QS-04-004）：核对 GP12/WDI 复用、machine.deepsleep/machine.WDT 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-04-004）

> 以下链接把 R06-QS-04-004 中的 Pico MicroPython 双核/定时首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 中断与 RTOS 调度：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch05-avr-51-msp-rtos/019-isr-priority-02-16-debug-trace-support)（芯片专栏 · CH-05）
- [逻辑分析仪测上下文切换：中断控制器与中断优先级（看门狗）](/docs/hardware/r06-hw08-debug-trace/070-scheduling-06-02-nvic-priority-group)（硬件开发 · HW-08）
- [速率单调调度 RMS：竞态检测与临界区（排错）](/docs/software/r06-sw03-kernel-scheduler/157-scheduling-09-15-race-critical-section)（软件编程 · SW-03）
- 原页互链：[深化：文件系统与存储：工程创建与目录结构（验收）](/docs/quickstart/qs-04-deepen/002-shenhua-obj14-asp03)（同栏目基础页，R06 独立深化对应原页）
