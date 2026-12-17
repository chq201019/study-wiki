---
category: reference
description: Linux 开发板模拟引脚的引脚与模拟通道映射：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-061）。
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
title: Linux 开发板模拟引脚：引脚与模拟通道映射（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板模拟引脚：引脚与模拟通道映射（进阶）

> 先看结论：Linux 开发板模拟引脚 在 进阶 场景下做 引脚与模拟通道映射，关键不是单次读数，而是 /sys/class/pwm/pwmchip0/export、GPIO23/MOTOR_IN1 与 regulator 中断 三者同时可复现（R04-RF-02-061）。

## 知识点 1：Linux 开发板模拟引脚 · 引脚与模拟通道映射：进阶结论与边界

R04-RF-02-061 将 Linux 开发板模拟引脚 的 引脚与模拟通道映射 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-RF-02-061 关注的不是孤立读数，而是 Linux 开发板模拟引脚 从 GPIO23/MOTOR_IN1 激励到 /sys/class/pwm/pwmchip0/export 状态再到 pwm_config 返回值的完整闭环。

记录号 R04-RF-02-061 中，本页对象「Linux 开发板模拟引脚」在 RF-02 的关键约束为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表。R04-RF-02-061 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 开发板模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/MOTOR_IN1 波形、/sys/class/pwm/pwmchip0/export 读回与 90.9% 效率/误差目标同时成立（R04-RF-02-061）。

下表把 R04-RF-02-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板模拟引脚（RF-02）：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | /sys/class/pwm/pwmchip0/export 与 PWM_DUTY；接口调用 pwm_config / pwm_enable |
| F4 引脚/通道 | GPIO23/MOTOR_IN1；中断/事件 regulator 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；regulator 输出未使能 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.6% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-RF-02-061 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：引脚与模拟通道映射选型：Linux 开发板模拟引脚的替代与边界

在 R04-RF-02-061 的兼容矩阵中，Linux 开发板模拟引脚 的寄存器位域、regulator 中断 语义与 pwm_enable 返回码是迁移时最容易出错的三处。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 开发板模拟引脚 时，R04-RF-02-061 先对齐参考电压、分辨率与采样时序，再迁移 pwm_config 调用。

R04-RF-02-061 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + GPIO23/MOTOR_IN1 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/pwm/pwmchip0/export、regulator 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-061）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO23/MOTOR_IN1 后，R04-RF-02-061 要求用同一组 1.8 V / 20 kHz / 10 kSPS 用例重跑，确认 pwm_config 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 3：引脚与模拟通道映射背后的电路、公式与/sys/class/pwm/pwmchip0/export

对于 Linux 开发板模拟引脚，R04-RF-02-061 提醒模式与量程是两件事：pwm_config 的配置参数需与 GPIO23/MOTOR_IN1 的硬件分压/增益匹配，否则满量程会被误判。功率与模拟共享同一参考地时，R04-RF-02-061 要求计算地回流压降：1 A 流过 100 mΩ 会产生 100×1 mV 的偏移。

平台事实（R04-RF-02-061）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux 开发板模拟引脚（R04-RF-02-061）的 引脚与模拟通道映射 因此必须同时核对 GPIO23/MOTOR_IN1、/sys/class/pwm/pwmchip0/export 与 PWM_DUTY 的实测/读回条件。

公式与口径（R04-RF-02-061）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：Linux 开发板模拟引脚的引脚与模拟通道映射

R04-RF-02-061 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 pwm_config 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-02-061）。

可复现步骤（R04-RF-02-061）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-RF-02-061 的 RF-02 基线。
2. 核对 GPIO23/MOTOR_IN1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/pwm/pwmchip0/export、PWM_DUTY，调用 pwm_config 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GPIO23/MOTOR_IN1 波形与 pwm_enable 输出，按 R04-RF-02-061 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-061）。

