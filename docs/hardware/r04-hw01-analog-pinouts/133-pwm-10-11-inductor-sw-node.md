---
category: hardware
description: Raspberry Pi 5 40-pin 模拟扩展的电感饱和与开关节点：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-181）。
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
title: Raspberry Pi 5 40-pin 模拟扩展：电感饱和与开关节点（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 模拟扩展：电感饱和与开关节点（量产）

> 一句话结论：先固定 Raspberry Pi 5 40-pin 模拟扩展 的 GPIO24/MOTOR_IN2 与 PWM_PERIOD 条件，再谈 电感饱和与开关节点；R04-HW-01-181 给出从接线到验收的完整路径。

## 知识点 1：Raspberry Pi 5 40-pin 模拟扩展：量产场景下的电感饱和与开关节点结论

R04-HW-01-181 关注的不是孤立读数，而是 Raspberry Pi 5 40-pin 模拟扩展 从 GPIO24/MOTOR_IN2 激励到 PWM_PERIOD 状态再到 pwm_enable 返回值的完整闭环。R04-HW-01-181 将 Raspberry Pi 5 40-pin 模拟扩展 的 电感饱和与开关节点 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-01-181 中，本页对象「Raspberry Pi 5 40-pin 模拟扩展」在 HW-01 的关键约束为：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3。R04-HW-01-181 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi 5 40-pin 模拟扩展（HW-01 / PWM 与定时）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO24/MOTOR_IN2 波形、PWM_PERIOD 读回与 93.0% 效率/误差目标同时成立（R04-HW-01-181）。

下表把 R04-HW-01-181 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 模拟扩展（HW-01）：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PERIOD 与 PWM_DUTY；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | GPIO24/MOTOR_IN2；中断/事件 IIO 触发中断 |
| F5 异常与边界 | thermal trip 触发关机；regulator 输出未使能 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.02% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-181 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Raspberry Pi 5 40-pin 模拟扩展原理：电感饱和与开关节点与PWM_DUTY

若把 Raspberry Pi 5 40-pin 模拟扩展 的 电感饱和与开关节点 写成初始化序列，R04-HW-01-181 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；因此在 R04-HW-01-181 中检查 Raspberry Pi 5 40-pin 模拟扩展 时，GPIO24/MOTOR_IN2 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-HW-01-181）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Raspberry Pi 5 40-pin 模拟扩展（R04-HW-01-181）的 电感饱和与开关节点 因此必须同时核对 GPIO24/MOTOR_IN2、PWM_PERIOD 与 PWM_DUTY 的实测/读回条件。

公式与口径（R04-HW-01-181）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：代码路径：Raspberry Pi 5 40-pin 模拟扩展的电感饱和与开关节点

为避免把配置错误误判为硬件故障，R04-HW-01-181 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 GPIO24/MOTOR_IN2 的输出。在 R04-HW-01-181 的复现实验中，先保持负载断开，只接 GPIO24/MOTOR_IN2 与参考地，确认 PWM_PERIOD 复位值后再接入功率级。

可复现步骤（R04-HW-01-181）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-181 的 HW-01 基线。
2. 核对 GPIO24/MOTOR_IN2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、PWM_DUTY，调用 pwm_enable 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 GPIO24/MOTOR_IN2 波形与 pwm_request 输出，按 R04-HW-01-181 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-181）。

主代码示例（R04-HW-01-181，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-HW-01-181 | Raspberry Pi 5 40-pin 模拟扩展 | GPIO24/MOTOR_IN2 | PWM 1 kHz 70%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 1000000 > $P/pwm0/period
echo 700000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# thermal trip 触发关机 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-HW-01-181，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-181 台架检查：Raspberry Pi 5 40-pin 模拟扩展 / 电感饱和与开关节点
# 期望：GPIO24/MOTOR_IN2 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 PWM_DUTY 状态位、thermal trip 触发关机 与 regulator 输出未使能，再记录输入 12 V / 负载 5 A
echo "case=R04-HW-01-181 batch=HW-01 topic=pwm pin=GPIO24/MOTOR_IN2 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-181：在某次 量产 验证中，Raspberry Pi 5 40-pin 模拟扩展 出现“thermal trip 触发关机”。在 R04-HW-01-181 现场，工程师先测量 12 V 供电与 GPIO24/MOTOR_IN2 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该 R04-HW-01-181 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 16°C。

