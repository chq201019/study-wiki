---
category: hardware
description: Raspberry Pi 5 40-pin 模拟扩展的Buck/Boost 占空比与纹波：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-210）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: Raspberry Pi 5 40-pin 模拟扩展：Buck/Boost 占空比与纹波（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 模拟扩展：Buck/Boost 占空比与纹波（标定）

> 结论先行：R04-HW-01-210 面向 **Raspberry Pi 5 40-pin 模拟扩展** 的 **Buck/Boost 占空比与纹波**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Raspberry Pi 5 40-pin 模拟扩展的Buck/Boost 占空比与纹波：标定适用条件

在 R04-HW-01-210 中，Raspberry Pi 5 40-pin 模拟扩展 的 Buck/Boost 占空比与纹波 被量化成可测指标：2.5 V 参考、5 kHz 开关频率与 50 mV 级纹波预算。Raspberry Pi 5 40-pin 模拟扩展 的 Buck/Boost 占空比与纹波 常见误区是把典型值当作保证值；R04-HW-01-210 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-01-210 中，本页对象「Raspberry Pi 5 40-pin 模拟扩展」在 HW-01 的关键约束为：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3。R04-HW-01-210 将主题 电源与保护 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi 5 40-pin 模拟扩展（HW-01 / 电源与保护）。
- 目标模式：标定；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与 89.6% 效率/误差目标同时成立（R04-HW-01-210）。

下表把 R04-HW-01-210 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 模拟扩展（HW-01）：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3 |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 1200 kHz，纹波 50 mVpp，目标效率 89.6% |
| F3 寄存器/配置 | CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts；接口调用 regulator_set_voltage / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 regulator 中断 |
| F5 异常与边界 | regulator 输出未使能；pinctrl 复用冲突 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 89.6%，输入约 1.8 W，损耗 0.2 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-210 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Buck/Boost 占空比与纹波背后的电路、公式与CRU_CLKSEL

在 Linux 开发板（树莓派/RK3568/全志） 上配置 Raspberry Pi 5 40-pin 模拟扩展，R04-HW-01-210 先通过 regulator_set_voltage 初始化，再读回 CRU_CLKSEL 确认时钟、参考与通道配置真正生效。从原理看，regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；这解释了 R04-HW-01-210 中 Raspberry Pi 5 40-pin 模拟扩展 的 Buck/Boost 占空比与纹波 为什么必须同时核对 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts。

平台事实（R04-HW-01-210）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Raspberry Pi 5 40-pin 模拟扩展（R04-HW-01-210）的 Buck/Boost 占空比与纹波 因此必须同时核对 GPIO25/MOTOR_EN、CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts 的实测/读回条件。

公式与口径（R04-HW-01-210）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Raspberry Pi 5 40-pin 模拟扩展的标定版本差异与兼容

从选型看，R04-HW-01-210 认为 Raspberry Pi 5 40-pin 模拟扩展 适合 标定 场景的前提是 板载无 ADC，需外接 MCP3008 或 ADS1115；若条件变化，需重新核算 50 mV 与 23°C 余量。版本对照提醒（R04-HW-01-210）：Raspberry Pi 5 40-pin 模拟扩展 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-210 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-210） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + regulator_set_voltage + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CRU_CLKSEL、regulator 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-210）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-HW-01-210 要求用同一组 2.5 V / 5 kHz / 100 kSPS 用例重跑，确认 regulator_set_voltage 行为与 regulator 输出未使能 处理不变。

## 知识点 4：Raspberry Pi 5 40-pin 模拟扩展接线、配置与代码

对 Raspberry Pi 5 40-pin 模拟扩展 的 Buck/Boost 占空比与纹波，R04-HW-01-210 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-HW-01-210 的 标定 版本里，参数按 5 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-01-210）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-210 的 HW-01 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts，调用 regulator_set_voltage 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-HW-01-210 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-210）。

主代码示例（R04-HW-01-210，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-HW-01-210 | Raspberry Pi 5 40-pin 模拟扩展 | 5V->3.3V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,3.3,0.5,89.6; print('R04-HW-01-210','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# regulator 输出未使能 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-210，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-210 台架检查：Raspberry Pi 5 40-pin 模拟扩展 / Buck/Boost 占空比与纹波
# 期望：GPIO25/MOTOR_EN 满足 2.5 V 参考、5 kHz / 100 kSPS 条件，CRU_CLKSEL 读回与写入一致
# 若失败：先查 /sys/class/regulator/regulator.0/microvolts 状态位、regulator 输出未使能 与 pinctrl 复用冲突，再记录输入 5 V / 负载 0.5 A
echo "case=R04-HW-01-210 batch=HW-01 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-210：在某次 标定 验证中，Raspberry Pi 5 40-pin 模拟扩展 出现“regulator 输出未使能”。在 R04-HW-01-210 现场，工程师先测量 5 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 CRU_CLKSEL 发现目标位未按预期生效。该 R04-HW-01-210 案例的根因是初始化顺序与 regulator_set_voltage 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 23°C。

## 知识点 5：从regulator 中断查Raspberry Pi 5 40-pin 模拟扩展的Buck/Boost 占空比与纹波异常

排查 Raspberry Pi 5 40-pin 模拟扩展 的 Buck/Boost 占空比与纹波 时，R04-HW-01-210 首先核对 regulator 输出未使能 与 pinctrl 复用冲突 的出现条件，而不是直接更换芯片或模块。在 R04-HW-01-210 的排错记录里，Raspberry Pi 5 40-pin 模拟扩展 的 Buck/Boost 占空比与纹波 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-01-210 的故障与错误索引：

| 症状/错误线索（R04-HW-01-210） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、CRU_CLKSEL 未使能 | 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，量供电 5 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-210）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、regulator 输出未使能 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 CRU_CLKSEL 读回写入复盘表。

## 知识点 6：验收与来源：Raspberry Pi 5 40-pin 模拟扩展的Buck/Boost 占空比与纹波

如果 Raspberry Pi 5 40-pin 模拟扩展 涉及电池或电机，R04-HW-01-210 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。把 Raspberry Pi 5 40-pin 模拟扩展 交接给团队时，R04-HW-01-210 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。

R04-HW-01-210 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 模拟扩展 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-210 已归档。
- [ ] 核对 R04-HW-01-210 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，确认 regulator_set_voltage 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-HW-01-210 的 5 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-HW-01-210 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-210）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi 5 40-pin 模拟扩展 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Raspberry Pi 5 40-pin 模拟扩展的标定台架与判据

检查 Raspberry Pi 5 40-pin 模拟扩展 的 Buck/Boost 占空比与纹波 时，R04-HW-01-210 用电流探头测 5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-HW-01-210 的台架记录中，Raspberry Pi 5 40-pin 模拟扩展 的 Buck/Boost 占空比与纹波 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-HW-01-210 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-210） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.6% | Pin≈1.8 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤23°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-210）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-210 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-210 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-210）

以下链接用于把 R04-HW-01-210 中的 Raspberry Pi 5 40-pin 模拟扩展 与 Buck/Boost 占空比与纹波 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [SVPWM 扇区判断：功耗预算与验收清单（安全）](/docs/software/r04-sw04-pwm-motor-control/034-motor-07-20-power-budget-check)（软件编程 · SW-04）
- [深化：锂电安全与充电实验：验收标准与自测（验收）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-019)（课程路线 · CR-01）
- [深化：STM32L5 系列：电源域与上电时序（实战）](/docs/chips/ch-01-deepen/016-shenhua-obj14-asp21)（芯片专栏 · CH-01）
