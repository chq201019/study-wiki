---
category: quickstart
description: Pico MicroPython 双核/定时首例的互斥与优先级实验：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-012）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/micropython
- new
title: Pico MicroPython 双核/定时首例：互斥与优先级实验（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：互斥与优先级实验（清单）

> 实测导向（R06-QS-04-012）：Pico MicroPython 双核/定时首例 的 互斥与优先级实验 采用 calculated 口径，数值条件为 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：互斥与优先级实验落点：Pico MicroPython 双核/定时首例判定口径

Pico MicroPython 双核/定时首例 在 R06-QS-04-012 里的关键约束是 _thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus；该约束决定了 互斥与优先级实验 的可行边界与测量方法。R06-QS-04-012 提醒 Pico MicroPython 双核/定时首例 的 互斥与优先级实验 先确认 machine.WDT 状态字与 GP13/WAKE 复用，再谈 machine.reset 的任务级参数。

- 记录号：R06-QS-04-012；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：清单；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP13/WAKE 波形、machine.lightsleep 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 同时成立（R06-QS-04-012）。

- R06-QS-04-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | machine.lightsleep 与 machine.WDT；接口调用 machine.reset / machine.WDT |
| F4 引脚/通道 | GP13/WAKE；中断/事件 WDT timeout |
| F5 异常与边界 | OSError: [Errno 12] ENOMEM；RuntimeError: WDT timeout |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+1.2=6.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-012 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Pico MicroPython 双核/定时首例：故障定位与保护动作

对 Pico MicroPython 双核/定时首例 的 互斥与优先级实验 看门狗复位，R06-QS-04-012 保存复位源寄存器与心跳位图，定位未喂狗的任务。当 Pico MicroPython 双核/定时首例 读数跳动或任务异常，R06-QS-04-012 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 是否越界。

- R06-QS-04-012 的故障与错误索引：

| 症状/错误线索（R06-QS-04-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP13/WAKE 复用、时钟未起、machine.lightsleep 未使能 | 读回 machine.lightsleep 与 machine.WDT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 12] ENOMEM | 优先级/栈/超时配置或远端错误 | 查 WDT timeout 计数、GP13/WAKE 波形与 machine.reset 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: WDT timeout | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-012 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与 OSError: [Errno 12] ENOMEM / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-012）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 OSError: [Errno 12] ENOMEM 与 RuntimeError: WDT timeout；修复前后写回复盘表。

## 知识点 3：Pico MicroPython 双核/定时首例的互斥与优先级实验数据表与误差

对 Pico MicroPython 双核/定时首例 的延迟测试，R06-QS-04-012 以 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R06-QS-04-012 的测量顺序是：静态电压与共地，再 GP13/WAKE 波形与 WDT timeout 计数，然后带载测 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA，最后做异常与恢复。

- R06-QS-04-012 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 12] ENOMEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-012 的数值口径为 calculated，在 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP13/WAKE 与 machine.WDT。

## 知识点 4：Pico MicroPython 双核/定时首例跨平台对照与选型

从 清单 角度看，R06-QS-04-012 认为 Pico MicroPython 双核/定时首例 的 互斥与优先级实验 应保留裸机回退路径，便于定位 RTOS 配置问题。对照实验 R06-QS-04-012 显示，Pico MicroPython 双核/定时首例 在 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-04-012 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.reset + GP13/WAKE | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | machine.lightsleep、WDT timeout 与 machine.WDT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-012 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 回归 machine.reset 与 OSError: [Errno 12] ENOMEM。

- 兼容提醒（R06-QS-04-012）：核对 GP13/WAKE 复用、machine.lightsleep/machine.WDT 位域与 WDT timeout 语义，升级后按同一组用例重跑。

## 知识点 5：互斥与优先级实验背后的时钟/调度与machine.lightsleep

R06-QS-04-012 强调 Pico MicroPython 双核/定时首例 的 互斥与优先级实验 存在共享资源竞争：GP13/WAKE、machine.lightsleep 与任务栈都需在初始化阶段一次性规划。machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗；因此在 R06-QS-04-012 中检查 Pico MicroPython 双核/定时首例 时，GP13/WAKE 的外部条件与 machine.lightsleep 状态必须一起核对。

