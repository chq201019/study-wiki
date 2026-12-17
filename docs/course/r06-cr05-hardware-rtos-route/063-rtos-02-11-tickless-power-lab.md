---
category: course
description: 复位与看门狗路线的低功耗与 tickless 实验：面向 CR-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-05-063）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/safety
- safety
- platform/course
- new
title: 复位与看门狗路线：低功耗与 tickless 实验（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 复位与看门狗路线：低功耗与 tickless 实验（栈分析）

> 范围声明：R06-CR-05-063 只覆盖 复位与看门狗路线 的 低功耗与 tickless 实验，寄存器、引脚与 RTOS 参数按 课程路线（RTOS 教学与实验记录） 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：复位与看门狗路线的低功耗与 tickless 实验（R06-CR-05-063）

从工程判定看，复位与看门狗路线 的 低功耗与 tickless 实验 在 R06-CR-05-063 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-CR-05-063 关注的不是孤立读数，而是 复位与看门狗路线 从 WDI 激励到 唤醒延迟表 状态再到 测 GPIO 唤醒延迟 返回值的证据链。

- 记录号：R06-CR-05-063；对象：复位与看门狗路线（CR-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NRST RC 1 ms、IWDG 819 ms、WWDG 窗口与复位源诊断。
- 目标模式：栈分析；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：WDI 波形、唤醒延迟表 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 同时成立（R06-CR-05-063）。

- R06-CR-05-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 复位与看门狗路线（CR-05）：NRST RC 1 ms、IWDG 819 ms、WWDG 窗口与复位源诊断 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | 唤醒延迟表 与 电流采样表；接口调用 测 GPIO 唤醒延迟 / 触发看门狗复位并查标志 |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | 休眠电流偏高；看门狗误复位 |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 576 B |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-05-063 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：复位与看门狗路线的低功耗与 tickless 实验实测与复核（R06-CR-05-063）

复核 复位与看门狗路线 的 低功耗与 tickless 实验 时，R06-CR-05-063 对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。针对 复位与看门狗路线 的 低功耗与 tickless 实验，R06-CR-05-063 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CR-05-063 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CR-05-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | 休眠电流偏高 | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CR-05-063 的数值口径为 calculated，在 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 WDI 与 电流采样表。

## 知识点 3：复位与看门狗路线的低功耗与 tickless 实验：手册口径

在 R06-CR-05-063 中，复位与看门狗路线 的 低功耗与 tickless 实验 依赖 测 GPIO 唤醒延迟 与 触发看门狗复位并查标志 的协作，任一返回错误都会让 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 偏离预期。R06-CR-05-063 强调 复位与看门狗路线 的 低功耗与 tickless 实验 存在共享资源竞争：WDI、唤醒延迟表 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CR-05-063）：课程 l6 实验：STM32L4 Stop 2 测 1.1 µA，LPTIM 30 µs 唤醒，1000 次唤醒平均电流 12 µA。
- 对象与接口（R06-CR-05-063）：复位与看门狗路线 须同时核对 WDI、唤醒延迟表 与 电流采样表 的读回条件。
- 公式展开（R06-CR-05-063）：看门狗余量=100−25=75 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 576 B。

- R06-CR-05-063 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-05-063 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-05-063） | 课程路线（RTOS 教学与实验记录） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | 低功耗实验记录表、电流采样表、看门狗测试表、唤醒延迟表 |
| 接口调用 | 进入 Stop 2 测电流、记录平均电流与续航、触发看门狗复位并查标志、测 GPIO 唤醒延迟 |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | 看门狗误复位、唤醒失败、休眠电流偏高 |
| 平台事实 | 课程 l6 实验：STM32L4 Stop 2 测 1.1 µA，LPTIM 30 µs 唤醒，1000 次唤醒平均电流 12 µA。；课程 l7 实验：看门狗 500 ms 超时，注入任务阻塞 1 s 验证复位，读 RCC_CSR IWDGRSTF 标志。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×16 B、负载 27 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-CR-05-063 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-05-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：一步一验：复位与看门狗路线的低功耗与 tickless 实验

