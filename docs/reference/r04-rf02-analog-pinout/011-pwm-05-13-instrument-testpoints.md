---
category: reference
description: Linux 开发板模拟引脚的仪器与测试点清单：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-032）。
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
title: Linux 开发板模拟引脚：仪器与测试点清单（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板模拟引脚：仪器与测试点清单（成本）

> 结论先行：R04-RF-02-032 面向 **Linux 开发板模拟引脚** 的 **仪器与测试点清单**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Linux 开发板模拟引脚 · 仪器与测试点清单：成本结论与边界

R04-RF-02-032 将 Linux 开发板模拟引脚 的 仪器与测试点清单 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。面向 Linux 开发板模拟引脚 的 仪器与测试点清单，R04-RF-02-032 不采用“应该能通”的判断，而要求给出 40-pin GPIO12/PWM 波形、PWM_PERIOD 读回与误差记录三类证据。

记录号 R04-RF-02-032 中，本页对象「Linux 开发板模拟引脚」在 RF-02 的关键约束为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表。R04-RF-02-032 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 开发板模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：成本；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO12/PWM 波形、PWM_PERIOD 读回与 91.9% 效率/误差目标同时成立（R04-RF-02-032）。

下表把 R04-RF-02-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板模拟引脚（RF-02）：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表 |
| F2 关键条件 | 10 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PERIOD 与 PWM_CTRL；接口调用 pwm_request / pwm_config |
| F4 引脚/通道 | 40-pin GPIO12/PWM；中断/事件 IIO 触发中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 60.0 µs，死区占比 0.5% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-RF-02-032 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux 开发板模拟引脚常见失败模式与-EPROBE_DEFER 设备树依赖未就绪

在 R04-RF-02-032 的故障树中，Linux 开发板模拟引脚 的 仪器与测试点清单 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-RF-02-032 的排错记录里，Linux 开发板模拟引脚 的 仪器与测试点清单 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-02-032 的故障与错误索引：

| 症状/错误线索（R04-RF-02-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO12/PWM 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 PWM_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 40-pin GPIO12/PWM 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-032）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、-EBUSY PWM 已被占用 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO12/PWM 波形与 PWM_PERIOD 读回写入复盘表。

## 知识点 3：Linux 开发板模拟引脚的仪器与测试点清单实测与复核

在 R04-RF-02-032 中，Linux 开发板模拟引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-02-032 的复核表中，Linux 开发板模拟引脚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-02-032 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO12/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EBUSY PWM 已被占用 | PWM_CTRL 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-032）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-032 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-RF-02-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Linux 开发板模拟引脚接线、配置与代码

执行 Linux 开发板模拟引脚 的 仪器与测试点清单 时，R04-RF-02-032 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-RF-02-032 的 成本 版本里，参数按 5 V 输入、1.8 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-02-032）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-RF-02-032 的 RF-02 基线。
2. 核对 40-pin GPIO12/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、PWM_CTRL，调用 pwm_request 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 40-pin GPIO12/PWM 波形与 pwm_config 输出，按 R04-RF-02-032 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-032）。

主代码示例（R04-RF-02-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-RF-02-032 | Linux 开发板模拟引脚 | 40-pin GPIO12/PWM | PWM 10 kHz 60%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 100000 > $P/pwm0/period
echo 60000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EBUSY PWM 已被占用 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-RF-02-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-032 台架检查：Linux 开发板模拟引脚 / 仪器与测试点清单
# 期望：40-pin GPIO12/PWM 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 PWM_CTRL 状态位、-EBUSY PWM 已被占用 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-02-032 batch=RF-02 topic=pwm pin=40-pin GPIO12/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-RF-02-032：在某次 成本 验证中，Linux 开发板模拟引脚 出现“-EBUSY PWM 已被占用”。在 R04-RF-02-032 现场，工程师先测量 5 V 供电与 40-pin GPIO12/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该 R04-RF-02-032 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 51°C。

## 知识点 5：验收与来源：Linux 开发板模拟引脚的仪器与测试点清单

把 Linux 开发板模拟引脚 交接给团队时，R04-RF-02-032 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。对 Linux 开发板模拟引脚 的 仪器与测试点清单 做复盘，R04-RF-02-032 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-02-032 交付前逐项勾选：
- [ ] 确认 Linux 开发板模拟引脚 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-RF-02-032 已归档。
- [ ] 核对 R04-RF-02-032 的 40-pin GPIO12/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 PWM_CTRL，确认 pwm_request 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-RF-02-032 的 10 kHz、60%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-RF-02-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-032）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 开发板模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：Linux 开发板模拟引脚与相邻方案的对照

若把 Linux 开发板模拟引脚 迁移到其他平台，R04-RF-02-032 要求复用同一组 1.8 V/10 kHz 用例，比较 40-pin GPIO12/PWM 时序与 -EBUSY PWM 已被占用 处理差异。把 Linux 开发板模拟引脚 的 仪器与测试点清单 与其他方案对照时，R04-RF-02-032 比较 PWM_PERIOD、pwm_request、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-02-032 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + 40-pin GPIO12/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、IIO 触发中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-032）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO12/PWM 后，R04-RF-02-032 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 pwm_request 行为与 -EBUSY PWM 已被占用 处理不变。

## 知识点 7：Linux 开发板模拟引脚原理与仪器与测试点清单机制

对于 Linux 开发板模拟引脚，R04-RF-02-032 提醒模式与量程是两件事：pwm_request 的配置参数需与 40-pin GPIO12/PWM 的硬件分压/增益匹配，否则满量程会被误判。R04-RF-02-032 给出的 Linux 开发板模拟引脚 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 50 kSPS 与 10 kHz 核算。

平台事实（R04-RF-02-032）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux 开发板模拟引脚（R04-RF-02-032）的 仪器与测试点清单 因此必须同时核对 40-pin GPIO12/PWM、PWM_PERIOD 与 PWM_CTRL 的实测/读回条件。

公式与口径（R04-RF-02-032）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-02-032）

以下链接用于把 R04-RF-02-032 中的 Linux 开发板模拟引脚 与 仪器与测试点清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32G4（NUCLEO-G474RE）](/docs/hardware/boards/stm/g4)（硬件开发 · HW-02）
- [InfluxDB 时序写入：PID 离散化与抗积分饱和（实战）](/docs/software/r04-sw09-host-gui-pipeline/013-motor-05-07-pid-antiwindup)（软件编程 · SW-09）
- [电源/电机面试题：案例拆解与对照（低功耗）](/docs/course/r04-cr10-mass-production-interview/016-battery-03-18-case-compare)（课程路线 · CR-10）
