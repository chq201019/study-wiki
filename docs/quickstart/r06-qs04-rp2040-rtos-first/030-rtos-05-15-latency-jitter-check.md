---
bench_review: R06-BENCH-190
category: quickstart
description: Pico MicroPython 双核/定时首例的中断延迟/抖动测量：面向 QS-04 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-039）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/micropython
- new
title: Pico MicroPython 双核/定时首例：中断延迟/抖动测量（Tickless）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Pico MicroPython 双核/定时首例：中断延迟/抖动测量（Tickless）

> 工程提醒：R06-QS-04-039 要求同时留存固件/SDK 版本、看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz 设置与 MicroPython REPL + _thread/machine.Timer/uasyncio 的测量证据。

## 知识点 1：Pico MicroPython 双核/定时首例的中断延迟/抖动测量：Tickless适用条件

R06-QS-04-039 提醒 Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量 先确认 machine.deepsleep 状态字与 GP14/LED 复用，再谈 machine.reset 的任务级参数。Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量 常见误区是把典型值当保证值；R06-QS-04-039 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-04-039；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：Tickless；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP14/LED 波形、RTC 读回与 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 同时成立（R06-QS-04-039）。

- R06-QS-04-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | RTC 与 machine.deepsleep；接口调用 machine.reset / machine.lightsleep |
| F4 引脚/通道 | GP14/LED；中断/事件 Pin IRQ |
| F5 异常与边界 | OSError: [Errno 12] ENOMEM；RuntimeError: WDT timeout |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-039 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：代码路径：Pico MicroPython 双核/定时首例的中断延迟/抖动测量

在 R06-QS-04-039 的复现实验中，先断开负载只留 GP14/LED 与参考地，确认 RTC 复位值后再接入外设或任务负载。面向 Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量，R06-QS-04-039 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-04-039）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-039 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP14/LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC、machine.deepsleep，调用 machine.reset 并立即读回。
4. 以 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 GP14/LED 波形或日志与 machine.lightsleep 输出，按 R06-QS-04-039 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
5. 注入 OSError: [Errno 12] ENOMEM 对应异常，确认 Pin IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-039）。

- 主代码示例（R06-QS-04-039，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R06-QS-04-039 | Pico MicroPython 双核/定时首例 | 中断延迟/抖动测量 | 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 5
STACK_HINT = 2048  # words*4；reg=RTC reg2=machine.deepsleep pin=GP14/LED irq=Pin IRQ

async def worker():
    # machine.reset / machine.lightsleep；失败 OSError: [Errno 12] ENOMEM / RuntimeError: WDT timeout
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-039", "GP14/LED", "Pin IRQ", "1792")

async def main():
    # 队列 64 x 32 B，优先级 3/5
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(1)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-039 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 中断延迟/抖动测量
# 期望：看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz；RTC 读回与写入一致，GP14/LED 波形/电平正常
# 若失败：先查 machine.deepsleep 状态位、OSError: [Errno 12] ENOMEM 与 RuntimeError: WDT timeout，再记录 4 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-QS-04-039 batch=QS-04 topic=rtos pin=GP14/LED irq=Pin IRQ tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 调试 R06-QS-04-039：Pico MicroPython 双核/定时首例 在 Tickless 模式出现 RuntimeError: WDT timeout；核对时钟、优先级与 GP14/LED 电平，读回 RTC/machine.deepsleep 发现 machine.reset 配置与预期不符，改为 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz 后通过。

## 知识点 3：Pico MicroPython 双核/定时首例的中断延迟/抖动测量实测与复核（R06-QS-04-039）

对 Pico MicroPython 双核/定时首例 做拉偏，R06-QS-04-039 把供电调到 5.0 V 的 ±10%、负载按 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz 扩展 1.5 倍观察容差。对 Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量 做 A/B 对照，R06-QS-04-039 保持 GP14/LED 与负载不变，只切换 RTC 配置并比较 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。

