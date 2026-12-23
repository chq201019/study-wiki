---
category: course
description: 阶段项目：多任务采集控制器的低功耗与 tickless 实验：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- course
- cr-04
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/course
- new
title: 阶段项目：多任务采集控制器：低功耗与 tickless 实验（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 阶段项目：多任务采集控制器：低功耗与 tickless 实验（看门狗）

> 阅读提示：属于课程路线 · CR-04「嵌入式全栈学习路线之 RTOS 与并发阶段：裸机→状态机→RTOS→同步→实时性→多核」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：阶段项目：多任务采集控制器 · 低功耗与 tickless 实验：看门狗结论与边界

对阶段项目：多任务采集控制器的低功耗与 tickless 实验，先把看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。面向阶段项目：多任务采集控制器的低功耗与 tickless 实验，不用“应该能跑”判断，而要求 WAKE_PIN 波形、电流采样表读回与日志三类证据。

- 记录号：；对象：阶段项目：多任务采集控制器（CR-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：1 kHz 控制 + 100 Hz 采集 + 10 Hz 通信，72 h 稳定运行验收。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：WAKE_PIN 波形、电流采样表读回与看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 阶段项目：多任务采集控制器（CR-04）：1 kHz 控制 + 100 Hz 采集 + 10 Hz 通信，72 h 稳定运行验收 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | 电流采样表与看门狗测试表；接口调用进入 Stop 2 测电流 / 测 GPIO 唤醒延迟 |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | 唤醒失败；休眠电流偏高 |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：阶段项目：多任务采集控制器的低功耗与 tickless 实验：手册口径

理解阶段项目：多任务采集控制器的低功耗与 tickless 实验可先画时序：进入 Stop 2 测电流触发→WAKE_PIN 变化→EXTI15_10_IRQn 置位→测 GPIO 唤醒延迟处理并回读电流采样表。给出的阶段项目：多任务采集控制器关键条件是看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实：课程 l7 实验：看门狗 500 ms 超时，注入任务阻塞 1 s 验证复位，读 RCC_CSR IWDGRSTF 标志。
- 对象与接口：阶段项目：多任务采集控制器须同时核对 WAKE_PIN、电流采样表与看门狗测试表的读回条件。
- 公式展开：看门狗余量=200−50=150 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B。

- 的公式口径按看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | 低功耗实验记录表、电流采样表、看门狗测试表、唤醒延迟表 |
| 接口调用 | 进入 Stop 2 测电流、记录平均电流与续航、触发看门狗复位并查标志、测 GPIO 唤醒延迟 |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | 看门狗误复位、唤醒失败、休眠电流偏高 |
| 平台事实 | 课程 l6 实验：STM32L4 Stop 2 测 1.1 µA，LPTIM 30 µs 唤醒，1000 次唤醒平均电流 12 µA。；课程 l7 实验：看门狗 500 ms 超时，注入任务阻塞 1 s 验证复位，读 RCC_CSR IWDGRSTF 标志。|
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 1/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×4 B、负载 48 %、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：阶段项目：多任务采集控制器的低功耗与 tickless 实验数据表与误差

在的复核表里，阶段项目：多任务采集控制器的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。复核阶段项目：多任务采集控制器的低功耗与 tickless 实验时，对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | 唤醒失败 | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 calculated，在看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 WAKE_PIN 与看门狗测试表。

## 知识点 4：从EXTI15_10_IRQn查阶段项目：多任务采集控制器的低功耗与 tickless 实验异常

在的排错记录里，阶段项目：多任务采集控制器的低功耗与 tickless 实验多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。当阶段项目：多任务采集控制器读数跳动或任务异常，优先检查去耦与地回流，再核对看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 是否越界。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、电流采样表未使能 | 读回电流采样表与看门狗测试表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 唤醒失败 | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、WAKE_PIN 波形与进入 Stop 2 测电流返回值 | 修正配置、栈大小或超时 |
| 休眠电流偏高 | 负载过高/互斥竞争/时序抖动 | 记录看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与唤醒失败 / 休眠电流偏高，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常唤醒失败与休眠电流偏高；修复前后写回复盘表。

