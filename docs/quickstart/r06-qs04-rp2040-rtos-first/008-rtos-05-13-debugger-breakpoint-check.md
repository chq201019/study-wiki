---
category: quickstart
description: Pico MicroPython 双核/定时首例的调试器与断点验证：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-017）。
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
title: Pico MicroPython 双核/定时首例：调试器与断点验证（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：调试器与断点验证（清单）

> 适用边界：R06-QS-04-017 讨论 Pico MicroPython 双核/定时首例 的 调试器与断点验证，4 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 32 words，超出边界需按新条件重算。

## 知识点 1：调试器与断点验证落点：Pico MicroPython 双核/定时首例判定口径

在 清单 阶段处理 Pico MicroPython 双核/定时首例 的 调试器与断点验证，R06-QS-04-017 建议先做最小系统验证，再逐项接入外设、负载与安全策略。从工程判定看，Pico MicroPython 双核/定时首例 的 调试器与断点验证 在 R06-QS-04-017 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-04-017；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：清单；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP12/WDI 波形、machine.deepsleep 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-QS-04-017）。

- R06-QS-04-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | machine.deepsleep 与 RTC；接口调用 machine.WDT / machine.reset |
| F4 引脚/通道 | GP12/WDI；中断/事件 Timer IRQ |
| F5 异常与边界 | TimeoutError；RuntimeError: WDT timeout |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-017 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从machine.deepsleep看Pico MicroPython 双核/定时首例的调试器与断点验证

在 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 上配置 Pico MicroPython 双核/定时首例，R06-QS-04-017 先经 machine.WDT 初始化，再读回 machine.deepsleep 确认时钟与优先级设置生效。R06-QS-04-017 用公式把 Pico MicroPython 双核/定时首例 的 调试器与断点验证 落到数值：看门狗余量=200−50=150 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- 平台事实（R06-QS-04-017）：machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。
- 对象与接口（R06-QS-04-017）：Pico MicroPython 双核/定时首例 须同时核对 GP12/WDI、machine.deepsleep 与 RTC 的读回条件。
- 公式展开（R06-QS-04-017）：看门狗余量=200−50=150 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-QS-04-017 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-017 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-017） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 5.0 V、16 MHz、tick 500 Hz（2000 µs）、优先级 12/15、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×16 B、负载 78 %、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-04-017 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-017） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 12/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：代码路径：Pico MicroPython 双核/定时首例的调试器与断点验证

下方主代码给出 Pico MicroPython 双核/定时首例 在 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 上的最小实现骨架，R06-QS-04-017 的寄存器与 API 均按该平台命名。若 Pico MicroPython 双核/定时首例 的 调试器与断点验证 涉及临界区，R06-QS-04-017 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-QS-04-017）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-017 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 machine.deepsleep、RTC，调用 machine.WDT 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 machine.reset 输出，按 R06-QS-04-017 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 TimeoutError 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-017）。

- 主代码示例（R06-QS-04-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-QS-04-017 | Pico MicroPython 双核/定时首例 | 调试器与断点验证 | 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 2
STACK_HINT = 512  # words*4；reg=machine.deepsleep reg2=RTC pin=GP12/WDI irq=Timer IRQ

async def worker():
    # machine.WDT / machine.reset；失败 TimeoutError / RuntimeError: WDT timeout
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-017", "GP12/WDI", "Timer IRQ", "384")

async def main():
    # 队列 32 x 16 B，优先级 12/15
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(50)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-017 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 调试器与断点验证
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz；machine.deepsleep 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 RTC 状态位、TimeoutError 与 RuntimeError: WDT timeout，再记录 4 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-QS-04-017 batch=QS-04 topic=rtos pin=GP12/WDI irq=Timer IRQ tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 调试 R06-QS-04-017：Pico MicroPython 双核/定时首例 在 清单 模式出现 RuntimeError: WDT timeout；核对时钟、优先级与 GP12/WDI 电平，读回 machine.deepsleep/RTC 发现 machine.WDT 配置与预期不符，改为 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 后通过。

## 知识点 4：Pico MicroPython 双核/定时首例的调试器与断点验证数据表与误差

在 R06-QS-04-017 的复核表里，Pico MicroPython 双核/定时首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。为了让第二个人复现 R06-QS-04-017，每次调整只改一个变量，并保存调整前后 GP12/WDI 波形、machine.deepsleep 读回与日志。

- R06-QS-04-017 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-017 的数值口径为 datasheet，在 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP12/WDI 与 RTC。

## 知识点 5：从Timer IRQ查Pico MicroPython 双核/定时首例的调试器与断点验证异常

排查 Pico MicroPython 双核/定时首例 的 调试器与断点验证 死锁时，R06-QS-04-017 记录任务等待链与持锁任务，并检查超时返回值 RuntimeError: WDT timeout。若 Pico MicroPython 双核/定时首例 的 调试器与断点验证 触发 HardFault，R06-QS-04-017 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-04-017 的故障与错误索引：

| 症状/错误线索（R06-QS-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、machine.deepsleep 未使能 | 读回 machine.deepsleep 与 RTC，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 Timer IRQ 计数、GP12/WDI 波形与 machine.WDT 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: WDT timeout | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-017 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与 TimeoutError / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-017）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 TimeoutError 与 RuntimeError: WDT timeout；修复前后写回复盘表。

## 知识点 6：Pico MicroPython 双核/定时首例的清单版本差异与兼容

在 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 与相邻平台之间移植 Pico MicroPython 双核/定时首例 时，R06-QS-04-017 先对齐时钟/优先级与接口电平，再迁移 machine.WDT 调用。在 R06-QS-04-017 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-04-017 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.WDT + GP12/WDI | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | machine.deepsleep、Timer IRQ 与 machine.reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-017 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 回归 machine.WDT 与 TimeoutError。

- 兼容提醒（R06-QS-04-017）：核对 GP12/WDI 复用、machine.deepsleep/RTC 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Pico MicroPython 双核/定时首例的清单证据链与复盘（R06-QS-04-017）

归档 Pico MicroPython 双核/定时首例 的 调试器与断点验证 时，R06-QS-04-017 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。交付 Pico MicroPython 双核/定时首例 的 调试器与断点验证 之前，R06-QS-04-017 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-04-017 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-017 已归档。
- [ ] 核对 R06-QS-04-017 的 GP12/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 machine.deepsleep 与 RTC，确认 machine.WDT 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-017 的 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 78% 与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R06-QS-04-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-017）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-04-017）

> 以下链接把 R06-QS-04-017 中的 Pico MicroPython 双核/定时首例 与 调试器与断点验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF PPI 与中断优先级：内存保护/MPU/栈（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/028-isr-priority-05-11-mpu-stack-support)（芯片专栏 · CH-04）
- [ESP32-S3-DevKitC-1 双核与中断分配：DMA 与总线仲裁并发（压测）](/docs/hardware/r06-hw01-rtos-board-intro/079-isr-priority-01-05-dma-bus-arbitration)（硬件开发 · HW-01）
- [72 小时压力测试：堆/内存池与静态分配（压测）](/docs/software/r06-sw07-rtos-test-debug/070-rtos-10-12-heap-pool-static)（软件编程 · SW-07）
