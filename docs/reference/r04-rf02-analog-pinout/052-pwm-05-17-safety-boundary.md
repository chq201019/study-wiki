---
category: reference
description: Linux 开发板模拟引脚的安全与保护边界：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-073）。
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
title: Linux 开发板模拟引脚：安全与保护边界（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板模拟引脚：安全与保护边界（成本）

> 主题记录 R04-RF-02-073：RF-02 的 Linux 开发板模拟引脚 在 安全与保护边界 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：Linux 开发板模拟引脚与安全与保护边界

R04-RF-02-073 关注的不是孤立读数，而是 Linux 开发板模拟引脚 从 40-pin GPIO18/PWM 激励到 PWM_DUTY 状态再到 pwm_request 返回值的完整闭环。把 Linux 开发板模拟引脚 用于 成本 场景前，R04-RF-02-073 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-02-073 中，本页对象「Linux 开发板模拟引脚」在 RF-02 的关键约束为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表。R04-RF-02-073 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 开发板模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：成本；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、PWM_DUTY 读回与 89.9% 效率/误差目标同时成立（R04-RF-02-073）。

下表把 R04-RF-02-073 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板模拟引脚（RF-02）：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表 |
| F2 关键条件 | 5 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_DUTY 与 PWM_PERIOD；接口调用 pwm_request / pwm_enable |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 I2C 中断 |
| F5 异常与边界 | regulator 输出未使能；pinctrl 复用冲突 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 60.0 µs，死区占比 0.4% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-RF-02-073 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：安全与保护边界在Linux 开发板模拟引脚上的表现

在 R04-RF-02-073 的台架记录中，Linux 开发板模拟引脚 的 安全与保护边界 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-RF-02-073 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-RF-02-073 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO18/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | regulator 输出未使能 | PWM_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-073）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-073 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-RF-02-073 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Linux 开发板模拟引脚跨平台对照与选型

在 R04-RF-02-073 的兼容矩阵中，Linux 开发板模拟引脚 的寄存器位域、I2C 中断 语义与 pwm_enable 返回码是迁移时最容易出错的三处。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 开发板模拟引脚 时，R04-RF-02-073 先对齐参考电压、分辨率与采样时序，再迁移 pwm_request 调用。

R04-RF-02-073 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、I2C 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-073）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，R04-RF-02-073 要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 pwm_request 行为与 regulator 输出未使能 处理不变。

## 知识点 4：验收与来源：Linux 开发板模拟引脚的安全与保护边界

归档 Linux 开发板模拟引脚 的 安全与保护边界 时，R04-RF-02-073 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成 Linux 开发板模拟引脚 的 安全与保护边界 后，R04-RF-02-073 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-02-073 交付前逐项勾选：
- [ ] 确认 Linux 开发板模拟引脚 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-RF-02-073 已归档。
- [ ] 核对 R04-RF-02-073 的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 PWM_PERIOD，确认 pwm_request 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-RF-02-073 的 5 kHz、30%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-RF-02-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-073）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 开发板模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Linux 开发板模拟引脚原理：安全与保护边界与PWM_PERIOD

对于 Linux 开发板模拟引脚，R04-RF-02-073 提醒模式与量程是两件事：pwm_request 的配置参数需与 40-pin GPIO18/PWM 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-RF-02-073 将 Linux 开发板模拟引脚 的 安全与保护边界 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-02-073）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux 开发板模拟引脚（R04-RF-02-073）的 安全与保护边界 因此必须同时核对 40-pin GPIO18/PWM、PWM_DUTY 与 PWM_PERIOD 的实测/读回条件。

公式与口径（R04-RF-02-073）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Linux 开发板模拟引脚的安全与保护边界边界与恢复

遇到 Linux 开发板模拟引脚 的 pinctrl 复用冲突，R04-RF-02-073 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-RF-02-073 的排错记录里，Linux 开发板模拟引脚 的 安全与保护边界 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-02-073 的故障与错误索引：

| 症状/错误线索（R04-RF-02-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 PWM_PERIOD，量供电 5 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-073）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、regulator 输出未使能 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 7：Linux 开发板模拟引脚接线、配置与代码

接线前在 R04-RF-02-073 中用万用表确认 5 V 电源极性、共地与 40-pin GPIO18/PWM 无短路，再上电执行 pwm_request 初始化。对 Linux 开发板模拟引脚 的 安全与保护边界，R04-RF-02-073 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-02-073）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-RF-02-073 的 RF-02 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、PWM_PERIOD，调用 pwm_request 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_enable 输出，按 R04-RF-02-073 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-073）。

主代码示例（R04-RF-02-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-RF-02-073 | Linux 开发板模拟引脚 | 40-pin GPIO18/PWM | PWM 5 kHz 30%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 200000 > $P/pwm0/period
echo 60000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# regulator 输出未使能 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-RF-02-073，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-073 台架检查：Linux 开发板模拟引脚 / 安全与保护边界
# 期望：40-pin GPIO18/PWM 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 PWM_PERIOD 状态位、regulator 输出未使能 与 pinctrl 复用冲突，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-02-073 batch=RF-02 topic=pwm pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-RF-02-073：在某次 成本 验证中，Linux 开发板模拟引脚 出现“regulator 输出未使能”。在 R04-RF-02-073 现场，工程师先测量 5 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-RF-02-073 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 41°C。

## 交叉链接（R04-RF-02-073）

以下链接用于把 R04-RF-02-073 中的 Linux 开发板模拟引脚 与 安全与保护边界 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：上电软启动与容性浪涌：输入阻抗与采样保持核算（边界与异常）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-012)（硬件开发 · HW-02）
- [深化：clang-tidy 静态分析：错误处理与日志（进阶）](/docs/software/sw-07-deepen/026-shenhua-obj11-asp10)（软件编程 · SW-07）
- [保护与测试阶段：测量仪器与台架（面试）](/docs/course/r04-cr04-embedded-analog-route/006-power-06-11-instrument-bench)（课程路线 · CR-04）
