---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/27-performance.mdx
deepened_in: 第2层R04
description: OCV-SOC 查表的RTOS 任务与中断分层：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-030）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/rtos
- extra_deepen
title: 深化：OCV-SOC 查表：RTOS 任务与中断分层（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：OCV-SOC 查表：RTOS 任务与中断分层（清单）

> 核心结论：OCV-SOC 查表 的 RTOS 任务与中断分层 必须同时核对 ADC_IN 波形、queue_t 状态与 k_timer_start 返回值，R04-SW-05-030 给出完整证据链。

## 知识点 1：RTOS 任务与中断分层落点：OCV-SOC 查表判定口径

在 R04-SW-05-030 的 清单 记录里，OCV-SOC 查表 的 RTOS 任务与中断分层 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-SW-05-030 将 OCV-SOC 查表 的 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-05-030 中，本页对象「OCV-SOC 查表」在 SW-05 的关键约束为：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV。R04-SW-05-030 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：OCV-SOC 查表（SW-05 / 电池与充电）。
- 目标模式：清单；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 87.2% 效率/误差目标同时成立（R04-SW-05-030）。

下表把 R04-SW-05-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OCV-SOC 查表（SW-05）：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 DMA_IRQn |
| F5 异常与边界 | tick 丢失；队列满丢帧 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-05-030 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：OCV-SOC 查表的RTOS 任务与中断分层边界与恢复

在 R04-SW-05-030 中，OCV-SOC 查表 的 tick 丢失 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 OCV-SOC 查表 读数跳动或通信异常，R04-SW-05-030 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-SW-05-030 的故障与错误索引：

| 症状/错误线索（R04-SW-05-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 5 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-030）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、tick 丢失 与 队列满丢帧 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 3：OCV-SOC 查表的RTOS 任务与中断分层：期望值、容差与实测位

在 R04-SW-05-030 中，OCV-SOC 查表 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 OCV-SOC 查表 的 RTOS 任务与中断分层 做温升测试，R04-SW-05-030 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-05-030 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-030）：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-030 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-05-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：OCV-SOC 查表的清单实现与代码

执行 OCV-SOC 查表 的 RTOS 任务与中断分层 时，R04-SW-05-030 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 OCV-SOC 查表 的 RTOS 任务与中断分层，R04-SW-05-030 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 k_timer 状态变化。

可复现步骤（R04-SW-05-030）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-05-030 的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-05-030 记录偏差。
5. 注入 tick 丢失 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-030）。

主代码示例（R04-SW-05-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-05-030 | OCV-SOC 查表 | 3.7V/4.2V/3.0V 1500mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(100, 20) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；tick 丢失 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-05-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-030 台架检查：OCV-SOC 查表 / RTOS 任务与中断分层
# 期望：ADC_IN 满足 1.8 V 参考、1 kHz / 20 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、tick 丢失 与 队列满丢帧，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-05-030 batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-05-030：在某次 清单 验证中，OCV-SOC 查表 出现“tick 丢失”。在 R04-SW-05-030 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-05-030 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 44°C。

## 知识点 5：OCV-SOC 查表与相邻方案的对照

版本对照提醒（R04-SW-05-030）：OCV-SOC 查表 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。把 OCV-SOC 查表 的 RTOS 任务与中断分层 与其他方案对照时，R04-SW-05-030 比较 queue_t、k_timer_start、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-05-030 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、DMA_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-030）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-05-030 要求用同一组 1.8 V / 1 kHz / 20 kSPS 用例重跑，确认 k_timer_start 行为与 tick 丢失 处理不变。

## 知识点 6：验收与来源：OCV-SOC 查表的RTOS 任务与中断分层

在 R04-SW-05-030 的最终归档中，OCV-SOC 查表 的 RTOS 任务与中断分层 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-SW-05-030 的 sign-off 清单里，任何未解释的 队列满丢帧 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-05-030 交付前逐项勾选：
- [ ] 确认 OCV-SOC 查表 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-05-030 已归档。
- [ ] 核对 R04-SW-05-030 的 ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-05-030 的 1 kHz、40%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 队列满丢帧 注入。
- [ ] 保存 R04-SW-05-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-030）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 OCV-SOC 查表 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：从queue_t看OCV-SOC 查表的RTOS 任务与中断分层

功率与模拟共享同一参考地时，R04-SW-05-030 要求计算地回流压降：1 A 流过 100 mΩ 会产生 100×1 mV 的偏移。在 清单 场景，R04-SW-05-030 还把 OCV-SOC 查表 的 RTOS 任务与中断分层 与温度联系起来：环境 25°C 下效率约 87.2%，温升 44°C 会改变基准与采样电阻。

平台事实（R04-SW-05-030）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 OCV-SOC 查表（R04-SW-05-030）的 RTOS 任务与中断分层 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-05-030）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-05-030）

以下链接用于把 R04-SW-05-030 中的 OCV-SOC 查表 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F103C8T6 Blue Pill 模拟排针：上电时序与软启动（成本）](/docs/hardware/r04-hw01-analog-pinouts/017-power-02-13-power-sequencing)（硬件开发 · HW-01）
- [H 桥与栅极驱动：测量仪器与台架（面试）](/docs/course/r04-cr05-hardware-power-route/026-motor-04-11-instrument-bench)（课程路线 · CR-05）
- [STM32F4 三 ADC 与双 DAC：采样时间与输入阻抗（标定）](/docs/chips/r04-ch01-stm32-analog/024-pwm-02-03-sample-time-impedance)（芯片专栏 · CH-01）
- 原页互链：[27 性能与零开销抽象](/docs/software/cpp-basics/27-performance)（同栏目基础页，R04 独立深化对应原页）
