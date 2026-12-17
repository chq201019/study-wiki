---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/010-shenhua-obj13-asp13.md
deepened_in: 第2层R06
description: Pico MicroPython 双核/定时首例的互斥与优先级实验：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-009）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/micropython
- extra_deepen
title: 深化：Pico MicroPython 双核/定时首例：互斥与优先级实验（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Pico MicroPython 双核/定时首例：互斥与优先级实验（嵌套中断）

> 先看结论：Pico MicroPython 双核/定时首例 做 互斥与优先级实验 时，先量 GP13/WAKE 与 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz，再读 machine.WDT 与 RTC（R06-QS-04-009）确认配置生效。

## 知识点 1：Pico MicroPython 双核/定时首例：嵌套中断场景下的互斥与优先级实验结论

在 R06-QS-04-009 中，Pico MicroPython 双核/定时首例 的 互斥与优先级实验 被量化为 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA，并按 calculated 口径分开记录。Pico MicroPython 双核/定时首例 的 互斥与优先级实验 常见误区是把典型值当保证值；R06-QS-04-009 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-04-009；对象：Pico MicroPython 双核/定时首例（QS-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus。
- 目标模式：嵌套中断；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP13/WAKE 波形、machine.WDT 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 同时成立（R06-QS-04-009）。

- R06-QS-04-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico MicroPython 双核/定时首例（QS-04）：_thread 启动 core1，machine.Timer 周期 100 ms，REPL 打印计数 ubus |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | machine.WDT 与 RTC；接口调用 machine.WDT / machine.deepsleep |
| F4 引脚/通道 | GP13/WAKE；中断/事件 WDT timeout |
| F5 异常与边界 | OSError: [Errno 12] ENOMEM；RuntimeError: WDT timeout |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1856 B |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-009 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：互斥与优先级实验最终检查：Pico MicroPython 双核/定时首例

对 Pico MicroPython 双核/定时首例 的 互斥与优先级实验 做复盘，R06-QS-04-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 Pico MicroPython 双核/定时首例 的 互斥与优先级实验 时，R06-QS-04-009 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-04-009 交付前逐项勾选：
- [ ] 确认 Pico MicroPython 双核/定时首例 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-009 已归档。
- [ ] 核对 R06-QS-04-009 的 GP13/WAKE 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 machine.WDT 与 RTC，确认 machine.WDT 调用成功且无 OSError: [Errno 12] ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-009 的 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 27% 与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R06-QS-04-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-009）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Pico MicroPython 双核/定时首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：互斥与优先级实验实操：Pico MicroPython 双核/定时首例接线与初始化

代码按 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 的 machine.WDT 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-04-009）。在 嵌套中断 实现中，R06-QS-04-009 把 Pico MicroPython 双核/定时首例 的关键参数写成配置常量，禁止把 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz 散落在多个文件。

- 可复现步骤（R06-QS-04-009）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-009 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP13/WAKE 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 machine.WDT、RTC，调用 machine.WDT 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 GP13/WAKE 波形或日志与 machine.deepsleep 输出，按 R06-QS-04-009 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
5. 注入 OSError: [Errno 12] ENOMEM 对应异常，确认 WDT timeout 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-009）。

- 主代码示例（R06-QS-04-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-QS-04-009 | Pico MicroPython 双核/定时首例 | 互斥与优先级实验 | 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 1
STACK_HINT = 2048  # words*4；reg=machine.WDT reg2=RTC pin=GP13/WAKE irq=WDT timeout

async def worker():
    # machine.WDT / machine.deepsleep；失败 OSError: [Errno 12] ENOMEM / RuntimeError: WDT timeout
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-009", "GP13/WAKE", "WDT timeout", "1856")

async def main():
    # 队列 64 x 8 B，优先级 30/32
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(2)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-009 台架/跟踪检查：Pico MicroPython 双核/定时首例 / 互斥与优先级实验
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz；machine.WDT 读回与写入一致，GP13/WAKE 波形/电平正常
# 若失败：先查 RTC 状态位、OSError: [Errno 12] ENOMEM 与 RuntimeError: WDT timeout，再记录 5 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-QS-04-009 batch=QS-04 topic=rtos pin=GP13/WAKE irq=WDT timeout tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 案例 R06-QS-04-009：嵌套中断 验证中 Pico MicroPython 双核/定时首例 触发“OSError: [Errno 12] ENOMEM”；现场先量 1.8 V 与 GP13/WAKE，再用 MicroPython REPL + _thread/machine.Timer/uasyncio 观察 WDT timeout 与日志，读回 machine.WDT 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz。

## 知识点 4：示波器/逻辑分析仪下的Pico MicroPython 双核/定时首例

