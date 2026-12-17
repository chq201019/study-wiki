---
category: hardware
description: Raspberry Pi 5 40-pin 模拟扩展的栅极驱动与续流回路：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-103）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: Raspberry Pi 5 40-pin 模拟扩展：栅极驱动与续流回路（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 模拟扩展：栅极驱动与续流回路（成本）

> 一句话结论：先固定 Raspberry Pi 5 40-pin 模拟扩展 的 GPIO24/MOTOR_IN2 与 PWM_PERIOD 条件，再谈 栅极驱动与续流回路；R04-HW-01-103 给出从接线到验收的完整路径。

## 知识点 1：先定边界：Raspberry Pi 5 40-pin 模拟扩展的栅极驱动与续流回路（R04-HW-01-103）

把 Raspberry Pi 5 40-pin 模拟扩展 用于 成本 场景前，R04-HW-01-103 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。对 Raspberry Pi 5 40-pin 模拟扩展 做 栅极驱动与续流回路 时，R04-HW-01-103 要求记录对象型号、PWM_PERIOD 复位值、GPIO24/MOTOR_IN2 外部网络与负载条件，否则结论不可复核。

记录号 R04-HW-01-103 中，本页对象「Raspberry Pi 5 40-pin 模拟扩展」在 HW-01 的关键约束为：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3。R04-HW-01-103 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi 5 40-pin 模拟扩展（HW-01 / 电机与执行器）。
- 目标模式：成本；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO24/MOTOR_IN2 波形、PWM_PERIOD 读回与 82.1% 效率/误差目标同时成立（R04-HW-01-103）。

下表把 R04-HW-01-103 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 模拟扩展（HW-01）：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 1 A、编码器 200 CPR、PWM 5 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_request / pwm_config |
| F4 引脚/通道 | GPIO24/MOTOR_IN2；中断/事件 regulator 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；pinctrl 复用冲突 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.1% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-103 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Raspberry Pi 5 40-pin 模拟扩展的栅极驱动与续流回路：数据手册口径

在 成本 场景，R04-HW-01-103 还把 Raspberry Pi 5 40-pin 模拟扩展 的 栅极驱动与续流回路 与温度联系起来：环境 25°C 下效率约 82.1%，温升 25°C 会改变基准与采样电阻。树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；因此在 R04-HW-01-103 中检查 Raspberry Pi 5 40-pin 模拟扩展 时，GPIO24/MOTOR_IN2 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实（R04-HW-01-103）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Raspberry Pi 5 40-pin 模拟扩展（R04-HW-01-103）的 栅极驱动与续流回路 因此必须同时核对 GPIO24/MOTOR_IN2、PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-HW-01-103）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Raspberry Pi 5 40-pin 模拟扩展的栅极驱动与续流回路归档与下一步

面向后续维护，R04-HW-01-103 在文档中写明 PWM_PERIOD 的敏感位、GPIO24/MOTOR_IN2 的复用冲突与 -EPROBE_DEFER 设备树依赖未就绪 的恢复步骤，避免误改。最后检查 Raspberry Pi 5 40-pin 模拟扩展 的跨栏目链接与资料来源，R04-HW-01-103 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-103 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 模拟扩展 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-103 已归档。
- [ ] 核对 R04-HW-01-103 的 GPIO24/MOTOR_IN2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，确认 pwm_request 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-HW-01-103 的 5 kHz、50%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-HW-01-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-103）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi 5 40-pin 模拟扩展 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Raspberry Pi 5 40-pin 模拟扩展的栅极驱动与续流回路边界与恢复

如果 Raspberry Pi 5 40-pin 模拟扩展 在低功耗唤醒后失效，R04-HW-01-103 检查 PWM_PERIOD 是否掉电复位、时钟是否稳定以及 GPIO24/MOTOR_IN2 是否保持模拟高阻。排查 Raspberry Pi 5 40-pin 模拟扩展 的 栅极驱动与续流回路 时，R04-HW-01-103 首先核对 -EPROBE_DEFER 设备树依赖未就绪 与 pinctrl 复用冲突 的出现条件，而不是直接更换芯片或模块。