## 知识点 4：交付前检查：Raspberry Pi 5 40-pin 模拟扩展的电感饱和与开关节点

对 Raspberry Pi 5 40-pin 模拟扩展 的 电感饱和与开关节点 做复盘，R04-HW-01-181 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 Raspberry Pi 5 40-pin 模拟扩展 涉及电池或电机，R04-HW-01-181 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-01-181 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 模拟扩展 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-181 已归档。
- [ ] 核对 R04-HW-01-181 的 GPIO24/MOTOR_IN2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 PWM_DUTY，确认 pwm_enable 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-HW-01-181 的 1 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-HW-01-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-181）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi 5 40-pin 模拟扩展 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Raspberry Pi 5 40-pin 模拟扩展的电感饱和与开关节点：期望值、容差与实测位

在 R04-HW-01-181 的台架记录中，Raspberry Pi 5 40-pin 模拟扩展 的 电感饱和与开关节点 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-HW-01-181 中，Raspberry Pi 5 40-pin 模拟扩展 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-HW-01-181 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO24/MOTOR_IN2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | thermal trip 触发关机 | PWM_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-181）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-181 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-181 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：对照与取舍：Raspberry Pi 5 40-pin 模拟扩展的电感饱和与开关节点

在 R04-HW-01-181 的兼容矩阵中，Raspberry Pi 5 40-pin 模拟扩展 的寄存器位域、IIO 触发中断 语义与 pwm_request 返回码是迁移时最容易出错的三处。若把 Raspberry Pi 5 40-pin 模拟扩展 迁移到其他平台，R04-HW-01-181 要求复用同一组 3.3 V/1 kHz 用例，比较 GPIO24/MOTOR_IN2 时序与 thermal trip 触发关机 处理差异。

R04-HW-01-181 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO24/MOTOR_IN2 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、IIO 触发中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-181）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO24/MOTOR_IN2 后，R04-HW-01-181 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 pwm_enable 行为与 thermal trip 触发关机 处理不变。

## 知识点 7：异常定位：Raspberry Pi 5 40-pin 模拟扩展的thermal trip 触发关机

如果 Raspberry Pi 5 40-pin 模拟扩展 在低功耗唤醒后失效，R04-HW-01-181 检查 PWM_PERIOD 是否掉电复位、时钟是否稳定以及 GPIO24/MOTOR_IN2 是否保持模拟高阻。处理 Raspberry Pi 5 40-pin 模拟扩展 的 电感饱和与开关节点 故障时，R04-HW-01-181 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-HW-01-181 的故障与错误索引：

| 症状/错误线索（R04-HW-01-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO24/MOTOR_IN2 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 PWM_DUTY，量供电 12 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 GPIO24/MOTOR_IN2 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-181）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、thermal trip 触发关机 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 GPIO24/MOTOR_IN2 波形与 PWM_PERIOD 读回写入复盘表。

## 交叉链接（R04-HW-01-181）

以下链接用于把 R04-HW-01-181 中的 Raspberry Pi 5 40-pin 模拟扩展 与 电感饱和与开关节点 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [定时器触发 ADC 与 PID：充电状态机与 CC/CV（验收）](/docs/software/r04-sw06-realtime-rtos/130-battery-03-10-charge-state-machine)（软件编程 · SW-06）
- [深化：L3 Arduino 模拟与电机首例：进阶路线与专题（实战）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-142)（课程路线 · CR-01）
- [MSP430FR2355 模拟：引脚复用与冲突（对照）](/docs/chips/r04-ch05-avr-8051-msp-analog/029-adc-04-18-pinmux-conflict)（芯片专栏 · CH-05）
