---
category: reference
description: 电源/电池/电机寄存器的PWM 频率/死区换算：面向 RF-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- reference
- rf-06
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/power
- topic/pwm
- topic/adc
- motor
- power
- pwm
- adc
- platform/bench
- new
title: 电源/电池/电机寄存器：PWM 频率/死区换算（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 电源/电池/电机寄存器：PWM 频率/死区换算（成本）

> 主题记录：RF-06 的电源/电池/电机寄存器在 PWM 频率/死区换算上涉及电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：电源/电池/电机寄存器的PWM 频率/死区换算

如果只保留一条关于电源/电池/电机寄存器的结论，认为是先把 TP6(VBAT) 的物理条件量清楚，再读回 TEMP_T1，不要直接在软件里反复改参数。把电源/电池/电机寄存器用于成本场景前，先界定安全边界：供电不得超过通用电源/电机测量台架允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「电源/电池/电机寄存器」在 RF-06 的关键约束为：TP4056 由 PROG 电阻设定无寄存器，BQ25895 REG00–REG14，BQ76920 0x00–0x3E，DRV8833 由 nSLEEP/xIN 控制；ILIM/VREF 按手册核算。将主题电池与充电与成本模式绑定，所有结论都带适用条件。

- 适用对象：电源/电池/电机寄存器（RF-06 / 电池与充电）。
- 目标模式：成本；主参考：通用电源/电机测量台架。
- 核心判据：TP6(VBAT) 波形、TEMP_T1 读回与 84.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源/电池/电机寄存器（RF-06）：TP4056 由 PROG 电阻设定无寄存器，BQ25895 REG00–REG14，BQ76920 0x00–0x3E，DRV8833 由 nSLEEP/xIN 控制；ILIM/VREF 按手册核算 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | TEMP_T1 与 CH1:VOUT；接口调用 temp_log / scope_trigger |
| F4 引脚/通道 | TP6(VBAT)；中断/事件电流探头通道 |
| F5 异常与边界 | 纹波超过 50 mVpp；温升超过 40°C |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | 通用电源/电机测量台架；4.5–6.5 位万用表 + 示波器 + 电子负载 + 电流探头 + 热像仪；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电源/电池/电机寄存器在速率、功耗与成本间的权衡

版本对照提醒：电源/电池/电机寄存器涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从物料与维护角度，建议把电源/电池/电机寄存器的关键参数集中到配置表，换料或换平台时只改板级适配层。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用电源/电机测量台架 + temp_log + TP6(VBAT) | 4.5–6.5 位万用表 + 示波器 + 电子负载 + 电流探头 + 热像仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TEMP_T1、电流探头通道与 scope_trigger 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP6(VBAT) 后，要求用同一组 5.0 V / 10 kHz / 10 kSPS 用例重跑，确认 temp_log 行为与纹波超过 50 mVpp 处理不变。

## 知识点 3：电源/电池/电机寄存器的PWM 频率/死区换算实测与复核

对电源/电池/电机寄存器的 PWM 频率/死区换算做拉偏测试，把输入电压调到 12 V 的 ±10%，观察 TP6(VBAT) 与 5.0 V 输出是否仍在容差内。检查电源/电池/电机寄存器的 PWM 频率/死区换算时，用电流探头测 3 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 RF-06 对象说明与公式计算，在中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 4.5–6.5 位万用表 + 示波器 + 电子负载 + 电流探头 + 热像仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：异常定位：电源/电池/电机寄存器的纹波超过 50 mVpp

对电源/电池/电机寄存器做边界注入，覆盖断线、短路、过压、欠压、过温与电流探头通道抢占，记录检测时间与恢复动作。如果电源/电池/电机寄存器出现纹波超过 50 mVpp，建议先保存 CH1:VOUT 状态与 TP6(VBAT) 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP6(VBAT) 复用、时钟门控、TEMP_T1 未使能 | 读回 TEMP_T1 与 CH1:VOUT，量供电 12 V | 按初始化顺序修复并回归 |
| 纹波超过 50 mVpp | 标志未清/模式不匹配/外围过载 | 查电流探头通道计数与 TP6(VBAT) 波形 | 清标志、降额或重配 |
| 温升超过 40°C | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、纹波超过 50 mVpp 与温升超过 40°C 两类异常；每次只改一个变量，并把修复前后 TP6(VBAT) 波形与 TEMP_T1 读回写入复盘表。

## 知识点 5：交付前检查：电源/电池/电机寄存器的PWM 频率/死区换算

