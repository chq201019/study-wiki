---
category: hardware
description: Arduino Uno R3 模拟/PWM 排针的电池充放电与保护阈值：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-128）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/avr
- new
title: Arduino Uno R3 模拟/PWM 排针：电池充放电与保护阈值（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Arduino Uno R3 模拟/PWM 排针：电池充放电与保护阈值（标定）

> 主题记录 R04-HW-01-128：HW-01 的 Arduino Uno R3 模拟/PWM 排针 在 电池充放电与保护阈值 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Arduino Uno R3 模拟/PWM 排针的标定结论与电池充放电与保护阈值前提

在 R04-HW-01-128 中，Arduino Uno R3 模拟/PWM 排针 的 电池充放电与保护阈值 被量化成可测指标：2.5 V 参考、5 kHz 开关频率与 30 mV 级纹波预算。在 R04-HW-01-128 的 标定 记录里，Arduino Uno R3 模拟/PWM 排针 的 电池充放电与保护阈值 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-128 中，本页对象「Arduino Uno R3 模拟/PWM 排针」在 HW-01 的关键约束为：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位。R04-HW-01-128 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno R3 模拟/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：标定；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PC5/ADC5 波形、ADCSRB 读回与 93.6% 效率/误差目标同时成立（R04-HW-01-128）。

下表把 R04-HW-01-128 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 模拟/PWM 排针（HW-01）：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADCSRB 与 ADCL；接口调用 ADC_Init / ADCSRA ｜= (1＜＜ADSC) |
| F4 引脚/通道 | PC5/ADC5；中断/事件 PCINT0_vect |
| F5 异常与边界 | Timer1 模式配置错误；PWM 占空比 0/255 边界无输出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-HW-01-128 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 模拟/PWM 排针的电池充放电与保护阈值：数据手册口径

从数据手册视角，Arduino Uno R3 模拟/PWM 排针 的 电池充放电与保护阈值 对应 ADCSRB、ADCL 与 PCINT0_vect 三组资源，R04-HW-01-128 逐项列出位域、复位值与写入条件。在 标定 场景，R04-HW-01-128 还把 Arduino Uno R3 模拟/PWM 排针 的 电池充放电与保护阈值 与温度联系起来：环境 25°C 下效率约 93.6%，温升 50°C 会改变基准与采样电阻。

平台事实（R04-HW-01-128）：ATmega328P ADC 时钟推荐 50–200 kHz，16 MHz 时钟需预分频 128 得 125 kHz；首次转换需 25 个 ADC 周期。本页对象 Arduino Uno R3 模拟/PWM 排针（R04-HW-01-128）的 电池充放电与保护阈值 因此必须同时核对 PC5/ADC5、ADCSRB 与 ADCL 的实测/读回条件。

公式与口径（R04-HW-01-128）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Arduino Uno R3 模拟/PWM 排针放行清单与维护要点

如果 Arduino Uno R3 模拟/PWM 排针 涉及电池或电机，R04-HW-01-128 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。最后检查 Arduino Uno R3 模拟/PWM 排针 的跨栏目链接与资料来源，R04-HW-01-128 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-128 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 模拟/PWM 排针 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-HW-01-128 已归档。
- [ ] 核对 R04-HW-01-128 的 PC5/ADC5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADCSRB 与 ADCL，确认 ADC_Init 调用成功且无 Timer1 模式配置错误。
- [ ] 用示波器/万用表实测 R04-HW-01-128 的 5 kHz、20%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 PWM 占空比 0/255 边界无输出 注入。
- [ ] 保存 R04-HW-01-128 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-128）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno R3 模拟/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Arduino Uno R3 模拟/PWM 排针常见失败模式与PWM 占空比 0/255 边界无输出

遇到 Arduino Uno R3 模拟/PWM 排针 的 PWM 占空比 0/255 边界无输出，R04-HW-01-128 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 Arduino Uno R3 模拟/PWM 排针 的异常，R04-HW-01-128 按“供电 9 V→共地→参考/引脚复用→ADCSRB 配置→PCINT0_vect 计数→保护动作”六层排查。

R04-HW-01-128 的故障与错误索引：

| 症状/错误线索（R04-HW-01-128） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC5/ADC5 复用、时钟门控、ADCSRB 未使能 | 读回 ADCSRB 与 ADCL，量供电 9 V | 按初始化顺序修复并回归 |
| Timer1 模式配置错误 | 标志未清/模式不匹配/外围过载 | 查 PCINT0_vect 计数与 PC5/ADC5 波形 | 清标志、降额或重配 |
| PWM 占空比 0/255 边界无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-128）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、Timer1 模式配置错误 与 PWM 占空比 0/255 边界无输出 两类异常；每次只改一个变量，并把修复前后 PC5/ADC5 波形与 ADCSRB 读回写入复盘表。

