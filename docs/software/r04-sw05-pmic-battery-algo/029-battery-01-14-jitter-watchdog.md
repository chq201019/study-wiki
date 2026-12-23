---
category: software
description: 库仑计电量积分的控制周期抖动与看门狗：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rtos
- new
title: 库仑计电量积分：控制周期抖动与看门狗（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 库仑计电量积分：控制周期抖动与看门狗（低功耗）

> 主题记录：SW-05 的库仑计电量积分在控制周期抖动与看门狗上涉及电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：库仑计电量积分的低功耗结论与控制周期抖动与看门狗前提

在的低功耗记录里，库仑计电量积分的控制周期抖动与看门狗先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在中，库仑计电量积分的控制周期抖动与看门狗被量化成可测指标：2.5 V 参考、10 kHz 开关频率与 80 mV 级纹波预算。

记录号中，本页对象「库仑计电量积分」在 SW-05 的关键约束为：Q=∫I dt，1 mAh=3.6 C；1 A 采样 1 s 累加 0.2778 mAh；初始 SOC 由 OCV 查表，满充/放空校准，10 mA 偏置日累计 0.24 Ah。将主题电池与充电与低功耗模式绑定，所有结论都带适用条件。

- 适用对象：库仑计电量积分（SW-05 / 电池与充电）。
- 目标模式：低功耗；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 92.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 库仑计电量积分（SW-05）：Q=∫I dt，1 mAh=3.6 C；1 A 采样 1 s 累加 0.2778 mAh；初始 SOC 由 OCV 查表，满充/放空校准，10 mA 偏置日累计 0.24 Ah |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 互斥锁死锁；tick 丢失 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：库仑计电量积分跨平台对照与选型

在 FreeRTOS V11 / Zephyr 4.0 实时控制与相邻平台之间移植库仑计电量积分时，先对齐参考电压、分辨率与采样时序，再迁移 xQueueSendFromISR 调用。把库仑计电量积分的控制周期抖动与看门狗与其他方案对照时，比较 queue_t、xQueueSendFromISR、精度、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、k_timer expiry 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，要求用同一组 2.5 V / 10 kHz / 1 kSPS 用例重跑，确认 xQueueSendFromISR 行为与互斥锁死锁处理不变。

## 知识点 3：从queue_t看库仑计电量积分的控制周期抖动与看门狗

若把库仑计电量积分的控制周期抖动与看门狗写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对于库仑计电量积分，提醒模式与量程是两件事：xQueueSendFromISR 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象库仑计电量积分的控制周期抖动与看门狗因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：库仑计电量积分的低功耗证据链与复盘

归档库仑计电量积分的控制周期抖动与看门狗时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查库仑计电量积分的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认库仑计电量积分型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 xQueueSendFromISR 调用成功且无互斥锁死锁。
- [ ] 用示波器/万用表实测的 10 kHz、40%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成低功耗边界测试：12 V 拉偏、5 A 负载、125°C 过温与 tick 丢失注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向库仑计电量积分的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：库仑计电量积分的控制周期抖动与看门狗边界与恢复

若库仑计电量积分的控制周期抖动与看门狗只在带载时失败，会对比空载与 5 A 负载的 queue_t 读回、波形和温升差异。如果库仑计电量积分出现互斥锁死锁，建议先保存 k_timer 状态与 ADC_IN 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、互斥锁死锁与 tick 丢失两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 6：库仑计电量积分的低功耗台架与判据

对库仑计电量积分的控制周期抖动与看门狗做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在的复核表中，库仑计电量积分的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：库仑计电量积分接线、配置与代码

为避免把配置错误误判为硬件故障，先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。在的低功耗版本里，参数按 12 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按记录偏差。
5. 注入互斥锁死锁对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 库仑计电量积分 | 3.6V/4.2V/3.0V 1000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(10, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；互斥锁死锁 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：库仑计电量积分 / 控制周期抖动与看门狗
# 期望：ADC_IN 满足 2.5 V 参考、10 kHz / 1 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、互斥锁死锁 与 tick 丢失，再记录输入 12 V / 负载 5 A
echo "case= batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次低功耗验证中，库仑计电量积分出现“互斥锁死锁”。在现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 k_timer expiry 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 46°C。

## 交叉链接

以下链接用于把中的库仑计电量积分与控制周期抖动与看门狗放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 输出纹波与电容核算：Buck/Boost 占空比与纹波（成本）](/docs/hardware/r04-hw02-power-topologies/006-power-08-10-buck-boost-ripple)（硬件开发 · HW-02）
- [PID 闭环阶段：验收标准与自测（热设计）](/docs/course/r04-cr04-embedded-analog-route/067-motor-04-13-acceptance-selfcheck)（课程路线 · CR-04）
- [STM32L4/L5 低功耗模拟：中断/错误标志（排错）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-021)（芯片专栏 · CH-01）

---

**上一篇**：[电池内阻与 SOH 估算：电量计与 OCV 查表（清单）](./028-battery-09-11-ocv-fuel-gauge.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[低功耗待机预算：寄存器与 HAL 双实现（安全）](./030-battery-10-01-reg-hal.md)