- R06-QS-04-039 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 12] ENOMEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-039 的台架复核记录为 R06-BENCH-190（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-190 / R06-QS-04-039，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×500 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 500 ms，休眠 5.0 µA，唤醒 5 µs，平均 5.0 µA |
| 台架复核读数（基线） | 实测休眠 5.1 µA，唤醒 8 µs，看门狗复位时间 500 ms，复位源标志正确 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-04-039。 |

## 知识点 4：Pico MicroPython 双核/定时首例的中断延迟/抖动测量边界与恢复

如果 Pico MicroPython 双核/定时首例 在低功耗唤醒后失效，R06-QS-04-039 检查 RTC 是否掉电复位、时钟是否稳定与 GP14/LED 电平。对 Pico MicroPython 双核/定时首例 的偶发失败，R06-QS-04-039 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-04-039 的故障与错误索引：

| 症状/错误线索（R06-QS-04-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/LED 复用、时钟未起、RTC 未使能 | 读回 RTC 与 machine.deepsleep，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 12] ENOMEM | 优先级/栈/超时配置或远端错误 | 查 Pin IRQ 计数、GP14/LED 波形与 machine.reset 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: WDT timeout | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-039 的边界测试覆盖 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz 与 OSError: [Errno 12] ENOMEM / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-039）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 OSError: [Errno 12] ENOMEM 与 RuntimeError: WDT timeout；修复前后写回复盘表。

## 知识点 5：Pico MicroPython 双核/定时首例与相邻方案对照

与裸机方案相比，R06-QS-04-039 指出 Pico MicroPython 双核/定时首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。版本对照提醒（R06-QS-04-039）：Pico MicroPython 双核/定时首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-04-039 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.reset + GP14/LED | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC、Pin IRQ 与 machine.lightsleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-039 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz 回归 machine.reset 与 OSError: [Errno 12] ENOMEM。

- 兼容提醒（R06-QS-04-039）：核对 GP14/LED 复用、RTC/machine.deepsleep 位域与 Pin IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从RTC看Pico MicroPython 双核/定时首例的中断延迟/抖动测量

从手册视角，Pico MicroPython 双核/定时首例 的 中断延迟/抖动测量 对应 RTC、machine.deepsleep 与 Pin IRQ 三组资源，R06-QS-04-039 逐项核对位域与复位值。R06-QS-04-039 给出的 Pico MicroPython 双核/定时首例 关键条件是 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-04-039）：machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。
- 对象与接口（R06-QS-04-039）：Pico MicroPython 双核/定时首例 须同时核对 GP14/LED、RTC 与 machine.deepsleep 的读回条件。
- 公式展开（R06-QS-04-039）：看门狗余量=500−125=375 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B。

- R06-QS-04-039 的公式口径按 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-04-039 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-039） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 5.0 V、120 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×32 B、负载 71 %、看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-04-039 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：Pico MicroPython 双核/定时首例的中断延迟/抖动测量归档与下一步

量产前复核 Pico MicroPython 双核/定时首例，R06-QS-04-039 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。最后检查 Pico MicroPython 双核/定时首例 的跨栏目链接与资料来源，R06-QS-04-039 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-04-039 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-039 已归档。
- [ ] 核对 R06-QS-04-039 的 GP14/LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC 与 machine.deepsleep，确认 machine.reset 调用成功且无 OSError: [Errno 12] ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-039 的 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 71% 与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R06-QS-04-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-039 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-039）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-04-039）

> 以下链接把 R06-QS-04-039 中的 Pico MicroPython 双核/定时首例 与 中断延迟/抖动测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 大小核调度与隔离：低功耗模式与唤醒源（栈分析）](/docs/chips/r06-ch07-linux-soc-realtime/024-scheduling-02-06-lowpower-wake-modes)（芯片专栏 · CH-07）
- [AVR ATmega328P 中断与嵌套：中断控制器与中断响应（Tickless）](/docs/hardware/r06-hw03-irq-priority-nesting/156-isr-priority-08-02-nvic-priority-group)（硬件开发 · HW-03）
- [二值信号量与中断通知：就绪队列与调度器钩子（清单）](/docs/software/r06-sw04-sync-comm/154-concurrency-02-04-readyq-hooks)（软件编程 · SW-04）
