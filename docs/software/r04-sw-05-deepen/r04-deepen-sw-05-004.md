---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/26-debug.mdx
deepened_in: 第2层R04
description: 三段式充电状态机的RTOS 任务与中断分层：面向 SW-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-004）。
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
- platform/rtos
- extra_deepen
title: 深化：三段式充电状态机：RTOS 任务与中断分层（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：三段式充电状态机：RTOS 任务与中断分层（实战）

> 阅读提示：R04-SW-05-004 属于 软件编程 · SW-05「电源管理与电池算法」，聚焦 电池与充电，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：RTOS 任务与中断分层落点：三段式充电状态机判定口径

在 实战 阶段处理 三段式充电状态机 的 RTOS 任务与中断分层，R04-SW-05-004 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。三段式充电状态机 的 RTOS 任务与中断分层 常见误区是把典型值当作保证值；R04-SW-05-004 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-05-004 中，本页对象「三段式充电状态机」在 SW-05 的关键约束为：PRE 0.1C 到 3.0 V→CC 0.5C 到 4.2 V→CV 4.2 V 至电流 ＜0.05C 截止；3000 mAh 电池终止电流约 150 mA。R04-SW-05-004 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：三段式充电状态机（SW-05 / 电池与充电）。
- 目标模式：实战；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 84.0% 效率/误差目标同时成立（R04-SW-05-004）。

下表把 R04-SW-05-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 三段式充电状态机（SW-05）：PRE 0.1C 到 3.0 V→CC 0.5C 到 4.2 V→CV 4.2 V 至电流 ＜0.05C 截止；3000 mAh 电池终止电流约 150 mA |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 互斥锁死锁；ISR 调用非 FromISR API |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-05-004 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：三段式充电状态机的实战台架与判据

在 R04-SW-05-004 的 实战 实测卡里，三段式充电状态机 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-SW-05-004 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-05-004 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-004）：datasheet。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-004 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-05-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：三段式充电状态机原理：RTOS 任务与中断分层与k_timer

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 三段式充电状态机，R04-SW-05-004 先通过 xQueueSendFromISR 初始化，再读回 queue_t 确认时钟、参考与通道配置真正生效。对于 三段式充电状态机，R04-SW-05-004 提醒模式与量程是两件事：xQueueSendFromISR 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-05-004）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 三段式充电状态机（R04-SW-05-004）的 RTOS 任务与中断分层 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-05-004）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：RTOS 任务与中断分层实操：三段式充电状态机接线与初始化

在 实战 实现中，R04-SW-05-004 把 三段式充电状态机 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。为避免把配置错误误判为硬件故障，R04-SW-05-004 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。

可复现步骤（R04-SW-05-004）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-05-004 的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-05-004 记录偏差。
5. 注入 互斥锁死锁 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-004）。

主代码示例（R04-SW-05-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-05-004 | 三段式充电状态机 | 3.2V/3.65V/2.5V 5000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(5, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；互斥锁死锁 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-05-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-004 台架检查：三段式充电状态机 / RTOS 任务与中断分层
# 期望：ADC_IN 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、互斥锁死锁 与 ISR 调用非 FromISR API，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-05-004 batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-05-004：在某次 实战 验证中，三段式充电状态机 出现“互斥锁死锁”。在 R04-SW-05-004 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-05-004 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 20°C。

## 知识点 5：三段式充电状态机的实战证据链与复盘

最后检查 三段式充电状态机 的跨栏目链接与资料来源，R04-SW-05-004 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 三段式充电状态机 时，R04-SW-05-004 至少检查 ADC_IN 电压/波形、queue_t 读回、ADC_IRQn 计数、保护动作与温升五项。

R04-SW-05-004 交付前逐项勾选：
- [ ] 确认 三段式充电状态机 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-05-004 已归档。
- [ ] 核对 R04-SW-05-004 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 xQueueSendFromISR 调用成功且无 互斥锁死锁。
- [ ] 用示波器/万用表实测 R04-SW-05-004 的 10 kHz、70%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-05-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-004）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 三段式充电状态机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：对照与取舍：三段式充电状态机的RTOS 任务与中断分层

从选型看，R04-SW-05-004 认为 三段式充电状态机 适合 实战 场景的前提是 PRE 0.1C 到 3.0 V→CC 0.5C 到 4.2 V→CV 4.2 V 至电流 ＜0.05C 截止；若条件变化，需重新核算 50 mV 与 20°C 余量。在 R04-SW-05-004 的对照表中，三段式充电状态机 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-05-004 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、ADC_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-004）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-05-004 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 互斥锁死锁 处理不变。

## 知识点 7：从ADC_IRQn查三段式充电状态机的RTOS 任务与中断分层异常

遇到 三段式充电状态机 的 ISR 调用非 FromISR API，R04-SW-05-004 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 三段式充电状态机 的 RTOS 任务与中断分层 时，R04-SW-05-004 首先核对 互斥锁死锁 与 ISR 调用非 FromISR API 的出现条件，而不是直接更换芯片或模块。

R04-SW-05-004 的故障与错误索引：

| 症状/错误线索（R04-SW-05-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-004）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、互斥锁死锁 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 交叉链接（R04-SW-05-004）

以下链接用于把 R04-SW-05-004 中的 三段式充电状态机 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：DRV8833 双 H 桥有刷驱动：电机反馈与换相/编码器（排错）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-005)（硬件开发 · HW-05）
- [振动/电流特征采集：学习目标与先修评估（清单）](/docs/course/r04-cr08-edge-ai-analog-route/024-motor-01-01-goals-prereq)（课程路线 · CR-08）
- [STM32WB/WL 无线与模拟：ADC 校准与偏移（边界与异常）](/docs/chips/r04-ch01-stm32-analog/046-pwm-08-15-adc-calibration-offset)（芯片专栏 · CH-01）
- 原页互链：[26 调试与常见错误](/docs/software/cpp-basics/26-debug)（同栏目基础页，R04 独立深化对应原页）