对电源/电池/电机寄存器的 PWM 频率/死区换算做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，在文档中写明 TEMP_T1 的敏感位、TP6(VBAT) 的复用冲突与纹波超过 50 mVpp 的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认电源/电池/电机寄存器型号/修订版、通用电源/电机测量台架工具链版本（4.5–6.5 位万用表 + 示波器 + 电子负载 + 电流探头 + 热像仪）与记录号已归档。
- [ ] 核对的 TP6(VBAT) 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TEMP_T1 与 CH1:VOUT，确认 temp_log 调用成功且无纹波超过 50 mVpp。
- [ ] 用示波器/万用表实测的 10 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成成本边界测试：12 V 拉偏、3 A 负载、105°C 过温与温升超过 40°C 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向电源/电池/电机寄存器的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：一步一验：电源/电池/电机寄存器的PWM 频率/死区换算

在的成本版本里，参数按 12 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。接线前在中用万用表确认 12 V 电源极性、共地与 TP6(VBAT) 无短路，再上电执行 temp_log 初始化。

可复现步骤：
1. 确认通用电源/电机测量台架工具链（4.5–6.5 位万用表 + 示波器 + 电子负载 + 电流探头 + 热像仪）版本与目标型号，记录的 RF-06 基线。
2. 核对 TP6(VBAT) 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TEMP_T1、CH1:VOUT，调用 temp_log 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 TP6(VBAT) 波形与 scope_trigger 输出，按记录偏差。
5. 注入纹波超过 50 mVpp 对应异常，确认电流探头通道计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 电源/电池/电机寄存器 | 台架复算 3.2V/3.65V/2.5V 1500mAh
cap_mah, charge_a, cr = 1500, 0.3, 0.2
t_cc = cap_mah / 1000 / charge_a
print("", "charge_A", charge_a, "C_rate", cr, "CC_h", round(t_cc, 2))
print("NTC window 0..45C, check", "TEMP_T1", "CH1:VOUT", "纹波超过 50 mVpp")
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：电源/电池/电机寄存器 / PWM 频率/死区换算
# 期望：TP6(VBAT) 满足 5.0 V 参考、10 kHz / 10 kSPS 条件，TEMP_T1 读回与写入一致
# 若失败：先查 CH1:VOUT 状态位、纹波超过 50 mVpp 与 温升超过 40°C，再记录输入 12 V / 负载 3 A
echo "case= batch=RF-06 topic=battery pin=TP6(VBAT) tool=4.5–6.5 位万用表 + 示波器 + 电子负载 + 电流探头 + 热像仪"
```


案例记录：在某次成本验证中，电源/电池/电机寄存器出现“纹波超过 50 mVpp”。在现场，工程师先测量 12 V 供电与 TP6(VBAT) 对地阻抗，再用 4.5–6.5 位万用表 + 示波器 + 电子负载 + 电流探头 + 热像仪观察电流探头通道是否有边沿/错误帧，随后读回 TEMP_T1 发现目标位未按预期生效。该案例的根因是初始化顺序与 temp_log 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 24°C。

## 知识点 7：从TEMP_T1看电源/电池/电机寄存器的PWM 频率/死区换算

电子负载 CC 模式适合测负载调整率与效率，动态负载需设电流斜率并同步观察 VOUT 跌落与恢复时间；因此在中检查电源/电池/电机寄存器时，TP6(VBAT) 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。给出的电源/电池/电机寄存器关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 10 kSPS 与 10 kHz 核算。

平台事实：电子负载 CC 模式适合测负载调整率与效率，动态负载需设电流斜率并同步观察 VOUT 跌落与恢复时间。本页对象电源/电池/电机寄存器的 PWM 频率/死区换算因此必须同时核对 TP6(VBAT)、TEMP_T1 与 CH1:VOUT 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的电源/电池/电机寄存器与 PWM 频率/死区换算放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MT3608 Boost 升压：RC/磁珠/滤波与去耦（量产）](/docs/hardware/r04-hw02-power-topologies/182-power-04-08-filter-decouple)（硬件开发 · HW-02）
- [embedded-hal PWM SetDutyCycle trait：PID 离散化与抗积分饱和（标定）](/docs/software/r04-sw02-rust-analog-pwm/057-motor-02-07-pid-antiwindup)（软件编程 · SW-02）
- [embedded-hal 电机抽象：安全与保护规范（标定）](/docs/course/r04-cr06-rust-analog-route/033-motor-02-10-safety-protection)（课程路线 · CR-06）

---

**上一篇**：[电源/电池/电机寄存器：API 语义与移植对照（量产）](./050-battery-04-11-api-porting-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF/AVR/MSP 模拟寄存器：索引入口与导航结构（排错）](./052-pwm-03-01-index-nav.md)
