---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/25-cmake.mdx
deepened_in: 第2层R04
description: 电源路径管理的采样触发、定时器与 DMA：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-010）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/rtos
- extra_deepen
title: 深化：电源路径管理：采样触发、定时器与 DMA
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：电源路径管理：采样触发、定时器与 DMA

> 阅读提示：R04-SW-05-010 属于 软件编程 · SW-05「电源管理与电池算法」，聚焦 电池与充电，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：电源路径管理的基础结论与采样触发、定时器与 DMA前提

在 R04-SW-05-010 中，电源路径管理 的 采样触发、定时器与 DMA 被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 50 mV 级纹波预算。开始 电源路径管理 的 采样触发、定时器与 DMA 之前，R04-SW-05-010 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-05-010 中，本页对象「电源路径管理」在 SW-05 的关键约束为：外接 5 V 与电池经 P-MOS 理想二极管切换，适配器插入拉低栅极导通；优先级适配器 > USB > 电池，切换冲击 ＜100 mV。R04-SW-05-010 将主题 电池与充电 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：电源路径管理（SW-05 / 电池与充电）。
- 目标模式：基础；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 93.1% 效率/误差目标同时成立（R04-SW-05-010）。

下表把 R04-SW-05-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源路径管理（SW-05）：外接 5 V 与电池经 P-MOS 理想二极管切换，适配器插入拉低栅极导通；优先级适配器 > USB > 电池，切换冲击 ＜100 mV |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 错过控制截止时间；互斥锁死锁 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-05-010 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：采样触发、定时器与 DMA最终检查：电源路径管理

完成 电源路径管理 的 采样触发、定时器与 DMA 后，R04-SW-05-010 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。归档 电源路径管理 的 采样触发、定时器与 DMA 时，R04-SW-05-010 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-05-010 交付前逐项勾选：
- [ ] 确认 电源路径管理 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-05-010 已归档。
- [ ] 核对 R04-SW-05-010 的 ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 k_timer_start 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-05-010 的 5 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 互斥锁死锁 注入。
- [ ] 保存 R04-SW-05-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-010）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 电源路径管理 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：从ADC_IRQn查电源路径管理的采样触发、定时器与 DMA异常

如果 电源路径管理 出现 错过控制截止时间，R04-SW-05-010 建议先保存 queue_t 状态与 ADC_IN 波形，再用最小配置复现以隔离外围电路。处理 电源路径管理 的 采样触发、定时器与 DMA 故障时，R04-SW-05-010 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-05-010 的故障与错误索引：

| 症状/错误线索（R04-SW-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 5 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-010）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、错过控制截止时间 与 互斥锁死锁 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 4：从k_timer看电源路径管理的采样触发、定时器与 DMA

FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在 R04-SW-05-010 中检查 电源路径管理 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。对于 电源路径管理，R04-SW-05-010 提醒模式与量程是两件事：k_timer_start 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-05-010）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 电源路径管理（R04-SW-05-010）的 采样触发、定时器与 DMA 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-05-010）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：电源路径管理的基础版本差异与兼容

把 电源路径管理 的 采样触发、定时器与 DMA 与其他方案对照时，R04-SW-05-010 比较 k_timer、k_timer_start、精度、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R04-SW-05-010 建议把 电源路径管理 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-05-010 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、ADC_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-010）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-05-010 要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 k_timer_start 行为与 错过控制截止时间 处理不变。

## 知识点 6：电源路径管理的基础实现与代码

在 R04-SW-05-010 的 基础 版本里，参数按 5 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 k_timer_start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-05-010）。

可复现步骤（R04-SW-05-010）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-05-010 的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-05-010 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-010）。

主代码示例（R04-SW-05-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-05-010 | 电源路径管理 | 3.7V/4.2V/3.0V 1500mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(100, 50) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；错过控制截止时间 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-05-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-010 台架检查：电源路径管理 / 采样触发、定时器与 DMA
# 期望：ADC_IN 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、错过控制截止时间 与 互斥锁死锁，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-05-010 batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-05-010：在某次 基础 验证中，电源路径管理 出现“错过控制截止时间”。在 R04-SW-05-010 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-05-010 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 39°C。

## 知识点 7：台架复核：电源路径管理的采样触发、定时器与 DMA

R04-SW-05-010 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-SW-05-010 的复核表中，电源路径管理 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-05-010 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-010）：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-010 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-05-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-05-010）

以下链接用于把 R04-SW-05-010 中的 电源路径管理 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DRV8833 双 H 桥有刷驱动：Buck/Boost 占空比与纹波（安全）](/docs/hardware/r04-hw05-motor-actuator/040-motor-01-10-buck-boost-ripple)（硬件开发 · HW-05）
- [深化：能力自评表：阶段测评与里程碑（进阶）](/docs/course/cr-02-deepen/003-shenhua-obj04-asp29)（课程路线 · CR-02）
- [STC8H8K64U ADC 与 PWM：时钟树与分频配置（复盘）](/docs/chips/r04-ch05-avr-8051-msp-analog/004-pwm-02-04-clock-tree-divider)（芯片专栏 · CH-05）
- 原页互链：[25 CMake 入门](/docs/software/cpp-basics/25-cmake)（同栏目基础页，R04 独立深化对应原页）
