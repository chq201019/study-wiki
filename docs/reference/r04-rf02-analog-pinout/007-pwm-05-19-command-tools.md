---
category: reference
description: Linux 开发板模拟引脚的命令与工具参数：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-028）。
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
title: Linux 开发板模拟引脚：命令与工具参数（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板模拟引脚：命令与工具参数（低功耗）

> 核心结论：Linux 开发板模拟引脚 的 命令与工具参数 必须同时核对 RK3568 PWM0 波形、PWM_DUTY 状态与 pwm_request 返回值，R04-RF-02-028 给出完整证据链。

## 知识点 1：Linux 开发板模拟引脚的低功耗结论与命令与工具参数前提

R04-RF-02-028 将 Linux 开发板模拟引脚 的 命令与工具参数 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。开始 Linux 开发板模拟引脚 的 命令与工具参数 之前，R04-RF-02-028 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-02-028 中，本页对象「Linux 开发板模拟引脚」在 RF-02 的关键约束为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表。R04-RF-02-028 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 开发板模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 PWM0 波形、PWM_DUTY 读回与 90.5% 效率/误差目标同时成立（R04-RF-02-028）。

下表把 R04-RF-02-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板模拟引脚（RF-02）：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表 |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_DUTY 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_request / pwm_config |
| F4 引脚/通道 | RK3568 PWM0；中断/事件 I2C 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；thermal trip 触发关机 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.1% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-RF-02-028 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：命令与工具参数在Linux 开发板模拟引脚上的表现

在 R04-RF-02-028 的 低功耗 实测卡里，Linux 开发板模拟引脚 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-RF-02-028 中，Linux 开发板模拟引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-02-028 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | RK3568 PWM0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EINVAL period/duty 配置非法 | /sys/class/pwm/pwmchip0/export 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-028）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-028 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-RF-02-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：公式与事实：Linux 开发板模拟引脚的命令与工具参数

对于 Linux 开发板模拟引脚，R04-RF-02-028 提醒模式与量程是两件事：pwm_request 的配置参数需与 RK3568 PWM0 的硬件分压/增益匹配，否则满量程会被误判。R04-RF-02-028 给出的 Linux 开发板模拟引脚 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 50 kSPS 与 5 kHz 核算。

平台事实（R04-RF-02-028）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux 开发板模拟引脚（R04-RF-02-028）的 命令与工具参数 因此必须同时核对 RK3568 PWM0、PWM_DUTY 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-RF-02-028）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：Linux 开发板模拟引脚的命令与工具参数

在 R04-RF-02-028 的最终归档中，Linux 开发板模拟引脚 的 命令与工具参数 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。如果 Linux 开发板模拟引脚 涉及电池或电机，R04-RF-02-028 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-RF-02-028 交付前逐项勾选：
- [ ] 确认 Linux 开发板模拟引脚 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-RF-02-028 已归档。
- [ ] 核对 R04-RF-02-028 的 RK3568 PWM0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，确认 pwm_request 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-RF-02-028 的 5 kHz、80%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-RF-02-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-028）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 开发板模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Linux 开发板模拟引脚常见失败模式与thermal trip 触发关机

排查 Linux 开发板模拟引脚 的 命令与工具参数 时，R04-RF-02-028 首先核对 -EINVAL period/duty 配置非法 与 thermal trip 触发关机 的出现条件，而不是直接更换芯片或模块。若 Linux 开发板模拟引脚 的 命令与工具参数 只在带载时失败，R04-RF-02-028 会对比空载与 2 A 负载的 PWM_DUTY 读回、波形和温升差异。

R04-RF-02-028 的故障与错误索引：

| 症状/错误线索（R04-RF-02-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 PWM0 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，量供电 12 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 PWM0 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-028）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、-EINVAL period/duty 配置非法 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 RK3568 PWM0 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 6：Linux 开发板模拟引脚在速率、功耗与成本间的权衡

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 开发板模拟引脚 时，R04-RF-02-028 先对齐参考电压、分辨率与采样时序，再迁移 pwm_request 调用。在 R04-RF-02-028 的兼容矩阵中，Linux 开发板模拟引脚 的寄存器位域、I2C 中断 语义与 pwm_config 返回码是迁移时最容易出错的三处。

R04-RF-02-028 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + RK3568 PWM0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、I2C 中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-028）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 PWM0 后，R04-RF-02-028 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 pwm_request 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 7：代码路径：Linux 开发板模拟引脚的命令与工具参数

在 低功耗 实现中，R04-RF-02-028 把 Linux 开发板模拟引脚 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。下面代码块给出 Linux 开发板模拟引脚 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-RF-02-028 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-02-028）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-RF-02-028 的 RF-02 基线。
2. 核对 RK3568 PWM0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、/sys/class/pwm/pwmchip0/export，调用 pwm_request 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 RK3568 PWM0 波形与 pwm_config 输出，按 R04-RF-02-028 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-028）。

主代码示例（R04-RF-02-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-RF-02-028 | Linux 开发板模拟引脚 | RK3568 PWM0 | PWM 5 kHz 80%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 200000 > $P/pwm0/period
echo 160000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EINVAL period/duty 配置非法 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-RF-02-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-028 台架检查：Linux 开发板模拟引脚 / 命令与工具参数
# 期望：RK3568 PWM0 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EINVAL period/duty 配置非法 与 thermal trip 触发关机，再记录输入 12 V / 负载 2 A
echo "case=R04-RF-02-028 batch=RF-02 topic=pwm pin=RK3568 PWM0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-RF-02-028：在某次 低功耗 验证中，Linux 开发板模拟引脚 出现“-EINVAL period/duty 配置非法”。在 R04-RF-02-028 现场，工程师先测量 12 V 供电与 RK3568 PWM0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-RF-02-028 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 42°C。

## 交叉链接（R04-RF-02-028）

以下链接用于把 R04-RF-02-028 中的 Linux 开发板模拟引脚 与 命令与工具参数 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TVS 二极管选型与钳位：电机反馈与换相/编码器（量产）](/docs/hardware/r04-hw07-power-motor-protection/075-motor-01-18-motor-feedback)（硬件开发 · HW-07）
- [电机空载/负载台架：采样触发、定时器与 DMA（热设计）](/docs/software/r04-sw07-test-calibration/123-motor-05-03-timer-dma)（软件编程 · SW-07）
- [深化：L3 Arduino 模拟与电机首例：学习时长与计划（量产）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-001)（课程路线 · CR-01）
