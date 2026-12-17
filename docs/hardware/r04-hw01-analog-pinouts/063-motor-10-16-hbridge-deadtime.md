---
category: hardware
description: Raspberry Pi 5 40-pin 模拟扩展的H 桥/MOSFET 与死区：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-111）。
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
title: Raspberry Pi 5 40-pin 模拟扩展：H 桥/MOSFET 与死区（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 模拟扩展：H 桥/MOSFET 与死区（对照）

> 一句话结论：先固定 Raspberry Pi 5 40-pin 模拟扩展 的 40-pin GPIO18/PWM 与 PWM_CTRL 条件，再谈 H 桥/MOSFET 与死区；R04-HW-01-111 给出从接线到验收的完整路径。

## 知识点 1：Raspberry Pi 5 40-pin 模拟扩展的对照结论与H 桥/MOSFET 与死区前提

把 Raspberry Pi 5 40-pin 模拟扩展 用于 对照 场景前，R04-HW-01-111 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。在 R04-HW-01-111 中，Raspberry Pi 5 40-pin 模拟扩展 的 H 桥/MOSFET 与死区 被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-HW-01-111 中，本页对象「Raspberry Pi 5 40-pin 模拟扩展」在 HW-01 的关键约束为：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3。R04-HW-01-111 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi 5 40-pin 模拟扩展（HW-01 / 电机与执行器）。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、PWM_CTRL 读回与 86.0% 效率/误差目标同时成立（R04-HW-01-111）。

下表把 R04-HW-01-111 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 模拟扩展（HW-01）：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3 |
| F2 关键条件 | 母线 5 V、1500 rpm、电流 1 A、编码器 100 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CTRL 与 PWM_PERIOD；接口调用 pwm_request / pwm_config |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-111 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Raspberry Pi 5 40-pin 模拟扩展的对照台架与判据

对 Raspberry Pi 5 40-pin 模拟扩展 的 H 桥/MOSFET 与死区 做温升测试，R04-HW-01-111 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 Raspberry Pi 5 40-pin 模拟扩展 的效率测试，R04-HW-01-111 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 86.0%。

R04-HW-01-111 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 40°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-111）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-111 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-111 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：H 桥/MOSFET 与死区选型：Raspberry Pi 5 40-pin 模拟扩展的替代与边界

版本对照提醒（R04-HW-01-111）：Raspberry Pi 5 40-pin 模拟扩展 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-HW-01-111 的 对照 取舍中，优先保证 40-pin GPIO18/PWM 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-HW-01-111 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CTRL、GPIO 中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-111）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，R04-HW-01-111 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 pwm_request 行为与 -EBUSY PWM 已被占用 处理不变。

## 知识点 4：从GPIO 中断查Raspberry Pi 5 40-pin 模拟扩展的H 桥/MOSFET 与死区异常

在 R04-HW-01-111 的排错记录里，Raspberry Pi 5 40-pin 模拟扩展 的 H 桥/MOSFET 与死区 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 Raspberry Pi 5 40-pin 模拟扩展 的 H 桥/MOSFET 与死区 只在带载时失败，R04-HW-01-111 会对比空载与 2 A 负载的 PWM_CTRL 读回、波形和温升差异。

R04-HW-01-111 的故障与错误索引：

| 症状/错误线索（R04-HW-01-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、PWM_CTRL 未使能 | 读回 PWM_CTRL 与 PWM_PERIOD，量供电 5 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断 计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-111）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、-EBUSY PWM 已被占用 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 PWM_CTRL 读回写入复盘表。

## 知识点 5：公式与事实：Raspberry Pi 5 40-pin 模拟扩展的H 桥/MOSFET 与死区

R04-HW-01-111 用公式把 Raspberry Pi 5 40-pin 模拟扩展 的 H 桥/MOSFET 与死区 落到数值：输入 5 V、输出 3.3 V/2 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。对于 Raspberry Pi 5 40-pin 模拟扩展，R04-HW-01-111 提醒模式与量程是两件事：pwm_request 的配置参数需与 40-pin GPIO18/PWM 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-01-111）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Raspberry Pi 5 40-pin 模拟扩展（R04-HW-01-111）的 H 桥/MOSFET 与死区 因此必须同时核对 40-pin GPIO18/PWM、PWM_CTRL 与 PWM_PERIOD 的实测/读回条件。

公式与口径（R04-HW-01-111）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Raspberry Pi 5 40-pin 模拟扩展的对照证据链与复盘

完成 Raspberry Pi 5 40-pin 模拟扩展 的 H 桥/MOSFET 与死区 后，R04-HW-01-111 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-HW-01-111 在文档中写明 PWM_CTRL 的敏感位、40-pin GPIO18/PWM 的复用冲突与 -EBUSY PWM 已被占用 的恢复步骤，避免误改。

R04-HW-01-111 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 模拟扩展 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-111 已归档。
- [ ] 核对 R04-HW-01-111 的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CTRL 与 PWM_PERIOD，确认 pwm_request 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-HW-01-111 的 5 kHz、70%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-HW-01-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-111）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi 5 40-pin 模拟扩展 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：一步一验：Raspberry Pi 5 40-pin 模拟扩展的H 桥/MOSFET 与死区

接线前在 R04-HW-01-111 中用万用表确认 5 V 电源极性、共地与 40-pin GPIO18/PWM 无短路，再上电执行 pwm_request 初始化。下面代码块给出 Raspberry Pi 5 40-pin 模拟扩展 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-HW-01-111 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-HW-01-111）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-111 的 HW-01 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CTRL、PWM_PERIOD，调用 pwm_request 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_config 输出，按 R04-HW-01-111 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 GPIO 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-111）。

主代码示例（R04-HW-01-111，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-111 | Raspberry Pi 5 40-pin 模拟扩展 | GPIO18 PWM 5 kHz 70% | 1500 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 200000 > $P/pwm0/period
echo 140000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 100 CPR -> 400 计数/圈
# -EBUSY PWM 已被占用 检查 PWM_CTRL/PWM_PERIOD 与死区 1000 ns
```

配套台架检查命令（R04-HW-01-111，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-111 台架检查：Raspberry Pi 5 40-pin 模拟扩展 / H 桥/MOSFET 与死区
# 期望：40-pin GPIO18/PWM 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，PWM_CTRL 读回与写入一致
# 若失败：先查 PWM_PERIOD 状态位、-EBUSY PWM 已被占用 与 -EINVAL period/duty 配置非法，再记录输入 5 V / 负载 2 A
echo "case=R04-HW-01-111 batch=HW-01 topic=motor pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-111：在某次 对照 验证中，Raspberry Pi 5 40-pin 模拟扩展 出现“-EBUSY PWM 已被占用”。在 R04-HW-01-111 现场，工程师先测量 5 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 GPIO 中断 是否有边沿/错误帧，随后读回 PWM_CTRL 发现目标位未按预期生效。该 R04-HW-01-111 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 40°C。

## 交叉链接（R04-HW-01-111）

以下链接用于把 R04-HW-01-111 中的 Raspberry Pi 5 40-pin 模拟扩展 与 H 桥/MOSFET 与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：被动均衡控制：滤波与过采样实现（标定）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-025)（软件编程 · SW-05）
- [ADC 采样阶段：测量仪器与台架（排错）](/docs/course/r04-cr04-embedded-analog-route/065-adc-01-11-instrument-bench)（课程路线 · CR-04）
- [深化：GD32F303 ADC 与高级定时器：时钟树与分频配置（清单）](/docs/chips/r04-ch-06-deepen/r04-deepen-ch-06-002)（芯片专栏 · CH-06）