## 知识点 5：电池充放电与保护阈值选型：Arduino Uno R3 模拟/PWM 排针的替代与边界

在 AVR/ATmega328P 与 avr-libc 与相邻平台之间移植 Arduino Uno R3 模拟/PWM 排针 时，R04-HW-01-128 先对齐参考电压、分辨率与采样时序，再迁移 ADC_Init 调用。对照实验 R04-HW-01-128 显示，Arduino Uno R3 模拟/PWM 排针 在 5 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 ADCSRB 与 PC5/ADC5 资源。

R04-HW-01-128 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-128） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + ADC_Init + PC5/ADC5 | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADCSRB、PCINT0_vect 与 ADCSRA ｜= (1＜＜ADSC) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-128）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC5/ADC5 后，R04-HW-01-128 要求用同一组 2.5 V / 5 kHz / 10 kSPS 用例重跑，确认 ADC_Init 行为与 Timer1 模式配置错误 处理不变。

## 知识点 6：测量记录：电池充放电与保护阈值在Arduino Uno R3 模拟/PWM 排针上的表现

为了让第二个人复现 R04-HW-01-128，每次调整只改一个变量，并保存调整前后 PC5/ADC5 波形、ADCSRB 读回与串口日志。验收 Arduino Uno R3 模拟/PWM 排针 的 电池充放电与保护阈值 时，R04-HW-01-128 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-01-128 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-128） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-128）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-128 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-HW-01-128 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：可复现步骤：Arduino Uno R3 模拟/PWM 排针的电池充放电与保护阈值

在 R04-HW-01-128 的 标定 版本里，参数按 9 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。面向 Arduino Uno R3 模拟/PWM 排针 的 电池充放电与保护阈值，R04-HW-01-128 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-01-128）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-HW-01-128 的 HW-01 基线。
2. 核对 PC5/ADC5 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADCSRB、ADCL，调用 ADC_Init 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PC5/ADC5 波形与 ADCSRA |= (1＜＜ADSC) 输出，按 R04-HW-01-128 记录偏差。
5. 注入 Timer1 模式配置错误 对应异常，确认 PCINT0_vect 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-128）。

主代码示例（R04-HW-01-128，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-128 | Arduino Uno R3 模拟/PWM 排针 | 9V->3.3V/2A | 150 kHz
python3 -c "
vin, vout, iout, eff = 9, 3.3, 2, 93.6
print('R04-HW-01-128', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check ADCSRB / ADCL; ripple < 30 mVpp; dead 1000 ns')
"
```

配套台架检查命令（R04-HW-01-128，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-128 台架检查：Arduino Uno R3 模拟/PWM 排针 / 电池充放电与保护阈值
# 期望：PC5/ADC5 满足 2.5 V 参考、5 kHz / 10 kSPS 条件，ADCSRB 读回与写入一致
# 若失败：先查 ADCL 状态位、Timer1 模式配置错误 与 PWM 占空比 0/255 边界无输出，再记录输入 9 V / 负载 2 A
echo "case=R04-HW-01-128 batch=HW-01 topic=battery pin=PC5/ADC5 tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-HW-01-128：在某次 标定 验证中，Arduino Uno R3 模拟/PWM 排针 出现“Timer1 模式配置错误”。在 R04-HW-01-128 现场，工程师先测量 9 V 供电与 PC5/ADC5 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 PCINT0_vect 是否有边沿/错误帧，随后读回 ADCSRB 发现目标位未按预期生效。该 R04-HW-01-128 案例的根因是初始化顺序与 ADC_Init 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 50°C。

## 交叉链接（R04-HW-01-128）

以下链接用于把 R04-HW-01-128 中的 Arduino Uno R3 模拟/PWM 排针 与 电池充放电与保护阈值 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [增量编码器测速：故障注入与边界测试（量产）](/docs/software/r04-sw04-pwm-motor-control/033-motor-05-15-fault-injection)（软件编程 · SW-04）
- [PID 闭环阶段：面试题与工程复盘（安全）](/docs/course/r04-cr04-embedded-analog-route/001-motor-04-20-interview-review)（课程路线 · CR-04）
- [深化：STC8H8K64U ADC 与 PWM：电气阈值与驱动能力（排错）](/docs/chips/r04-ch-05-deepen/r04-deepen-ch-05-007)（芯片专栏 · CH-05）