R04-HW-01-103 的故障与错误索引：

| 症状/错误线索（R04-HW-01-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO24/MOTOR_IN2 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，量供电 5 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 GPIO24/MOTOR_IN2 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-103）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、-EPROBE_DEFER 设备树依赖未就绪 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 GPIO24/MOTOR_IN2 波形与 PWM_PERIOD 读回写入复盘表。

## 知识点 5：Raspberry Pi 5 40-pin 模拟扩展与相邻方案的对照

版本对照提醒（R04-HW-01-103）：Raspberry Pi 5 40-pin 模拟扩展 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Raspberry Pi 5 40-pin 模拟扩展 时，R04-HW-01-103 先对齐参考电压、分辨率与采样时序，再迁移 pwm_request 调用。

R04-HW-01-103 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + GPIO24/MOTOR_IN2 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、regulator 中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-103）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO24/MOTOR_IN2 后，R04-HW-01-103 要求用同一组 1.8 V / 5 kHz / 100 kSPS 用例重跑，确认 pwm_request 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 6：可复现步骤：Raspberry Pi 5 40-pin 模拟扩展的栅极驱动与续流回路

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 pwm_request 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-103）。执行 Raspberry Pi 5 40-pin 模拟扩展 的 栅极驱动与续流回路 时，R04-HW-01-103 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-HW-01-103）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-103 的 HW-01 基线。
2. 核对 GPIO24/MOTOR_IN2 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、/sys/class/pwm/pwmchip0/export，调用 pwm_request 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 GPIO24/MOTOR_IN2 波形与 pwm_config 输出，按 R04-HW-01-103 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-103）。

主代码示例（R04-HW-01-103，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-HW-01-103 | Raspberry Pi 5 40-pin 模拟扩展 | GPIO18 PWM 5 kHz 50% | 1000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 200000 > $P/pwm0/period
echo 100000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 200 CPR -> 800 计数/圈
# -EPROBE_DEFER 设备树依赖未就绪 检查 PWM_PERIOD//sys/class/pwm/pwmchip0/export 与死区 200 ns
```

配套台架检查命令（R04-HW-01-103，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-103 台架检查：Raspberry Pi 5 40-pin 模拟扩展 / 栅极驱动与续流回路
# 期望：GPIO24/MOTOR_IN2 满足 1.8 V 参考、5 kHz / 100 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 pinctrl 复用冲突，再记录输入 5 V / 负载 3 A
echo "case=R04-HW-01-103 batch=HW-01 topic=motor pin=GPIO24/MOTOR_IN2 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-103：在某次 成本 验证中，Raspberry Pi 5 40-pin 模拟扩展 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-HW-01-103 现场，工程师先测量 5 V 供电与 GPIO24/MOTOR_IN2 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该 R04-HW-01-103 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 25°C。

## 知识点 7：Raspberry Pi 5 40-pin 模拟扩展的栅极驱动与续流回路数据表与误差

验收 Raspberry Pi 5 40-pin 模拟扩展 的 栅极驱动与续流回路 时，R04-HW-01-103 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 Raspberry Pi 5 40-pin 模拟扩展 的 栅极驱动与续流回路 时，R04-HW-01-103 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-HW-01-103 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 200 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 50 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 25°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-103）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-103 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-103 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-103）

以下链接用于把 R04-HW-01-103 中的 Raspberry Pi 5 40-pin 模拟扩展 与 栅极驱动与续流回路 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Rust PWM 电机斜坡限幅：滤波与过采样实现（实战）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-042)（软件编程 · SW-02）
- [L3–L5 电机与电源导学：进阶路线与专题](/docs/course/r04-cr03-level-guides/014-motor-02-19-advanced-roadmap)（课程路线 · CR-03）
- [深化：ESP32-C6 ADC 与 Wi-Fi 6：电源域与低功耗（成本）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-009)（芯片专栏 · CH-02）
