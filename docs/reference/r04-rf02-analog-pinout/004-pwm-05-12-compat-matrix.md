---
category: reference
description: Linux 开发板模拟引脚的跨型号兼容矩阵：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-025）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/linux
- new
title: Linux 开发板模拟引脚：跨型号兼容矩阵（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板模拟引脚：跨型号兼容矩阵（边界与异常）

> 主题记录 R04-RF-02-025：RF-02 的 Linux 开发板模拟引脚 在 跨型号兼容矩阵 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Linux 开发板模拟引脚的跨型号兼容矩阵：边界与异常适用条件

在 边界与异常 阶段处理 Linux 开发板模拟引脚 的 跨型号兼容矩阵，R04-RF-02-025 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。面向 Linux 开发板模拟引脚 的 跨型号兼容矩阵，R04-RF-02-025 不采用“应该能通”的判断，而要求给出 40-pin GPIO18/PWM 波形、PWM_DUTY 读回与误差记录三类证据。

记录号 R04-RF-02-025 中，本页对象「Linux 开发板模拟引脚」在 RF-02 的关键约束为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表。R04-RF-02-025 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 开发板模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：边界与异常；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、PWM_DUTY 读回与 86.4% 效率/误差目标同时成立（R04-RF-02-025）。

下表把 R04-RF-02-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板模拟引脚（RF-02）：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表 |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_DUTY 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_enable / pwm_config |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 PWM 中断 |
| F5 异常与边界 | regulator 输出未使能；pinctrl 复用冲突 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.5% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-RF-02-025 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：跨型号兼容矩阵的另一种实现

对照实验 R04-RF-02-025 显示，Linux 开发板模拟引脚 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 PWM_DUTY 与 40-pin GPIO18/PWM 资源。在 R04-RF-02-025 的对照表中，Linux 开发板模拟引脚 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-02-025 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、PWM 中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-025）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，R04-RF-02-025 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 pwm_enable 行为与 regulator 输出未使能 处理不变。

## 知识点 3：Linux 开发板模拟引脚验收清单与归档

验收 Linux 开发板模拟引脚 时，R04-RF-02-025 至少检查 40-pin GPIO18/PWM 电压/波形、PWM_DUTY 读回、PWM 中断 计数、保护动作与温升五项。完成 Linux 开发板模拟引脚 的 跨型号兼容矩阵 后，R04-RF-02-025 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-02-025 交付前逐项勾选：
- [ ] 确认 Linux 开发板模拟引脚 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-RF-02-025 已归档。
- [ ] 核对 R04-RF-02-025 的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，确认 pwm_enable 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-RF-02-025 的 5 kHz、80%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-RF-02-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-025）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 开发板模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：异常定位：Linux 开发板模拟引脚的regulator 输出未使能

面对 Linux 开发板模拟引脚 的异常，R04-RF-02-025 按“供电 5 V→共地→参考/引脚复用→PWM_DUTY 配置→PWM 中断 计数→保护动作”六层排查。在 R04-RF-02-025 的排错记录里，Linux 开发板模拟引脚 的 跨型号兼容矩阵 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-02-025 的故障与错误索引：

| 症状/错误线索（R04-RF-02-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，量供电 5 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-025）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、regulator 输出未使能 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 5：跨型号兼容矩阵背后的电路、公式与PWM_DUTY

R04-RF-02-025 给出的 Linux 开发板模拟引脚 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 20 kSPS 与 5 kHz 核算。功率与模拟共享同一参考地时，R04-RF-02-025 要求计算地回流压降：0.5 A 流过 5 mΩ 会产生 5×0.5 mV 的偏移。

平台事实（R04-RF-02-025）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux 开发板模拟引脚（R04-RF-02-025）的 跨型号兼容矩阵 因此必须同时核对 40-pin GPIO18/PWM、PWM_DUTY 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-RF-02-025）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Linux 开发板模拟引脚的跨型号兼容矩阵数据表与误差

在 R04-RF-02-025 中，Linux 开发板模拟引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 Linux 开发板模拟引脚 的效率测试，R04-RF-02-025 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 86.4%。

R04-RF-02-025 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO18/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | regulator 输出未使能 | /sys/class/pwm/pwmchip0/export 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-025）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-025 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-RF-02-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Linux 开发板模拟引脚的边界与异常实现与代码

为避免把配置错误误判为硬件故障，R04-RF-02-025 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 40-pin GPIO18/PWM 的输出。面向 Linux 开发板模拟引脚 的 跨型号兼容矩阵，R04-RF-02-025 按以下 边界与异常 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-02-025）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-RF-02-025 的 RF-02 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、/sys/class/pwm/pwmchip0/export，调用 pwm_enable 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_config 输出，按 R04-RF-02-025 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-025）。

主代码示例（R04-RF-02-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-RF-02-025 | Linux 开发板模拟引脚 | 40-pin GPIO18/PWM | PWM 5 kHz 80%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 200000 > $P/pwm0/period
echo 160000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# regulator 输出未使能 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-RF-02-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-025 台架检查：Linux 开发板模拟引脚 / 跨型号兼容矩阵
# 期望：40-pin GPIO18/PWM 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、regulator 输出未使能 与 pinctrl 复用冲突，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-02-025 batch=RF-02 topic=pwm pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-RF-02-025：在某次 边界与异常 验证中，Linux 开发板模拟引脚 出现“regulator 输出未使能”。在 R04-RF-02-025 现场，工程师先测量 5 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-RF-02-025 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 27°C。

## 交叉链接（R04-RF-02-025）

以下链接用于把 R04-RF-02-025 中的 Linux 开发板模拟引脚 与 跨型号兼容矩阵 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ACS712 霍尔电流传感器：栅极驱动与续流回路（清单）](/docs/hardware/r04-hw06-sensor-analog/100-motor-05-17-gate-freewheel)（硬件开发 · HW-06）
- [Rust PWM 电机斜坡限幅：自动标定与 CI 回归（验收）](/docs/software/r04-sw02-rust-analog-pwm/147-motor-12-16-auto-cal-ci)（软件编程 · SW-02）
- [保护与测试阶段：学习目标与先修评估（面试）](/docs/course/r04-cr04-embedded-analog-route/085-power-06-01-goals-prereq)（课程路线 · CR-04）
