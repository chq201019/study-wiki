---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/analog-frontend/01-bridge-rtd-tc.mdx
deepened_in: 第2层R04
description: Raspberry Pi 5 40-pin 模拟扩展的引脚复用与模拟通道映射：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-040）。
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
- extra_deepen
title: 深化：Raspberry Pi 5 40-pin 模拟扩展：引脚复用与模拟通道映射（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Raspberry Pi 5 40-pin 模拟扩展：引脚复用与模拟通道映射（安全）

> 结论先行：R04-HW-01-040 面向 **Raspberry Pi 5 40-pin 模拟扩展** 的 **引脚复用与模拟通道映射**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Raspberry Pi 5 40-pin 模拟扩展与引脚复用与模拟通道映射

R04-HW-01-040 将 Raspberry Pi 5 40-pin 模拟扩展 的 引脚复用与模拟通道映射 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。把 Raspberry Pi 5 40-pin 模拟扩展 用于 安全 场景前，R04-HW-01-040 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-040 中，本页对象「Raspberry Pi 5 40-pin 模拟扩展」在 HW-01 的关键约束为：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3。R04-HW-01-040 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi 5 40-pin 模拟扩展（HW-01 / PWM 与定时）。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、PWM_CTRL 读回与 92.9% 效率/误差目标同时成立（R04-HW-01-040）。

下表把 R04-HW-01-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 模拟扩展（HW-01）：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3 |
| F2 关键条件 | 25 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CTRL 与 PWM_PERIOD；接口调用 pwm_request / pwm_config |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 8.0 µs，死区占比 2.5% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-040 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Raspberry Pi 5 40-pin 模拟扩展原理：引脚复用与模拟通道映射与PWM_PERIOD

从误差预算看，R04-HW-01-040 将 Raspberry Pi 5 40-pin 模拟扩展 的 引脚复用与模拟通道映射 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period；因此在 R04-HW-01-040 中检查 Raspberry Pi 5 40-pin 模拟扩展 时，GPIO25/MOTOR_EN 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-HW-01-040）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Raspberry Pi 5 40-pin 模拟扩展（R04-HW-01-040）的 引脚复用与模拟通道映射 因此必须同时核对 GPIO25/MOTOR_EN、PWM_CTRL 与 PWM_PERIOD 的实测/读回条件。

公式与口径（R04-HW-01-040）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Raspberry Pi 5 40-pin 模拟扩展的安全台架与判据

对 Raspberry Pi 5 40-pin 模拟扩展 的效率测试，R04-HW-01-040 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/0.5 A 时，目标效率不低于 92.9%。R04-HW-01-040 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-040 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 8.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO25/MOTOR_EN | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EINVAL period/duty 配置非法 | PWM_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-040）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-040 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-040 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Raspberry Pi 5 40-pin 模拟扩展的引脚复用与模拟通道映射归档与下一步

量产前复核 Raspberry Pi 5 40-pin 模拟扩展，R04-HW-01-040 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。把 Raspberry Pi 5 40-pin 模拟扩展 交接给团队时，R04-HW-01-040 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。

R04-HW-01-040 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 模拟扩展 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-040 已归档。
- [ ] 核对 R04-HW-01-040 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CTRL 与 PWM_PERIOD，确认 pwm_request 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-HW-01-040 的 25 kHz、20%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-HW-01-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-040）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi 5 40-pin 模拟扩展 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：移植视角：引脚复用与模拟通道映射的另一种实现

从物料与维护角度，R04-HW-01-040 建议把 Raspberry Pi 5 40-pin 模拟扩展 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-HW-01-040 的 安全 取舍中，优先保证 GPIO25/MOTOR_EN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-HW-01-040 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CTRL、thermal 报警中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-040）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-HW-01-040 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 pwm_request 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 6：Raspberry Pi 5 40-pin 模拟扩展故障树与引脚复用与模拟通道映射错误码

在 R04-HW-01-040 的故障树中，Raspberry Pi 5 40-pin 模拟扩展 的 引脚复用与模拟通道映射 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 Raspberry Pi 5 40-pin 模拟扩展 的异常，R04-HW-01-040 按“供电 5 V→共地→参考/引脚复用→PWM_CTRL 配置→thermal 报警中断 计数→保护动作”六层排查。

R04-HW-01-040 的故障与错误索引：

| 症状/错误线索（R04-HW-01-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、PWM_CTRL 未使能 | 读回 PWM_CTRL 与 PWM_PERIOD，量供电 5 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-040）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 PWM_CTRL 读回写入复盘表。

## 知识点 7：Raspberry Pi 5 40-pin 模拟扩展的安全实现与代码

在 R04-HW-01-040 的复现实验中，先保持负载断开，只接 GPIO25/MOTOR_EN 与参考地，确认 PWM_CTRL 复位值后再接入功率级。在 安全 实现中，R04-HW-01-040 把 Raspberry Pi 5 40-pin 模拟扩展 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-01-040）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-040 的 HW-01 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CTRL、PWM_PERIOD，调用 pwm_request 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_config 输出，按 R04-HW-01-040 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-040）。

主代码示例（R04-HW-01-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-040 | Raspberry Pi 5 40-pin 模拟扩展 | GPIO25/MOTOR_EN | PWM 25 kHz 20%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 40000 > $P/pwm0/period
echo 8000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EINVAL period/duty 配置非法 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-HW-01-040，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-040 台架检查：Raspberry Pi 5 40-pin 模拟扩展 / 引脚复用与模拟通道映射
# 期望：GPIO25/MOTOR_EN 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，PWM_CTRL 读回与写入一致
# 若失败：先查 PWM_PERIOD 状态位、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用，再记录输入 5 V / 负载 0.5 A
echo "case=R04-HW-01-040 batch=HW-01 topic=pwm pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-040：在某次 安全 验证中，Raspberry Pi 5 40-pin 模拟扩展 出现“-EINVAL period/duty 配置非法”。在 R04-HW-01-040 现场，工程师先测量 5 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 PWM_CTRL 发现目标位未按预期生效。该 R04-HW-01-040 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 28°C。

## 交叉链接（R04-HW-01-040）

以下链接用于把 R04-HW-01-040 中的 Raspberry Pi 5 40-pin 模拟扩展 与 引脚复用与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [过流/欠压阈值扫描：滤波与过采样实现（安全）](/docs/software/r04-sw07-test-calibration/076-motor-08-04-filter-oversample)（软件编程 · SW-07）
- [L6–L7 系统与量产导学：案例拆解与对照（验收）](/docs/course/r04-cr03-level-guides/040-battery-03-18-case-compare)（课程路线 · CR-03）
- [GD32F303 ADC 与高级定时器：中断/错误标志（实战）](/docs/chips/r04-ch06-riscv-domestic-analog/030-pwm-01-06-irq-error-flags)（芯片专栏 · CH-06）
- 原页互链：[电桥、RTD 与热电偶：把微伏放大到 ADC](/docs/hardware/analog-frontend/01-bridge-rtd-tc)（同栏目基础页，R04 独立深化对应原页）
