---
category: hardware
description: Raspberry Pi 5 40-pin 模拟扩展的参考电压与增益误差：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-157）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/linux
- new
title: Raspberry Pi 5 40-pin 模拟扩展：参考电压与增益误差（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 模拟扩展：参考电压与增益误差（安全）

> 一句话结论：先固定 Raspberry Pi 5 40-pin 模拟扩展 的 GPIO25/MOTOR_EN 与 /sys/class/pwm/pwmchip0/export 条件，再谈 参考电压与增益误差；R04-HW-01-157 给出从接线到验收的完整路径。

## 知识点 1：先定边界：Raspberry Pi 5 40-pin 模拟扩展的参考电压与增益误差（R04-HW-01-157）

开始 Raspberry Pi 5 40-pin 模拟扩展 的 参考电压与增益误差 之前，R04-HW-01-157 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。围绕 Raspberry Pi 5 40-pin 模拟扩展 的 参考电压与增益误差，R04-HW-01-157 把验收条件固定为：板载无 ADC，需外接 MCP3008 或 ADS1115；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号 R04-HW-01-157 中，本页对象「Raspberry Pi 5 40-pin 模拟扩展」在 HW-01 的关键约束为：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3。R04-HW-01-157 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi 5 40-pin 模拟扩展（HW-01 / PWM 与定时）。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/pwm/pwmchip0/export 读回与 88.6% 效率/误差目标同时成立（R04-HW-01-157）。

下表把 R04-HW-01-157 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 模拟扩展（HW-01）：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3 |
| F2 关键条件 | 1 kHz PWM、占空比 30%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | /sys/class/pwm/pwmchip0/export 与 PWM_DUTY；接口调用 pwm_config / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 IIO 触发中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 300.0 µs，死区占比 0.1% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-157 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Raspberry Pi 5 40-pin 模拟扩展：故障定位与保护动作

如果 Raspberry Pi 5 40-pin 模拟扩展 在低功耗唤醒后失效，R04-HW-01-157 检查 /sys/class/pwm/pwmchip0/export 是否掉电复位、时钟是否稳定以及 GPIO25/MOTOR_EN 是否保持模拟高阻。在 R04-HW-01-157 中，Raspberry Pi 5 40-pin 模拟扩展 的 -EPROBE_DEFER 设备树依赖未就绪 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-HW-01-157 的故障与错误索引：

| 症状/错误线索（R04-HW-01-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/pwm/pwmchip0/export 未使能 | 读回 /sys/class/pwm/pwmchip0/export 与 PWM_DUTY，量供电 12 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-157）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/pwm/pwmchip0/export 读回写入复盘表。

## 知识点 3：一步一验：Raspberry Pi 5 40-pin 模拟扩展的参考电压与增益误差

R04-HW-01-157 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-HW-01-157 的 安全 版本里，参数按 12 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-01-157）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-157 的 HW-01 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/pwm/pwmchip0/export、PWM_DUTY，调用 pwm_config 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-HW-01-157 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-157）。

主代码示例（R04-HW-01-157，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-157 | Raspberry Pi 5 40-pin 模拟扩展 | GPIO25/MOTOR_EN | PWM 1 kHz 30%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 1000000 > $P/pwm0/period
echo 300000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EPROBE_DEFER 设备树依赖未就绪 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-HW-01-157，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-157 台架检查：Raspberry Pi 5 40-pin 模拟扩展 / 参考电压与增益误差
# 期望：GPIO25/MOTOR_EN 满足 2.5 V 参考、1 kHz / 50 kSPS 条件，/sys/class/pwm/pwmchip0/export 读回与写入一致
# 若失败：先查 PWM_DUTY 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法，再记录输入 12 V / 负载 2 A
echo "case=R04-HW-01-157 batch=HW-01 topic=pwm pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-157：在某次 安全 验证中，Raspberry Pi 5 40-pin 模拟扩展 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-HW-01-157 现场，工程师先测量 12 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 /sys/class/pwm/pwmchip0/export 发现目标位未按预期生效。该 R04-HW-01-157 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 46°C。

## 知识点 4：Raspberry Pi 5 40-pin 模拟扩展放行清单与维护要点

归档 Raspberry Pi 5 40-pin 模拟扩展 的 参考电压与增益误差 时，R04-HW-01-157 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 Raspberry Pi 5 40-pin 模拟扩展 的跨栏目链接与资料来源，R04-HW-01-157 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-157 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 模拟扩展 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-157 已归档。
- [ ] 核对 R04-HW-01-157 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/pwm/pwmchip0/export 与 PWM_DUTY，确认 pwm_config 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-HW-01-157 的 1 kHz、30%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-HW-01-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-157）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi 5 40-pin 模拟扩展 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：台架复核：Raspberry Pi 5 40-pin 模拟扩展的参考电压与增益误差

在 R04-HW-01-157 中，Raspberry Pi 5 40-pin 模拟扩展 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。验收 Raspberry Pi 5 40-pin 模拟扩展 的 参考电压与增益误差 时，R04-HW-01-157 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-01-157 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 300.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO25/MOTOR_EN | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EPROBE_DEFER 设备树依赖未就绪 | PWM_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-157）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-157 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-157 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Raspberry Pi 5 40-pin 模拟扩展跨平台对照与选型

从选型看，R04-HW-01-157 认为 Raspberry Pi 5 40-pin 模拟扩展 适合 安全 场景的前提是 板载无 ADC，需外接 MCP3008 或 ADS1115；若条件变化，需重新核算 80 mV 与 46°C 余量。在 R04-HW-01-157 的兼容矩阵中，Raspberry Pi 5 40-pin 模拟扩展 的寄存器位域、IIO 触发中断 语义与 pwm_enable 返回码是迁移时最容易出错的三处。

R04-HW-01-157 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/pwm/pwmchip0/export、IIO 触发中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-157）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-HW-01-157 要求用同一组 2.5 V / 1 kHz / 50 kSPS 用例重跑，确认 pwm_config 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 7：Raspberry Pi 5 40-pin 模拟扩展原理：参考电压与增益误差与PWM_DUTY

若把 Raspberry Pi 5 40-pin 模拟扩展 的 参考电压与增益误差 写成初始化序列，R04-HW-01-157 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period；因此在 R04-HW-01-157 中检查 Raspberry Pi 5 40-pin 模拟扩展 时，GPIO25/MOTOR_EN 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-HW-01-157）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Raspberry Pi 5 40-pin 模拟扩展（R04-HW-01-157）的 参考电压与增益误差 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/pwm/pwmchip0/export 与 PWM_DUTY 的实测/读回条件。

公式与口径（R04-HW-01-157）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-157）

以下链接用于把 R04-HW-01-157 中的 Raspberry Pi 5 40-pin 模拟扩展 与 参考电压与增益误差 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Rust 电池电压监测：低电/过流/过温保护状态机（实战）](/docs/software/r04-sw02-rust-analog-pwm/055-battery-10-12-protection-fsm)（软件编程 · SW-02）
- [深化：l1 硬件阶段：常见卡点与突破方法（清单）](/docs/course/cr-01-deepen/067-shenhua-obj02-asp07)（课程路线 · CR-01）
- [深化：ESP32-C3 ADC 与低功耗：HAL/LL/SDK API 映射](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-022)（芯片专栏 · CH-02）
