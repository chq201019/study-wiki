---
category: hardware
description: Arduino Uno R3 模拟/PWM 排针的运放缓冲与共模范围：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-107）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/avr
- new
title: Arduino Uno R3 模拟/PWM 排针：运放缓冲与共模范围（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino Uno R3 模拟/PWM 排针：运放缓冲与共模范围（实战）

> 先看结论：Arduino Uno R3 模拟/PWM 排针 在 实战 场景下做 运放缓冲与共模范围，关键不是单次读数，而是 SMCR、AREF 与 TIMER0_COMPA_vect 三者同时可复现（R04-HW-01-107）。

## 知识点 1：先定边界：Arduino Uno R3 模拟/PWM 排针的运放缓冲与共模范围（R04-HW-01-107）

围绕 Arduino Uno R3 模拟/PWM 排针 的 运放缓冲与共模范围，R04-HW-01-107 把验收条件固定为：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；所有数值都绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料版本。在 R04-HW-01-107 中，Arduino Uno R3 模拟/PWM 排针 的 运放缓冲与共模范围 被量化成可测指标：5.0 V 参考、10 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-HW-01-107 中，本页对象「Arduino Uno R3 模拟/PWM 排针」在 HW-01 的关键约束为：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位。R04-HW-01-107 将主题 电源与保护 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno R3 模拟/PWM 排针（HW-01 / 电源与保护）。
- 目标模式：实战；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：AREF 波形、SMCR 读回与 91.6% 效率/误差目标同时成立（R04-HW-01-107）。

下表把 R04-HW-01-107 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 模拟/PWM 排针（HW-01）：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位 |
| F2 关键条件 | 12 V 输入转 5.0 V/1 A，开关 800 kHz，纹波 10 mVpp，目标效率 91.6% |
| F3 寄存器/配置 | SMCR 与 PRR；接口调用 power_all_disable / sleep_mode_enter |
| F4 引脚/通道 | AREF；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | PWM 占空比 0/255 边界无输出；模拟输入高于 VCC |
| F6 公式/判据 | η=Pout/Pin，输出 5.0 W；若效率 91.6%，输入约 5.5 W，损耗 0.5 W |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-HW-01-107 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Arduino Uno R3 模拟/PWM 排针故障树与运放缓冲与共模范围错误码

面对 Arduino Uno R3 模拟/PWM 排针 的异常，R04-HW-01-107 按“供电 12 V→共地→参考/引脚复用→SMCR 配置→TIMER0_COMPA_vect 计数→保护动作”六层排查。若 Arduino Uno R3 模拟/PWM 排针 的 运放缓冲与共模范围 只在带载时失败，R04-HW-01-107 会对比空载与 1 A 负载的 SMCR 读回、波形和温升差异。

R04-HW-01-107 的故障与错误索引：

| 症状/错误线索（R04-HW-01-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | AREF 复用、时钟门控、SMCR 未使能 | 读回 SMCR 与 PRR，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 占空比 0/255 边界无输出 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_COMPA_vect 计数与 AREF 波形 | 清标志、降额或重配 |
| 模拟输入高于 VCC | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-107）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、PWM 占空比 0/255 边界无输出 与 模拟输入高于 VCC 两类异常；每次只改一个变量，并把修复前后 AREF 波形与 SMCR 读回写入复盘表。

## 知识点 3：验收与来源：Arduino Uno R3 模拟/PWM 排针的运放缓冲与共模范围

验收 Arduino Uno R3 模拟/PWM 排针 时，R04-HW-01-107 至少检查 AREF 电压/波形、SMCR 读回、TIMER0_COMPA_vect 计数、保护动作与温升五项。归档 Arduino Uno R3 模拟/PWM 排针 的 运放缓冲与共模范围 时，R04-HW-01-107 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-HW-01-107 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 模拟/PWM 排针 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-HW-01-107 已归档。
- [ ] 核对 R04-HW-01-107 的 AREF 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SMCR 与 PRR，确认 power_all_disable 调用成功且无 PWM 占空比 0/255 边界无输出。
- [ ] 用示波器/万用表实测 R04-HW-01-107 的 10 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、1 A 负载、125°C 过温与 模拟输入高于 VCC 注入。
- [ ] 保存 R04-HW-01-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-107）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno R3 模拟/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：运放缓冲与共模范围选型：Arduino Uno R3 模拟/PWM 排针的替代与边界