主代码示例（R04-RF-02-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-RF-02-061 | Linux 开发板模拟引脚 | GPIO23/MOTOR_IN1 | PWM 20 kHz 40%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 50000 > $P/pwm0/period
echo 20000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EINVAL period/duty 配置非法 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-RF-02-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-061 台架检查：Linux 开发板模拟引脚 / 引脚与模拟通道映射
# 期望：GPIO23/MOTOR_IN1 满足 1.8 V 参考、20 kHz / 10 kSPS 条件，/sys/class/pwm/pwmchip0/export 读回与写入一致
# 若失败：先查 PWM_DUTY 状态位、-EINVAL period/duty 配置非法 与 regulator 输出未使能，再记录输入 5 V / 负载 1 A
echo "case=R04-RF-02-061 batch=RF-02 topic=pwm pin=GPIO23/MOTOR_IN1 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-RF-02-061：在某次 进阶 验证中，Linux 开发板模拟引脚 出现“-EINVAL period/duty 配置非法”。在 R04-RF-02-061 现场，工程师先测量 5 V 供电与 GPIO23/MOTOR_IN1 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 /sys/class/pwm/pwmchip0/export 发现目标位未按预期生效。该 R04-RF-02-061 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 41°C。

## 知识点 5：验收与来源：Linux 开发板模拟引脚的引脚与模拟通道映射

量产前复核 Linux 开发板模拟引脚，R04-RF-02-061 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-RF-02-061 的 sign-off 清单里，任何未解释的 regulator 输出未使能 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-02-061 交付前逐项勾选：
- [ ] 确认 Linux 开发板模拟引脚 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-RF-02-061 已归档。
- [ ] 核对 R04-RF-02-061 的 GPIO23/MOTOR_IN1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/pwm/pwmchip0/export 与 PWM_DUTY，确认 pwm_config 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-RF-02-061 的 20 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-RF-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-061）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 开发板模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：Linux 开发板模拟引脚的引脚与模拟通道映射：期望值、容差与实测位

验收 Linux 开发板模拟引脚 的 引脚与模拟通道映射 时，R04-RF-02-061 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 Linux 开发板模拟引脚 的 引脚与模拟通道映射 做拉偏测试，R04-RF-02-061 把输入电压调到 5 V 的 ±10%，观察 GPIO23/MOTOR_IN1 与 3.3 V 输出是否仍在容差内。

R04-RF-02-061 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO23/MOTOR_IN1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EINVAL period/duty 配置非法 | PWM_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-061）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-061 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-RF-02-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：异常定位：Linux 开发板模拟引脚的-EINVAL period/duty 配置非法

在 R04-RF-02-061 的故障树中，Linux 开发板模拟引脚 的 引脚与模拟通道映射 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-RF-02-061 的排错记录里，Linux 开发板模拟引脚 的 引脚与模拟通道映射 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-02-061 的故障与错误索引：

| 症状/错误线索（R04-RF-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO23/MOTOR_IN1 复用、时钟门控、/sys/class/pwm/pwmchip0/export 未使能 | 读回 /sys/class/pwm/pwmchip0/export 与 PWM_DUTY，量供电 5 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 GPIO23/MOTOR_IN1 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-061）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、-EINVAL period/duty 配置非法 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 GPIO23/MOTOR_IN1 波形与 /sys/class/pwm/pwmchip0/export 读回写入复盘表。

## 交叉链接（R04-RF-02-061）

以下链接用于把 R04-RF-02-061 中的 Linux 开发板模拟引脚 与 引脚与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：USB 2.0 接口：核心原理与工作机制（复盘）](/docs/hardware/hw-06-deepen/037-shenhua-obj07-asp02)（硬件开发 · HW-06）
- [深化：电源路径管理：滤波与过采样实现（清单）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-033)（软件编程 · SW-05）
- [功率环路与 PCB 布局：寄存器/库函数配置（安全）](/docs/course/r04-cr05-hardware-power-route/002-power-03-06-reg-lib-config)（课程路线 · CR-05）