## 知识点 5：阶段项目：多任务采集控制器的看门狗版本差异与兼容

在的 API 对照中，阶段项目：多任务采集控制器的进入 Stop 2 测电流与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若把阶段项目：多任务采集控制器迁移到其他平台，要求复用同一组看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 用例，比较 WAKE_PIN 时序与唤醒失败处理差异。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 进入 Stop 2 测电流 + WAKE_PIN | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 电流采样表、EXTI15_10_IRQn 与测 GPIO 唤醒延迟语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 回归进入 Stop 2 测电流与唤醒失败。

- 兼容提醒：核对 WAKE_PIN 复用、电流采样表/看门狗测试表位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：阶段项目：多任务采集控制器的低功耗与 tickless 实验

 将阶段项目：多任务采集控制器的低功耗与 tickless 实验实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。接线前在中用万用表确认 3.3 V 极性、共地与 WAKE_PIN 无短路，再上电执行进入 Stop 2 测电流初始化。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入电流采样表、看门狗测试表，调用进入 Stop 2 测电流并立即读回。
4. 以看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与测 GPIO 唤醒延迟输出，按记录看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入唤醒失败对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 阶段项目：多任务采集控制器 | 低功耗与 tickless 实验 | 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 1
QUEUE_LEN = 16
ITEM_B = 4

def setup():
    # reg=电流采样表 reg2=看门狗测试表 pin=WAKE_PIN irq=EXTI15_10_IRQn；进入 Stop 2 测电流 / 测 GPIO 唤醒延迟
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：唤醒失败 / 休眠电流偏高；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "WAKE_PIN", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI15_10_IRQn")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：阶段项目：多任务采集控制器 / 低功耗与 tickless 实验
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；电流采样表 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 看门狗测试表 状态位、唤醒失败 与 休眠电流偏高，再记录 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 96 words
echo "case= batch=CR-04 topic=rtos pin=WAKE_PIN irq=EXTI15_10_IRQn tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例：看门狗验证中阶段项目：多任务采集控制器触发“唤醒失败”；现场先量 3.3 V 与 WAKE_PIN，再用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器观察 EXTI15_10_IRQn 与日志，读回电流采样表发现配置位未生效，修正后恢复看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz。

## 知识点 7：交付前检查：阶段项目：多任务采集控制器的低功耗与 tickless 实验

维护建议：为阶段项目：多任务采集控制器的低功耗与 tickless 实验建立月度回归，覆盖唤醒失败、休眠电流偏高与看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 三类回归项。把阶段项目：多任务采集控制器交接给团队时，附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 仿真器版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认阶段项目：多任务采集控制器型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回电流采样表与看门狗测试表，确认进入 Stop 2 测电流调用成功且无唤醒失败。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成看门狗边界测试：3.3 V 拉偏、负载 48% 与异常注入、休眠电流偏高注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向阶段项目：多任务采集控制器的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的阶段项目：多任务采集控制器与低功耗与 tickless 实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [双核核间死锁案例：调试跟踪接口与 SWO/ETM（多任务）](/docs/hardware/r06-hw10-rtos-fault-cases/029-concurrency-05-10-debug-trace-port)（硬件开发 · HW-10）
- [RwLock 与原子类型：上下文切换与 CPU 负载（看门狗）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-007)（软件编程 · SW-02）
- [ATmega328P FreeRTOS 移植：勘误与实时性限制（排错）](/docs/chips/r06-ch05-avr-51-msp-rtos/035-rtos-kernel-01-19-errata-rt-limits)（芯片专栏 · CH-05）

---

**上一篇**：[裸机状态机到 RTOS 迁移：学习计划与面试复盘（低功耗）](./105-rtos-kernel-01-20-study-plan-interview.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[阶段项目：多任务采集控制器：栈溢出与故障实验（跟踪）](./107-rtos-06-13-stack-fault-lab.md)
