---
category: software
description: BMS 串口上报协议的电量计与 OCV 查表：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-161）。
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
title: BMS 串口上报协议：电量计与 OCV 查表（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BMS 串口上报协议：电量计与 OCV 查表（排错）

> 适用边界：R04-SW-08-161 讨论 BMS 串口上报协议 的 电量计与 OCV 查表，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：BMS 串口上报协议的电量计与 OCV 查表（R04-SW-08-161）

围绕 BMS 串口上报协议 的 电量计与 OCV 查表，R04-SW-08-161 把验收条件固定为：每 500 ms 报总压/电流/SOC/最高最低单体电压；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。在 R04-SW-08-161 中，BMS 串口上报协议 的 电量计与 OCV 查表 被量化成可测指标：2.5 V 参考、10 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-SW-08-161 中，本页对象「BMS 串口上报协议」在 SW-08 的关键约束为：每 500 ms 报总压/电流/SOC/最高最低单体电压；帧头 AA55、长度 0x10、CRC8 0x07，SOC 0–100%、电流 ±0.1 A/LSB。R04-SW-08-161 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：BMS 串口上报协议（SW-08 / 电池与充电）。
- 目标模式：排错；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 85.6% 效率/误差目标同时成立（R04-SW-08-161）。

下表把 R04-SW-08-161 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BMS 串口上报协议（SW-08）：每 500 ms 报总压/电流/SOC/最高最低单体电压；帧头 AA55、长度 0x10、CRC8 0x07，SOC 0–100%、电流 ±0.1 A/LSB |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | tick 丢失；ISR 调用非 FromISR API |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-161 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电量计与 OCV 查表背后的电路、公式与queue_t

R04-SW-08-161 用公式把 BMS 串口上报协议 的 电量计与 OCV 查表 落到数值：输入 24 V、输出 5.0 V/1 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 BMS 串口上报协议，R04-SW-08-161 先通过 k_timer_start 初始化，再读回 queue_t 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-08-161）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 BMS 串口上报协议（R04-SW-08-161）的 电量计与 OCV 查表 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-08-161）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：BMS 串口上报协议的排错台架与判据

在 R04-SW-08-161 的复核表中，BMS 串口上报协议 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-08-161 中，BMS 串口上报协议 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-08-161 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-161）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-161 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-161 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：异常定位：BMS 串口上报协议的tick 丢失

面对 BMS 串口上报协议 的异常，R04-SW-08-161 按“供电 24 V→共地→参考/引脚复用→queue_t 配置→ADC_IRQn 计数→保护动作”六层排查。在 R04-SW-08-161 的故障树中，BMS 串口上报协议 的 电量计与 OCV 查表 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-08-161 的故障与错误索引：

| 症状/错误线索（R04-SW-08-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 24 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-161）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 85°C、tick 丢失 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 5：电量计与 OCV 查表最终检查：BMS 串口上报协议

对 BMS 串口上报协议 的 电量计与 OCV 查表 做复盘，R04-SW-08-161 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 BMS 串口上报协议 的 电量计与 OCV 查表 之前，R04-SW-08-161 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-08-161 交付前逐项勾选：
- [ ] 确认 BMS 串口上报协议 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-161 已归档。
- [ ] 核对 R04-SW-08-161 的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-08-161 的 10 kHz、80%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-08-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-161）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 BMS 串口上报协议 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：电量计与 OCV 查表选型：BMS 串口上报协议的替代与边界

在 R04-SW-08-161 中比较 BMS 串口上报协议 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 BMS 串口上报协议 迁移到其他平台，R04-SW-08-161 要求复用同一组 2.5 V/10 kHz 用例，比较 ADC_IN 时序与 tick 丢失 处理差异。

R04-SW-08-161 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、ADC_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-161）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-161 要求用同一组 2.5 V / 10 kHz / 1 kSPS 用例重跑，确认 k_timer_start 行为与 tick 丢失 处理不变。

## 知识点 7：从queue_t到k_timer_start：BMS 串口上报协议配置

下面代码块给出 BMS 串口上报协议 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-08-161 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 BMS 串口上报协议 的 电量计与 OCV 查表，R04-SW-08-161 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-08-161）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-161 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-08-161 记录偏差。
5. 注入 tick 丢失 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-161）。

主代码示例（R04-SW-08-161，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-161 | BMS 串口上报协议 | 3.7V/4.2V/3.0V 1500mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(50, 20) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；tick 丢失 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-161，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-161 台架检查：BMS 串口上报协议 / 电量计与 OCV 查表
# 期望：ADC_IN 满足 2.5 V 参考、10 kHz / 1 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、tick 丢失 与 ISR 调用非 FromISR API，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-08-161 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-161：在某次 排错 验证中，BMS 串口上报协议 出现“tick 丢失”。在 R04-SW-08-161 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-08-161 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 24°C。

## 交叉链接（R04-SW-08-161）

以下链接用于把 R04-SW-08-161 中的 BMS 串口上报协议 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [射频认证与测试：SRRC、CE、FCC 要看什么](/docs/hardware/rf/04-certification)（硬件开发 · HW-08）
- [保护与测试阶段：学习时长与计划（进阶）](/docs/course/r04-cr04-embedded-analog-route/090-power-06-17-study-plan-hours)（课程路线 · CR-04）
- [HC32F460/BL602/BL808 模拟差异：时钟树与分频配置（排错）](/docs/chips/r04-ch06-riscv-domestic-analog/024-adc-03-04-clock-tree-divider)（芯片专栏 · CH-06）