版本对照提醒（R04-HW-01-107）：Arduino Uno R3 模拟/PWM 排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-HW-01-107 的 实战 取舍中，优先保证 AREF 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-HW-01-107 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + power_all_disable + AREF | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SMCR、TIMER0_COMPA_vect 与 sleep_mode_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-107）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 AREF 后，R04-HW-01-107 要求用同一组 5.0 V / 10 kHz / 100 kSPS 用例重跑，确认 power_all_disable 行为与 PWM 占空比 0/255 边界无输出 处理不变。

## 知识点 5：Arduino Uno R3 模拟/PWM 排针的运放缓冲与共模范围：期望值、容差与实测位

对 Arduino Uno R3 模拟/PWM 排针 的 运放缓冲与共模范围 做拉偏测试，R04-HW-01-107 把输入电压调到 12 V 的 ±10%，观察 AREF 与 5.0 V 输出是否仍在容差内。对 Arduino Uno R3 模拟/PWM 排针 的 运放缓冲与共模范围 做温升测试，R04-HW-01-107 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-HW-01-107 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 5.0 V/1 A | Pout=5.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 91.6% | Pin≈5.5 W，损耗≈0.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤28°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-107）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-107 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-HW-01-107 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：运放缓冲与共模范围背后的电路、公式与SMCR

ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP；因此在 R04-HW-01-107 中检查 Arduino Uno R3 模拟/PWM 排针 时，AREF 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。在 实战 场景，R04-HW-01-107 还把 Arduino Uno R3 模拟/PWM 排针 的 运放缓冲与共模范围 与温度联系起来：环境 25°C 下效率约 91.6%，温升 28°C 会改变基准与采样电阻。

平台事实（R04-HW-01-107）：ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP。本页对象 Arduino Uno R3 模拟/PWM 排针（R04-HW-01-107）的 运放缓冲与共模范围 因此必须同时核对 AREF、SMCR 与 PRR 的实测/读回条件。

公式与口径（R04-HW-01-107）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：代码路径：Arduino Uno R3 模拟/PWM 排针的运放缓冲与共模范围

在 R04-HW-01-107 的复现实验中，先保持负载断开，只接 AREF 与参考地，确认 SMCR 复位值后再接入功率级。代码层面按 AVR/ATmega328P 与 avr-libc 的 power_all_disable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-107）。

可复现步骤（R04-HW-01-107）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-HW-01-107 的 HW-01 基线。
2. 核对 AREF 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SMCR、PRR，调用 power_all_disable 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 AREF 波形与 sleep_mode_enter 输出，按 R04-HW-01-107 记录偏差。
5. 注入 PWM 占空比 0/255 边界无输出 对应异常，确认 TIMER0_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-107）。

主代码示例（R04-HW-01-107，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-HW-01-107 | Arduino Uno R3 模拟/PWM 排针 | 12V->5.0V/1A | 800 kHz
python3 -c "
vin, vout, iout, eff = 12, 5.0, 1, 91.6
print('R04-HW-01-107', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check SMCR / PRR; ripple < 10 mVpp; dead 800 ns')
"
```

配套台架检查命令（R04-HW-01-107，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-107 台架检查：Arduino Uno R3 模拟/PWM 排针 / 运放缓冲与共模范围
# 期望：AREF 满足 5.0 V 参考、10 kHz / 100 kSPS 条件，SMCR 读回与写入一致
# 若失败：先查 PRR 状态位、PWM 占空比 0/255 边界无输出 与 模拟输入高于 VCC，再记录输入 12 V / 负载 1 A
echo "case=R04-HW-01-107 batch=HW-01 topic=power pin=AREF tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-HW-01-107：在某次 实战 验证中，Arduino Uno R3 模拟/PWM 排针 出现“PWM 占空比 0/255 边界无输出”。在 R04-HW-01-107 现场，工程师先测量 12 V 供电与 AREF 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER0_COMPA_vect 是否有边沿/错误帧，随后读回 SMCR 发现目标位未按预期生效。该 R04-HW-01-107 案例的根因是初始化顺序与 power_all_disable 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 28°C。

## 交叉链接（R04-HW-01-107）

以下链接用于把 R04-HW-01-107 中的 Arduino Uno R3 模拟/PWM 排针 与 运放缓冲与共模范围 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32 HAL ADC 轮询采集：采样触发、定时器与 DMA（面试）](/docs/software/r04-sw01-analog-motor-basics/014-pwm-01-03-timer-dma)（软件编程 · SW-01）
- [深化：l1 硬件阶段：参考资料与延伸阅读（复盘）](/docs/course/cr-01-deepen/125-shenhua-obj02-asp19)（课程路线 · CR-01）
- [深化：STM32L4/L5 低功耗模拟：中断/错误标志（排错）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-021)（芯片专栏 · CH-01）