R06-CR-05-063 将 复位与看门狗路线 的 低功耗与 tickless 实验 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。面向 复位与看门狗路线 的 低功耗与 tickless 实验，R06-CR-05-063 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CR-05-063）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-05-063 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 唤醒延迟表、电流采样表，调用 测 GPIO 唤醒延迟 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 触发看门狗复位并查标志 输出，按 R06-CR-05-063 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
5. 注入 休眠电流偏高 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-05-063）。

- 主代码示例（R06-CR-05-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-05-063 | 复位与看门狗路线 | 低功耗与 tickless 实验 | 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 3
QUEUE_LEN = 8
ITEM_B = 16

def setup():
    # reg=唤醒延迟表 reg2=电流采样表 pin=WDI irq=WDT_IRQHandler；测 GPIO 唤醒延迟 / 触发看门狗复位并查标志
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：休眠电流偏高 / 看门狗误复位；栈余 576 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-05-063", "pin", "WDI", "prio", prio, "q_bytes", q_bytes, "irq", "WDT_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-05-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-05-063 台架/跟踪检查：复位与看门狗路线 / 低功耗与 tickless 实验
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz；唤醒延迟表 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 电流采样表 状态位、休眠电流偏高 与 看门狗误复位，再记录 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-CR-05-063 batch=CR-05 topic=rtos pin=WDI irq=WDT_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-05-063：复位与看门狗路线 在 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 下偶发失败，错误 休眠电流偏高；日志对齐定位到 电流采样表 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：异常定位：复位与看门狗路线的休眠电流偏高

在 R06-CR-05-063 的排错记录里，复位与看门狗路线 的 低功耗与 tickless 实验 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。遇到 复位与看门狗路线 的 看门狗误复位，R06-CR-05-063 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CR-05-063 的故障与错误索引：

| 症状/错误线索（R06-CR-05-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、唤醒延迟表 未使能 | 读回 唤醒延迟表 与 电流采样表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 休眠电流偏高 | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDI 波形与 测 GPIO 唤醒延迟 返回值 | 修正配置、栈大小或超时 |
| 看门狗误复位 | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-05-063 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 与 休眠电流偏高 / 看门狗误复位，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-05-063）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 休眠电流偏高 与 看门狗误复位；修复前后写回复盘表。

## 知识点 6：对照与取舍：复位与看门狗路线的低功耗与 tickless 实验

在 R06-CR-05-063 中比较 复位与看门狗路线 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若将 复位与看门狗路线 用于量产，R06-CR-05-063 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CR-05-063 的跨平台与替代方案对照：

| 对照维度（R06-CR-05-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测 GPIO 唤醒延迟 + WDI | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 唤醒延迟表、WDT_IRQHandler 与 触发看门狗复位并查标志 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-05-063 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 回归 测 GPIO 唤醒延迟 与 休眠电流偏高。

- 兼容提醒（R06-CR-05-063）：核对 WDI 复用、唤醒延迟表/电流采样表 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：复位与看门狗路线验收清单与归档

归档 复位与看门狗路线 的 低功耗与 tickless 实验 时，R06-CR-05-063 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收记录（R06-CR-05-063）需包含失败用例与恢复时间：复位与看门狗路线 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CR-05-063 交付前逐项勾选：
- [ ] 确认 复位与看门狗路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-05-063 已归档。
- [ ] 核对 R06-CR-05-063 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 唤醒延迟表 与 电流采样表，确认 测 GPIO 唤醒延迟 调用成功且无 休眠电流偏高。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-05-063 的 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 27% 与异常注入、看门狗误复位 注入。
- [ ] 保存 R06-CR-05-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-05-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-05-063）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 复位与看门狗路线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-05-063）

> 以下链接把 R06-CR-05-063 中的 复位与看门狗路线 与 低功耗与 tickless 实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AMP 与 SMP 模式对比：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw04-multicore-ipc/106-rtos-kernel-13-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [内存泄漏检测：竞态检测与临界区（看门狗）](/docs/software/r06-sw05-memory-stack/085-rtos-09-15-race-critical-section)（软件编程 · SW-05）
- [11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（芯片专栏 · CH-02）
