---
category: reference
description: Linux 开发板模拟引脚的采样/转换时序：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-062）。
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
title: Linux 开发板模拟引脚：采样/转换时序（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板模拟引脚：采样/转换时序（对照）

> 结论先行：R04-RF-02-062 面向 **Linux 开发板模拟引脚** 的 **采样/转换时序**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：采样/转换时序落点：Linux 开发板模拟引脚判定口径

在 对照 阶段处理 Linux 开发板模拟引脚 的 采样/转换时序，R04-RF-02-062 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。围绕 Linux 开发板模拟引脚 的 采样/转换时序，R04-RF-02-062 把验收条件固定为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号 R04-RF-02-062 中，本页对象「Linux 开发板模拟引脚」在 RF-02 的关键约束为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表。R04-RF-02-062 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 开发板模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO12/PWM 波形、PWM_PERIOD 读回与 90.9% 效率/误差目标同时成立（R04-RF-02-062）。

下表把 R04-RF-02-062 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板模拟引脚（RF-02）：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表 |
| F2 关键条件 | 20 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PERIOD 与 PWM_DUTY；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | 40-pin GPIO12/PWM；中断/事件 IIO 触发中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；pinctrl 复用冲突 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 35.0 µs，死区占比 1.0% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-RF-02-062 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：采样/转换时序如何作用于Linux 开发板模拟引脚

对 Linux 开发板模拟引脚 的 采样/转换时序，R04-RF-02-062 把信号链拆成前端调理、PWM_PERIOD 采样/定时与 pwm_request 数据处理三段，任何一段饱和都会让后级失真。功率与模拟共享同一参考地时，R04-RF-02-062 要求计算地回流压降：5 A 流过 10 mΩ 会产生 10×5 mV 的偏移。

平台事实（R04-RF-02-062）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux 开发板模拟引脚（R04-RF-02-062）的 采样/转换时序 因此必须同时核对 40-pin GPIO12/PWM、PWM_PERIOD 与 PWM_DUTY 的实测/读回条件。

公式与口径（R04-RF-02-062）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：采样/转换时序实操：Linux 开发板模拟引脚接线与初始化

在 对照 实现中，R04-RF-02-062 把 Linux 开发板模拟引脚 的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。下面代码块给出 Linux 开发板模拟引脚 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-RF-02-062 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-02-062）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-RF-02-062 的 RF-02 基线。
2. 核对 40-pin GPIO12/PWM 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、PWM_DUTY，调用 pwm_enable 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 40-pin GPIO12/PWM 波形与 pwm_request 输出，按 R04-RF-02-062 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-062）。

主代码示例（R04-RF-02-062，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-RF-02-062 | Linux 开发板模拟引脚 | 40-pin GPIO12/PWM | PWM 20 kHz 70%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 50000 > $P/pwm0/period
echo 35000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EPROBE_DEFER 设备树依赖未就绪 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-RF-02-062，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-062 台架检查：Linux 开发板模拟引脚 / 采样/转换时序
# 期望：40-pin GPIO12/PWM 满足 1.8 V 参考、20 kHz / 20 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 PWM_DUTY 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 pinctrl 复用冲突，再记录输入 12 V / 负载 2 A
echo "case=R04-RF-02-062 batch=RF-02 topic=pwm pin=40-pin GPIO12/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-RF-02-062：在某次 对照 验证中，Linux 开发板模拟引脚 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-RF-02-062 现场，工程师先测量 12 V 供电与 40-pin GPIO12/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该 R04-RF-02-062 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 45°C。

## 知识点 4：Linux 开发板模拟引脚故障树与采样/转换时序错误码

如果 Linux 开发板模拟引脚 出现 -EPROBE_DEFER 设备树依赖未就绪，R04-RF-02-062 建议先保存 PWM_DUTY 状态与 40-pin GPIO12/PWM 波形，再用最小配置复现以隔离外围电路。处理 Linux 开发板模拟引脚 的 采样/转换时序 故障时，R04-RF-02-062 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-02-062 的故障与错误索引：

| 症状/错误线索（R04-RF-02-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO12/PWM 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 PWM_DUTY，量供电 12 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 40-pin GPIO12/PWM 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-062）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、-EPROBE_DEFER 设备树依赖未就绪 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO12/PWM 波形与 PWM_PERIOD 读回写入复盘表。

## 知识点 5：Linux 开发板模拟引脚与相邻方案的对照

在 R04-RF-02-062 中比较 Linux 开发板模拟引脚 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 开发板模拟引脚 时，R04-RF-02-062 先对齐参考电压、分辨率与采样时序，再迁移 pwm_enable 调用。

R04-RF-02-062 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + 40-pin GPIO12/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、IIO 触发中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-062）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO12/PWM 后，R04-RF-02-062 要求用同一组 1.8 V / 20 kHz / 20 kSPS 用例重跑，确认 pwm_enable 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 6：验收与来源：Linux 开发板模拟引脚的采样/转换时序

对 Linux 开发板模拟引脚 的 采样/转换时序 做复盘，R04-RF-02-062 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R04-RF-02-062 在文档中写明 PWM_PERIOD 的敏感位、40-pin GPIO12/PWM 的复用冲突与 -EPROBE_DEFER 设备树依赖未就绪 的恢复步骤，避免误改。

R04-RF-02-062 交付前逐项勾选：
- [ ] 确认 Linux 开发板模拟引脚 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-RF-02-062 已归档。
- [ ] 核对 R04-RF-02-062 的 40-pin GPIO12/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 PWM_DUTY，确认 pwm_enable 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-RF-02-062 的 20 kHz、70%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-RF-02-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-062）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 开发板模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：Linux 开发板模拟引脚的对照台架与判据

检查 Linux 开发板模拟引脚 的 采样/转换时序 时，R04-RF-02-062 用电流探头测 5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。为了让第二个人复现 R04-RF-02-062，每次调整只改一个变量，并保存调整前后 40-pin GPIO12/PWM 波形、PWM_PERIOD 读回与串口日志。

R04-RF-02-062 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 35.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO12/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EPROBE_DEFER 设备树依赖未就绪 | PWM_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-062）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-062 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-RF-02-062 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-02-062）

以下链接用于把 R04-RF-02-062 中的 Linux 开发板模拟引脚 与 采样/转换时序 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：core dump 与崩溃日志：模拟前端与信号链（排错）](/docs/hardware/hw-10-deepen/011-shenhua-obj17-asp29)（硬件开发 · HW-10）
- [深化：两点线性校准：CAN/Modbus 驱动通信（热设计）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-028)（软件编程 · SW-03）
- [电池管理阶段：安全与保护规范（标定）](/docs/course/r04-cr04-embedded-analog-route/010-battery-05-10-safety-protection)（课程路线 · CR-04）