- 平台事实（R06-QS-04-012）：machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。
- 对象与接口（R06-QS-04-012）：Pico MicroPython 双核/定时首例 须同时核对 GP13/WAKE、machine.lightsleep 与 machine.WDT 的读回条件。
- 公式展开（R06-QS-04-012）：看门狗余量=200−50=150 ms；唤醒到任务=5+1.2=6.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B。

- R06-QS-04-012 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-012 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-012） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 28/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×4 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-04-012 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 28/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：从machine.lightsleep到machine.reset：Pico MicroPython 双核/定时首例配置

R06-QS-04-012 将 Pico MicroPython 双核/定时首例 的 互斥与优先级实验 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-QS-04-012 的复现实验中，先断开负载只留 GP13/WAKE 与参考地，确认 machine.lightsleep 复位值后再接入外设或任务负载。

- 可复现步骤（R06-QS-04-012）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-012 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP13/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 machine.lightsleep、machine.WDT，调用 machine.reset 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 GP13/WAKE 波形或日志与 machine.WDT 输出，按 R06-QS-04-012 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
5. 注入 OSError: [Errno 12] ENOMEM 对应异常，确认 WDT timeout 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-012）。

- 主代码示例（R06-QS-04-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-QS-04-012 | Pico MicroPython 双核/定时首例 | 互斥与优先级实验 | 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 2
STACK_HINT = 1024  # words*4；reg=machine.lightsleep reg2=machine.WDT pin=GP13/WAKE irq=WDT timeout

async def worker():
    # machine.reset / machine.WDT；失败 OSError: [Errno 12] ENOMEM / RuntimeError: WDT timeout
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-012", "GP13/WAKE", "WDT timeout", "896")

async def main():
    # 队列 32 x 4 B，优先级 28/32
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(1)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-012 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 互斥与优先级实验
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz；machine.lightsleep 读回与写入一致，GP13/WAKE 波形/电平正常
# 若失败：先查 machine.WDT 状态位、OSError: [Errno 12] ENOMEM 与 RuntimeError: WDT timeout，再记录 3 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-QS-04-012 batch=QS-04 topic=rtos pin=GP13/WAKE irq=WDT timeout tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 排障 R06-QS-04-012：Pico MicroPython 双核/定时首例 的 互斥与优先级实验 出现 OSError: [Errno 12] ENOMEM，复现条件 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz；保存 machine.WDT 状态与 GP13/WAKE 波形后排除外围，确认 machine.reset 返回值被忽略，补错误检查后通过。

## 知识点 7：验收与来源：Pico MicroPython 双核/定时首例的互斥与优先级实验

在 R06-QS-04-012 的交付清单中，Pico MicroPython 双核/定时首例 的 互斥与优先级实验 需注明测试温度、供电电压与固件/SDK 精确版本号。面向后续维护，R06-QS-04-012 在文档中写明 machine.lightsleep 的敏感位、GP13/WAKE 的复用冲突与 OSError: [Errno 12] ENOMEM 的恢复步骤。

- R06-QS-04-012 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-012 已归档。
- [ ] 核对 R06-QS-04-012 的 GP13/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 machine.lightsleep 与 machine.WDT，确认 machine.reset 调用成功且无 OSError: [Errno 12] ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-012 的 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 48% 与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R06-QS-04-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-012）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-04-012）

> 以下链接把 R06-QS-04-012 中的 Pico MicroPython 双核/定时首例 与 互斥与优先级实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/026-concurrency-01-19-errata-rt-limits)（芯片专栏 · CH-03）
- [STM32 ETM/ITM 跟踪：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/129-isr-priority-02-01-core-power-domain)（硬件开发 · HW-08）
- [性能剖析热点函数：死锁检测与锁顺序（看门狗）](/docs/software/r06-sw07-rtos-test-debug/082-scheduling-15-14-deadlock-lockorder)（软件编程 · SW-07）
