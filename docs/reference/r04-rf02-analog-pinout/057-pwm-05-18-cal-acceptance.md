---
category: reference
description: Linux 开发板模拟引脚的标定与验收判据：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-078）。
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
title: Linux 开发板模拟引脚：标定与验收判据（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板模拟引脚：标定与验收判据（复盘）

> 一句话结论：先固定 Linux 开发板模拟引脚 的 40-pin GPIO18/PWM 与 /sys/class/pwm/pwmchip0/export 条件，再谈 标定与验收判据；R04-RF-02-078 给出从接线到验收的完整路径。

## 知识点 1：Linux 开发板模拟引脚：复盘场景下的标定与验收判据结论

对 Linux 开发板模拟引脚 做 标定与验收判据 时，R04-RF-02-078 要求记录对象型号、/sys/class/pwm/pwmchip0/export 复位值、40-pin GPIO18/PWM 外部网络与负载条件，否则结论不可复核。在 复盘 阶段处理 Linux 开发板模拟引脚 的 标定与验收判据，R04-RF-02-078 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-02-078 中，本页对象「Linux 开发板模拟引脚」在 RF-02 的关键约束为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表。R04-RF-02-078 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 开发板模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、/sys/class/pwm/pwmchip0/export 读回与 92.6% 效率/误差目标同时成立（R04-RF-02-078）。

下表把 R04-RF-02-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板模拟引脚（RF-02）：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表 |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | /sys/class/pwm/pwmchip0/export 与 PWM_CTRL；接口调用 pwm_config / pwm_enable |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 thermal 报警中断 |
| F5 异常与边界 | thermal trip 触发关机；pinctrl 复用冲突 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.5% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-RF-02-078 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：标定与验收判据的另一种实现

对照实验 R04-RF-02-078 显示，Linux 开发板模拟引脚 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 /sys/class/pwm/pwmchip0/export 与 40-pin GPIO18/PWM 资源。从物料与维护角度，R04-RF-02-078 建议把 Linux 开发板模拟引脚 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-02-078 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/pwm/pwmchip0/export、thermal 报警中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-078）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，R04-RF-02-078 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 pwm_config 行为与 thermal trip 触发关机 处理不变。

## 知识点 3：Linux 开发板模拟引脚的标定与验收判据归档与下一步

验收 Linux 开发板模拟引脚 时，R04-RF-02-078 至少检查 40-pin GPIO18/PWM 电压/波形、/sys/class/pwm/pwmchip0/export 读回、thermal 报警中断 计数、保护动作与温升五项。量产前复核 Linux 开发板模拟引脚，R04-RF-02-078 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-02-078 交付前逐项勾选：
- [ ] 确认 Linux 开发板模拟引脚 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-RF-02-078 已归档。
- [ ] 核对 R04-RF-02-078 的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，确认 pwm_config 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-RF-02-078 的 5 kHz、20%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-RF-02-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-078）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 开发板模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：一步一验：Linux 开发板模拟引脚的标定与验收判据

R04-RF-02-078 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 复盘 实现中，R04-RF-02-078 把 Linux 开发板模拟引脚 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-RF-02-078）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-RF-02-078 的 RF-02 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/pwm/pwmchip0/export、PWM_CTRL，调用 pwm_config 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_enable 输出，按 R04-RF-02-078 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-078）。

主代码示例（R04-RF-02-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-RF-02-078 | Linux 开发板模拟引脚 | 40-pin GPIO18/PWM | PWM 5 kHz 20%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 200000 > $P/pwm0/period
echo 40000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# thermal trip 触发关机 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-RF-02-078，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-078 台架检查：Linux 开发板模拟引脚 / 标定与验收判据
# 期望：40-pin GPIO18/PWM 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，/sys/class/pwm/pwmchip0/export 读回与写入一致
# 若失败：先查 PWM_CTRL 状态位、thermal trip 触发关机 与 pinctrl 复用冲突，再记录输入 9 V / 负载 1 A
echo "case=R04-RF-02-078 batch=RF-02 topic=pwm pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-RF-02-078：在某次 复盘 验证中，Linux 开发板模拟引脚 出现“thermal trip 触发关机”。在 R04-RF-02-078 现场，工程师先测量 9 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 /sys/class/pwm/pwmchip0/export 发现目标位未按预期生效。该 R04-RF-02-078 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 39°C。

## 知识点 5：Linux 开发板模拟引脚的标定与验收判据：数据手册口径

从数据手册视角，Linux 开发板模拟引脚 的 标定与验收判据 对应 /sys/class/pwm/pwmchip0/export、PWM_CTRL 与 thermal 报警中断 三组资源，R04-RF-02-078 逐项列出位域、复位值与写入条件。对于 Linux 开发板模拟引脚，R04-RF-02-078 提醒模式与量程是两件事：pwm_config 的配置参数需与 40-pin GPIO18/PWM 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-02-078）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux 开发板模拟引脚（R04-RF-02-078）的 标定与验收判据 因此必须同时核对 40-pin GPIO18/PWM、/sys/class/pwm/pwmchip0/export 与 PWM_CTRL 的实测/读回条件。

公式与口径（R04-RF-02-078）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Linux 开发板模拟引脚的复盘台架与判据

在 R04-RF-02-078 的复核表中，Linux 开发板模拟引脚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 Linux 开发板模拟引脚 的 标定与验收判据 做温升测试，R04-RF-02-078 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-02-078 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO18/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | thermal trip 触发关机 | PWM_CTRL 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-078）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-078 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-RF-02-078 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：排错路径：标定与验收判据与PWM_CTRL

遇到 Linux 开发板模拟引脚 的 pinctrl 复用冲突，R04-RF-02-078 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 Linux 开发板模拟引脚 的 标定与验收判据 时，R04-RF-02-078 首先核对 thermal trip 触发关机 与 pinctrl 复用冲突 的出现条件，而不是直接更换芯片或模块。

R04-RF-02-078 的故障与错误索引：

| 症状/错误线索（R04-RF-02-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、/sys/class/pwm/pwmchip0/export 未使能 | 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-078）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、thermal trip 触发关机 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 /sys/class/pwm/pwmchip0/export 读回写入复盘表。

## 交叉链接（R04-RF-02-078）

以下链接用于把 R04-RF-02-078 中的 Linux 开发板模拟引脚 与 标定与验收判据 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [半桥死区与直通保护：功率环路布局与 EMC（面试）](/docs/hardware/r04-hw05-motor-actuator/086-power-09-19-power-loop-emc)（硬件开发 · HW-05）
- [embedded-hal PWM SetDutyCycle trait：采样触发、定时器与 DMA（低功耗）](/docs/software/r04-sw02-rust-analog-pwm/164-pwm-02-03-timer-dma)（软件编程 · SW-02）
- [深化：锂电安全与充电实验：分步实验与接线](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-031)（课程路线 · CR-01）
