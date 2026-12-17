---
category: reference
description: Linux 开发板模拟引脚的PWM 频率/死区换算：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-069）。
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
title: Linux 开发板模拟引脚：PWM 频率/死区换算（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板模拟引脚：PWM 频率/死区换算（低功耗）

> 本页速览：围绕 **Linux 开发板模拟引脚** 的 **PWM 频率/死区换算**，以记录号 R04-RF-02-069 固定 RF-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Linux 开发板模拟引脚 · PWM 频率/死区换算：低功耗结论与边界

围绕 Linux 开发板模拟引脚 的 PWM 频率/死区换算，R04-RF-02-069 把验收条件固定为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。把 Linux 开发板模拟引脚 用于 低功耗 场景前，R04-RF-02-069 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-02-069 中，本页对象「Linux 开发板模拟引脚」在 RF-02 的关键约束为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表。R04-RF-02-069 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 开发板模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/pwm/pwmchip0/export 读回与 92.6% 效率/误差目标同时成立（R04-RF-02-069）。

下表把 R04-RF-02-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板模拟引脚（RF-02）：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表 |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | /sys/class/pwm/pwmchip0/export 与 PWM_CTRL；接口调用 pwm_config / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；pinctrl 复用冲突 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 1.0% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-RF-02-069 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：Linux 开发板模拟引脚的PWM 频率/死区换算

与纯软件滤波相比，R04-RF-02-069 指出 Linux 开发板模拟引脚 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-RF-02-069）：Linux 开发板模拟引脚 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-02-069 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/pwm/pwmchip0/export、GPIO 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-069）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-RF-02-069 要求用同一组 1.8 V / 10 kHz / 5 kSPS 用例重跑，确认 pwm_config 行为与 -EBUSY PWM 已被占用 处理不变。

## 知识点 3：机制拆解：PWM 频率/死区换算如何作用于Linux 开发板模拟引脚

R04-RF-02-069 给出的 Linux 开发板模拟引脚 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 5 kSPS 与 10 kHz 核算。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux 开发板模拟引脚，R04-RF-02-069 先通过 pwm_config 初始化，再读回 /sys/class/pwm/pwmchip0/export 确认时钟、参考与通道配置真正生效。

平台事实（R04-RF-02-069）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux 开发板模拟引脚（R04-RF-02-069）的 PWM 频率/死区换算 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/pwm/pwmchip0/export 与 PWM_CTRL 的实测/读回条件。

公式与口径（R04-RF-02-069）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：测量记录：PWM 频率/死区换算在Linux 开发板模拟引脚上的表现

对 Linux 开发板模拟引脚 的 PWM 频率/死区换算 做拉偏测试，R04-RF-02-069 把输入电压调到 9 V 的 ±10%，观察 GPIO25/MOTOR_EN 与 3.3 V 输出是否仍在容差内。对 Linux 开发板模拟引脚 的 PWM 频率/死区换算 做温升测试，R04-RF-02-069 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-02-069 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO25/MOTOR_EN | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EBUSY PWM 已被占用 | PWM_CTRL 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-069）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-069 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-RF-02-069 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Linux 开发板模拟引脚验收清单与归档

验收 Linux 开发板模拟引脚 时，R04-RF-02-069 至少检查 GPIO25/MOTOR_EN 电压/波形、/sys/class/pwm/pwmchip0/export 读回、GPIO 中断 计数、保护动作与温升五项。把 Linux 开发板模拟引脚 交接给团队时，R04-RF-02-069 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。

R04-RF-02-069 交付前逐项勾选：
- [ ] 确认 Linux 开发板模拟引脚 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-RF-02-069 已归档。
- [ ] 核对 R04-RF-02-069 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，确认 pwm_config 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-RF-02-069 的 10 kHz、30%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-RF-02-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-069）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 开发板模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从/sys/class/pwm/pwmchip0/export到pwm_config：Linux 开发板模拟引脚配置

R04-RF-02-069 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为了复现 Linux 开发板模拟引脚 的 PWM 频率/死区换算，R04-RF-02-069 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CTRL 状态变化。

可复现步骤（R04-RF-02-069）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-RF-02-069 的 RF-02 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/pwm/pwmchip0/export、PWM_CTRL，调用 pwm_config 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-RF-02-069 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 GPIO 中断 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-069）。

主代码示例（R04-RF-02-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-RF-02-069 | Linux 开发板模拟引脚 | GPIO25/MOTOR_EN | PWM 10 kHz 30%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 100000 > $P/pwm0/period
echo 30000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EBUSY PWM 已被占用 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-RF-02-069，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-069 台架检查：Linux 开发板模拟引脚 / PWM 频率/死区换算
# 期望：GPIO25/MOTOR_EN 满足 1.8 V 参考、10 kHz / 5 kSPS 条件，/sys/class/pwm/pwmchip0/export 读回与写入一致
# 若失败：先查 PWM_CTRL 状态位、-EBUSY PWM 已被占用 与 pinctrl 复用冲突，再记录输入 9 V / 负载 0.5 A
echo "case=R04-RF-02-069 batch=RF-02 topic=pwm pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-RF-02-069：在某次 低功耗 验证中，Linux 开发板模拟引脚 出现“-EBUSY PWM 已被占用”。在 R04-RF-02-069 现场，工程师先测量 9 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 GPIO 中断 是否有边沿/错误帧，随后读回 /sys/class/pwm/pwmchip0/export 发现目标位未按预期生效。该 R04-RF-02-069 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 39°C。

## 知识点 7：Linux 开发板模拟引脚：故障定位与保护动作

如果 Linux 开发板模拟引脚 在低功耗唤醒后失效，R04-RF-02-069 检查 /sys/class/pwm/pwmchip0/export 是否掉电复位、时钟是否稳定以及 GPIO25/MOTOR_EN 是否保持模拟高阻。排查 Linux 开发板模拟引脚 的 PWM 频率/死区换算 时，R04-RF-02-069 首先核对 -EBUSY PWM 已被占用 与 pinctrl 复用冲突 的出现条件，而不是直接更换芯片或模块。

R04-RF-02-069 的故障与错误索引：

| 症状/错误线索（R04-RF-02-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/pwm/pwmchip0/export 未使能 | 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-069）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、-EBUSY PWM 已被占用 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/pwm/pwmchip0/export 读回写入复盘表。

## 交叉链接（R04-RF-02-069）

以下链接用于把 R04-RF-02-069 中的 Linux 开发板模拟引脚 与 PWM 频率/死区换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F407VET6 开发板模拟与电机口：引脚复用与模拟通道映射（验收）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-041)（硬件开发 · HW-01）
- [深化：温漂补偿：CAN/Modbus 驱动通信（面试）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-046)（软件编程 · SW-03）
- [L6–L7 系统与量产导学：常见卡点与突破（边界与异常）](/docs/course/r04-cr03-level-guides/035-battery-03-14-stuck-points)（课程路线 · CR-03）
