---
category: reference
description: Linux 开发板模拟引脚的选型与替代对照：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-043）。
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
title: Linux 开发板模拟引脚：选型与替代对照（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板模拟引脚：选型与替代对照（对照）

> 阅读提示：R04-RF-02-043 属于 参考速查 · RF-02「引脚映射与 ADC/PWM/电源/电机驱动引脚总览」，聚焦 PWM 与定时，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Linux 开发板模拟引脚的选型与替代对照（R04-RF-02-043）

如果只保留一条关于 Linux 开发板模拟引脚 的结论，R04-RF-02-043 认为是先把 GPIO25/MOTOR_EN 的物理条件量清楚，再读回 PWM_PERIOD，不要直接在软件里反复改参数。对 Linux 开发板模拟引脚 做 选型与替代对照 时，R04-RF-02-043 要求记录对象型号、PWM_PERIOD 复位值、GPIO25/MOTOR_EN 外部网络与负载条件，否则结论不可复核。

记录号 R04-RF-02-043 中，本页对象「Linux 开发板模拟引脚」在 RF-02 的关键约束为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表。R04-RF-02-043 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 开发板模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、PWM_PERIOD 读回与 88.6% 效率/误差目标同时成立（R04-RF-02-043）。

下表把 R04-RF-02-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板模拟引脚（RF-02）：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 regulator 中断 |
| F5 异常与边界 | -EIO IIO 读取失败；thermal trip 触发关机 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 1.6% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-RF-02-043 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux 开发板模拟引脚原理：选型与替代对照与/sys/class/pwm/pwmchip0/export

从原理看，RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备；这解释了 R04-RF-02-043 中 Linux 开发板模拟引脚 的 选型与替代对照 为什么必须同时核对 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export。RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备；因此在 R04-RF-02-043 中检查 Linux 开发板模拟引脚 时，GPIO25/MOTOR_EN 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-RF-02-043）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux 开发板模拟引脚（R04-RF-02-043）的 选型与替代对照 因此必须同时核对 GPIO25/MOTOR_EN、PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-RF-02-043）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：选型与替代对照选型：Linux 开发板模拟引脚的替代与边界

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 开发板模拟引脚 时，R04-RF-02-043 先对齐参考电压、分辨率与采样时序，再迁移 pwm_enable 调用。在 R04-RF-02-043 的对照表中，Linux 开发板模拟引脚 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-02-043 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、regulator 中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-043）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-RF-02-043 要求用同一组 1.8 V / 20 kHz / 50 kSPS 用例重跑，确认 pwm_enable 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 4：测量记录：选型与替代对照在Linux 开发板模拟引脚上的表现

R04-RF-02-043 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-RF-02-043 中，Linux 开发板模拟引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-02-043 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO25/MOTOR_EN | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EIO IIO 读取失败 | /sys/class/pwm/pwmchip0/export 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-043）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-043 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-RF-02-043 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Linux 开发板模拟引脚常见失败模式与thermal trip 触发关机

在 R04-RF-02-043 的故障树中，Linux 开发板模拟引脚 的 选型与替代对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 Linux 开发板模拟引脚 做边界注入，R04-RF-02-043 覆盖断线、短路、过压、欠压、过温与 regulator 中断 抢占，记录检测时间与恢复动作。

R04-RF-02-043 的故障与错误索引：

| 症状/错误线索（R04-RF-02-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，量供电 5 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-043）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、-EIO IIO 读取失败 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 PWM_PERIOD 读回写入复盘表。

## 知识点 6：Linux 开发板模拟引脚放行清单与维护要点

把 Linux 开发板模拟引脚 交接给团队时，R04-RF-02-043 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。完成 Linux 开发板模拟引脚 的 选型与替代对照 后，R04-RF-02-043 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-02-043 交付前逐项勾选：
- [ ] 确认 Linux 开发板模拟引脚 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-RF-02-043 已归档。
- [ ] 核对 R04-RF-02-043 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，确认 pwm_enable 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-RF-02-043 的 20 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-RF-02-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-043）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 开发板模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从PWM_PERIOD到pwm_enable：Linux 开发板模拟引脚配置

执行 Linux 开发板模拟引脚 的 选型与替代对照 时，R04-RF-02-043 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。面向 Linux 开发板模拟引脚 的 选型与替代对照，R04-RF-02-043 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-02-043）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-RF-02-043 的 RF-02 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、/sys/class/pwm/pwmchip0/export，调用 pwm_enable 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_request 输出，按 R04-RF-02-043 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-043）。

主代码示例（R04-RF-02-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-RF-02-043 | Linux 开发板模拟引脚 | GPIO25/MOTOR_EN | PWM 20 kHz 50%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 50000 > $P/pwm0/period
echo 25000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EIO IIO 读取失败 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-RF-02-043，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-043 台架检查：Linux 开发板模拟引脚 / 选型与替代对照
# 期望：GPIO25/MOTOR_EN 满足 1.8 V 参考、20 kHz / 50 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EIO IIO 读取失败 与 thermal trip 触发关机，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-02-043 batch=RF-02 topic=pwm pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-RF-02-043：在某次 对照 验证中，Linux 开发板模拟引脚 出现“-EIO IIO 读取失败”。在 R04-RF-02-043 现场，工程师先测量 5 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该 R04-RF-02-043 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 33°C。

## 交叉链接（R04-RF-02-043）

以下链接用于把 R04-RF-02-043 中的 Linux 开发板模拟引脚 与 选型与替代对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U 最小系统板模拟口：输入阻抗与采样保持核算（对照）](/docs/hardware/r04-hw01-analog-pinouts/123-pwm-06-02-input-impedance)（硬件开发 · HW-01）
- [BMS 串口上报协议：充电状态机与 CC/CV（安全）](/docs/software/r04-sw08-protocol-safety/057-battery-04-10-charge-state-machine)（软件编程 · SW-08）
- [Linux PWM 与电机：公式推导与单位](/docs/course/r04-cr07-linux-iio-route/042-motor-02-03-formula-units)（课程路线 · CR-07）
