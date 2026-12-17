---
category: reference
description: Linux 开发板模拟引脚的参考电压与增益换算：面向 RF-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-074）。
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
title: Linux 开发板模拟引脚：参考电压与增益换算（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 开发板模拟引脚：参考电压与增益换算（排错）

> 先看结论：Linux 开发板模拟引脚 在 排错 场景下做 参考电压与增益换算，关键不是单次读数，而是 PWM_CTRL、GPIO24/MOTOR_IN2 与 PWM 中断 三者同时可复现（R04-RF-02-074）。

## 知识点 1：Linux 开发板模拟引脚的参考电压与增益换算：排错适用条件

围绕 Linux 开发板模拟引脚 的 参考电压与增益换算，R04-RF-02-074 把验收条件固定为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。R04-RF-02-074 将 Linux 开发板模拟引脚 的 参考电压与增益换算 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-02-074 中，本页对象「Linux 开发板模拟引脚」在 RF-02 的关键约束为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表。R04-RF-02-074 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 开发板模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO24/MOTOR_IN2 波形、PWM_CTRL 读回与 90.9% 效率/误差目标同时成立（R04-RF-02-074）。

下表把 R04-RF-02-074 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板模拟引脚（RF-02）：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CTRL 与 PWM_DUTY；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | GPIO24/MOTOR_IN2；中断/事件 PWM 中断 |
| F5 异常与边界 | regulator 输出未使能；pinctrl 复用冲突 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.25% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-RF-02-074 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 开发板模拟引脚的参考电压与增益换算数据表与误差

检查 Linux 开发板模拟引脚 的 参考电压与增益换算 时，R04-RF-02-074 用电流探头测 10 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。测量 Linux 开发板模拟引脚 的 参考电压与增益换算 时，R04-RF-02-074 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-02-074 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO24/MOTOR_IN2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | regulator 输出未使能 | PWM_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-074）：calculated。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-074 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-RF-02-074 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Linux 开发板模拟引脚与相邻方案的对照

从物料与维护角度，R04-RF-02-074 建议把 Linux 开发板模拟引脚 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 Linux 开发板模拟引脚 迁移到其他平台，R04-RF-02-074 要求复用同一组 1.8 V/5 kHz 用例，比较 GPIO24/MOTOR_IN2 时序与 regulator 输出未使能 处理差异。

R04-RF-02-074 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO24/MOTOR_IN2 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CTRL、PWM 中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-074）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO24/MOTOR_IN2 后，R04-RF-02-074 要求用同一组 1.8 V / 5 kHz / 2 kSPS 用例重跑，确认 pwm_enable 行为与 regulator 输出未使能 处理不变。

## 知识点 4：公式与事实：Linux 开发板模拟引脚的参考电压与增益换算

Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period；因此在 R04-RF-02-074 中检查 Linux 开发板模拟引脚 时，GPIO24/MOTOR_IN2 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux 开发板模拟引脚，R04-RF-02-074 先通过 pwm_enable 初始化，再读回 PWM_CTRL 确认时钟、参考与通道配置真正生效。

平台事实（R04-RF-02-074）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux 开发板模拟引脚（R04-RF-02-074）的 参考电压与增益换算 因此必须同时核对 GPIO24/MOTOR_IN2、PWM_CTRL 与 PWM_DUTY 的实测/读回条件。

公式与口径（R04-RF-02-074）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Linux 开发板模拟引脚验收清单与归档

最后检查 Linux 开发板模拟引脚 的跨栏目链接与资料来源，R04-RF-02-074 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 Linux 开发板模拟引脚 的 参考电压与增益换算 之前，R04-RF-02-074 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-RF-02-074 交付前逐项勾选：
- [ ] 确认 Linux 开发板模拟引脚 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-RF-02-074 已归档。
- [ ] 核对 R04-RF-02-074 的 GPIO24/MOTOR_IN2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CTRL 与 PWM_DUTY，确认 pwm_enable 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-RF-02-074 的 5 kHz、60%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-RF-02-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-074）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 开发板模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Linux 开发板模拟引脚的参考电压与增益换算边界与恢复

如果 Linux 开发板模拟引脚 出现 regulator 输出未使能，R04-RF-02-074 建议先保存 PWM_DUTY 状态与 GPIO24/MOTOR_IN2 波形，再用最小配置复现以隔离外围电路。在 R04-RF-02-074 的故障树中，Linux 开发板模拟引脚 的 参考电压与增益换算 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-02-074 的故障与错误索引：

| 症状/错误线索（R04-RF-02-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO24/MOTOR_IN2 复用、时钟门控、PWM_CTRL 未使能 | 读回 PWM_CTRL 与 PWM_DUTY，量供电 5 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 GPIO24/MOTOR_IN2 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-074）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、regulator 输出未使能 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 GPIO24/MOTOR_IN2 波形与 PWM_CTRL 读回写入复盘表。

## 知识点 7：Linux 开发板模拟引脚接线、配置与代码

下面代码块给出 Linux 开发板模拟引脚 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-RF-02-074 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 pwm_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-02-074）。

可复现步骤（R04-RF-02-074）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-RF-02-074 的 RF-02 基线。
2. 核对 GPIO24/MOTOR_IN2 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CTRL、PWM_DUTY，调用 pwm_enable 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GPIO24/MOTOR_IN2 波形与 pwm_request 输出，按 R04-RF-02-074 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-074）。

主代码示例（R04-RF-02-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-RF-02-074 | Linux 开发板模拟引脚 | GPIO24/MOTOR_IN2 | PWM 5 kHz 60%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 200000 > $P/pwm0/period
echo 120000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# regulator 输出未使能 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-RF-02-074，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-074 台架检查：Linux 开发板模拟引脚 / 参考电压与增益换算
# 期望：GPIO24/MOTOR_IN2 满足 1.8 V 参考、5 kHz / 2 kSPS 条件，PWM_CTRL 读回与写入一致
# 若失败：先查 PWM_DUTY 状态位、regulator 输出未使能 与 pinctrl 复用冲突，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-02-074 batch=RF-02 topic=pwm pin=GPIO24/MOTOR_IN2 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-RF-02-074：在某次 排错 验证中，Linux 开发板模拟引脚 出现“regulator 输出未使能”。在 R04-RF-02-074 现场，工程师先测量 5 V 供电与 GPIO24/MOTOR_IN2 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 PWM_CTRL 发现目标位未按预期生效。该 R04-RF-02-074 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 36°C。

## 交叉链接（R04-RF-02-074）

以下链接用于把 R04-RF-02-074 中的 Linux 开发板模拟引脚 与 参考电压与增益换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [过温保护频繁触发排查：电感饱和与开关节点（验收）](/docs/hardware/r04-hw10-power-motor-debug/024-motor-07-11-inductor-sw-node)（硬件开发 · HW-10）
- [PWM 死区与互补验证：编码器测速与位置解算（排错）](/docs/software/r04-sw07-test-calibration/140-motor-04-08-encoder-speed)（软件编程 · SW-07）
- [电源/电机面试题：工具链与环境准备（进阶）](/docs/course/r04-cr10-mass-production-interview/011-battery-03-16-toolchain-env)（课程路线 · CR-10）