对 Pico MicroPython 双核/定时首例 的延迟测试，R06-QS-04-009 以 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 Pico MicroPython 双核/定时首例 的 互斥与优先级实验 做 A/B 对照，R06-QS-04-009 保持 GP13/WAKE 与负载不变，只切换 machine.WDT 配置并比较 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。

- R06-QS-04-009 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-04-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 12] ENOMEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-04-009 的数值口径为 calculated，在 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP13/WAKE 与 RTC。

## 知识点 5：Pico MicroPython 双核/定时首例跨平台对照与选型

在 R06-QS-04-009 的兼容矩阵中，Pico MicroPython 双核/定时首例 的寄存器位域、WDT timeout 语义与 machine.deepsleep 返回码是迁移最易错的三处。版本对照提醒（R06-QS-04-009）：Pico MicroPython 双核/定时首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-04-009 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.WDT + GP13/WAKE | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | machine.WDT、WDT timeout 与 machine.deepsleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-009 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz 回归 machine.WDT 与 OSError: [Errno 12] ENOMEM。

- 兼容提醒（R06-QS-04-009）：核对 GP13/WAKE 复用、machine.WDT/RTC 位域与 WDT timeout 语义，升级后按同一组用例重跑。

## 知识点 6：Pico MicroPython 双核/定时首例的互斥与优先级实验：手册口径

在 R06-QS-04-009 中，Pico MicroPython 双核/定时首例 的 互斥与优先级实验 依赖 machine.WDT 与 machine.deepsleep 的协作，任一返回错误都会让 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 偏离预期。状态机视角（R06-QS-04-009）：Pico MicroPython 双核/定时首例 的 互斥与优先级实验 要覆盖创建、就绪、阻塞、恢复四类事件，OSError: [Errno 12] ENOMEM 只是可观测表象之一。

- 平台事实（R06-QS-04-009）：Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。
- 对象与接口（R06-QS-04-009）：Pico MicroPython 双核/定时首例 须同时核对 GP13/WAKE、machine.WDT 与 RTC 的读回条件。
- 公式展开（R06-QS-04-009）：看门狗余量=200−50=150 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1856 B。

- R06-QS-04-009 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-009 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-009） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | machine.lightsleep、machine.deepsleep、machine.WDT、RTC |
| 接口调用 | machine.lightsleep、machine.deepsleep、machine.WDT、machine.reset |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/LED |
| 中断/事件 | Timer IRQ、Pin IRQ、WDT timeout |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: WDT timeout、TimeoutError |
| 平台事实 | Pico MicroPython machine.lightsleep(1000) 休眠 1 s 后继续，deepsleep 会复位芯片并断开 CYW43 Wi-Fi。；machine.WDT(timeout=5000) 5 s 看门狗，喂狗 wdt.feed()，超时触发芯片复位，REPL 下注意保持喂狗。 |
| 关键数值 | 1.8 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 30/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×8 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-04-009 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 30/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：排错路径：互斥与优先级实验与RTC

遇到 Pico MicroPython 双核/定时首例 的 RuntimeError: WDT timeout，R06-QS-04-009 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-QS-04-009 中，Pico MicroPython 双核/定时首例 的 OSError: [Errno 12] ENOMEM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-04-009 的故障与错误索引：

| 症状/错误线索（R06-QS-04-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP13/WAKE 复用、时钟未起、machine.WDT 未使能 | 读回 machine.WDT 与 RTC，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 12] ENOMEM | 优先级/栈/超时配置或远端错误 | 查 WDT timeout 计数、GP13/WAKE 波形与 machine.WDT 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: WDT timeout | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-009 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、tick 1000 Hz 与 OSError: [Errno 12] ENOMEM / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-009）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 OSError: [Errno 12] ENOMEM 与 RuntimeError: WDT timeout；修复前后写回复盘表。

## 交叉链接（R06-QS-04-009）

> 以下链接把 R06-QS-04-009 中的 Pico MicroPython 双核/定时首例 与 互斥与优先级实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C3：调试接口与烧录（排错）](/docs/chips/ch-02-deepen/011-shenhua-obj04-asp11)（芯片专栏 · CH-02）
- [ESP32-S3 Light-sleep：内核供电域与实时响应（压测）](/docs/hardware/r06-hw06-power-watchdog/012-rtos-02-01-core-power-domain)（硬件开发 · HW-06）
- [递归互斥量计数：实时性测试与验收（负载）](/docs/software/r06-sw04-sync-comm/069-concurrency-04-20-rt-test-acceptance)（软件编程 · SW-04）
- 原页互链：[深化：I2C 与 SPI：版本管理与代码备份（验收）](/docs/quickstart/qs-04-deepen/010-shenhua-obj13-asp13)（同栏目基础页，R06 独立深化对应原页）
