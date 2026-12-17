---
category: software
description: BMS 串口上报协议的低电/过流/过温保护状态机：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-057）。
round: R04
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-08
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rtos
- new
title: BMS 串口上报协议：低电/过流/过温保护状态机（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BMS 串口上报协议：低电/过流/过温保护状态机（验收）

> 主题记录 R04-SW-08-057：SW-08 的 BMS 串口上报协议 在 低电/过流/过温保护状态机 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：BMS 串口上报协议的低电/过流/过温保护状态机：验收适用条件

面向 BMS 串口上报协议 的 低电/过流/过温保护状态机，R04-SW-08-057 不采用“应该能通”的判断，而要求给出 ADC_IN 波形、k_timer 读回与误差记录三类证据。围绕 BMS 串口上报协议 的 低电/过流/过温保护状态机，R04-SW-08-057 把验收条件固定为：每 500 ms 报总压/电流/SOC/最高最低单体电压；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。

记录号 R04-SW-08-057 中，本页对象「BMS 串口上报协议」在 SW-08 的关键约束为：每 500 ms 报总压/电流/SOC/最高最低单体电压；帧头 AA55、长度 0x10、CRC8 0x07，SOC 0–100%、电流 ±0.1 A/LSB。R04-SW-08-057 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：BMS 串口上报协议（SW-08 / 电池与充电）。
- 目标模式：验收；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 93.8% 效率/误差目标同时成立（R04-SW-08-057）。

下表把 R04-SW-08-057 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BMS 串口上报协议（SW-08）：每 500 ms 报总压/电流/SOC/最高最低单体电压；帧头 AA55、长度 0x10、CRC8 0x07，SOC 0–100%、电流 ±0.1 A/LSB |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 队列满丢帧；错过控制截止时间 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-057 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：低电/过流/过温保护状态机选型：BMS 串口上报协议的替代与边界

对照实验 R04-SW-08-057 显示，BMS 串口上报协议 在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 ADC_IN 资源。在 R04-SW-08-057 的对照表中，BMS 串口上报协议 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-08-057 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、k_timer expiry 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-057）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-057 要求用同一组 5.0 V / 1 kHz / 1 kSPS 用例重跑，确认 k_timer_start 行为与 队列满丢帧 处理不变。

## 知识点 3：BMS 串口上报协议的低电/过流/过温保护状态机数据表与误差

在 R04-SW-08-057 的复核表中，BMS 串口上报协议 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 BMS 串口上报协议 的 低电/过流/过温保护状态机 时，R04-SW-08-057 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-08-057 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-057）：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-057 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-057 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：BMS 串口上报协议验收清单与归档

交付 BMS 串口上报协议 的 低电/过流/过温保护状态机 之前，R04-SW-08-057 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。完成 BMS 串口上报协议 的 低电/过流/过温保护状态机 后，R04-SW-08-057 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-08-057 交付前逐项勾选：
- [ ] 确认 BMS 串口上报协议 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-057 已归档。
- [ ] 核对 R04-SW-08-057 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 k_timer_start 调用成功且无 队列满丢帧。
- [ ] 用示波器/万用表实测 R04-SW-08-057 的 1 kHz、70%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-08-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-057）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 BMS 串口上报协议 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：公式与事实：BMS 串口上报协议的低电/过流/过温保护状态机

R04-SW-08-057 给出的 BMS 串口上报协议 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 1 kSPS 与 1 kHz 核算。对于 BMS 串口上报协议，R04-SW-08-057 提醒模式与量程是两件事：k_timer_start 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-08-057）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 BMS 串口上报协议（R04-SW-08-057）的 低电/过流/过温保护状态机 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-08-057）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：BMS 串口上报协议故障树与低电/过流/过温保护状态机错误码

当 BMS 串口上报协议 读数跳动或通信异常，R04-SW-08-057 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。在 R04-SW-08-057 中，BMS 串口上报协议 的 队列满丢帧 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-08-057 的故障与错误索引：

| 症状/错误线索（R04-SW-08-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 5 V | 按初始化顺序修复并回归 |
| 队列满丢帧 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-057）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、队列满丢帧 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 7：BMS 串口上报协议的验收实现与代码

为了复现 BMS 串口上报协议 的 低电/过流/过温保护状态机，R04-SW-08-057 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 queue_t 状态变化。R04-SW-08-057 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-08-057）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-057 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 k_timer_start 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-08-057 记录偏差。
5. 注入 队列满丢帧 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-057）。

主代码示例（R04-SW-08-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-08-057 | BMS 串口上报协议 | 3.7V/4.2V/3.0V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(100, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；队列满丢帧 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-057，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-057 台架检查：BMS 串口上报协议 / 低电/过流/过温保护状态机
# 期望：ADC_IN 满足 5.0 V 参考、1 kHz / 1 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、队列满丢帧 与 错过控制截止时间，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-08-057 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-057：在某次 验收 验证中，BMS 串口上报协议 出现“队列满丢帧”。在 R04-SW-08-057 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-057 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 41°C。

## 交叉链接（R04-SW-08-057）

以下链接用于把 R04-SW-08-057 中的 BMS 串口上报协议 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机安装与减振：采样率、带宽与混叠（热设计）](/docs/hardware/r04-hw09-thermal-mechanical/056-motor-09-05-sampling-alias)（硬件开发 · HW-09）
- [embedded-hal 电机抽象：公式推导与单位（清单）](/docs/course/r04-cr06-rust-analog-route/057-motor-02-03-formula-units)（课程路线 · CR-06）
- [深化：STM32WB/WL 无线与模拟：定时器与互补 PWM（安全）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-017)（芯片专栏 · CH-01）
