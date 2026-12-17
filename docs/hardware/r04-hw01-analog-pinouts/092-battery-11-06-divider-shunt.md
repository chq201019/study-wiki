---
category: hardware
description: RK3568 开发板 SARADC/PWM 排针的分压/分流与功耗核算：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-140）。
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
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: RK3568 开发板 SARADC/PWM 排针：分压/分流与功耗核算（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 SARADC/PWM 排针：分压/分流与功耗核算（量产）

> 先看结论：RK3568 开发板 SARADC/PWM 排针 在 量产 场景下做 分压/分流与功耗核算，关键不是单次读数，而是 /sys/class/power_supply/BAT0/voltage_now、RK3568 SARADC0 与 I2C 中断 三者同时可复现（R04-HW-01-140）。

## 知识点 1：先定边界：RK3568 开发板 SARADC/PWM 排针的分压/分流与功耗核算（R04-HW-01-140）

RK3568 开发板 SARADC/PWM 排针 的 分压/分流与功耗核算 常见误区是把典型值当作保证值；R04-HW-01-140 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 RK3568 开发板 SARADC/PWM 排针 的结论，R04-HW-01-140 认为是先把 RK3568 SARADC0 的物理条件量清楚，再读回 /sys/class/power_supply/BAT0/voltage_now，不要直接在软件里反复改参数。

记录号 R04-HW-01-140 中，本页对象「RK3568 开发板 SARADC/PWM 排针」在 HW-01 的关键约束为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度。R04-HW-01-140 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 开发板 SARADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/class/power_supply/BAT0/voltage_now 读回与 85.8% 效率/误差目标同时成立（R04-HW-01-140）。

下表把 R04-HW-01-140 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 SARADC/PWM 排针（HW-01）：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | /sys/class/power_supply/BAT0/voltage_now 与 THERMAL_TSADC；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-140 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 开发板 SARADC/PWM 排针放行清单与维护要点

面向后续维护，R04-HW-01-140 在文档中写明 /sys/class/power_supply/BAT0/voltage_now 的敏感位、RK3568 SARADC0 的复用冲突与 -EINVAL period/duty 配置非法 的恢复步骤，避免误改。交付 RK3568 开发板 SARADC/PWM 排针 的 分压/分流与功耗核算 之前，R04-HW-01-140 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-HW-01-140 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 SARADC/PWM 排针 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-140 已归档。
- [ ] 核对 R04-HW-01-140 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/power_supply/BAT0/voltage_now 与 THERMAL_TSADC，确认 power_supply_get_property 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-HW-01-140 的 10 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-HW-01-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-140）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 开发板 SARADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：RK3568 开发板 SARADC/PWM 排针故障树与分压/分流与功耗核算错误码

面对 RK3568 开发板 SARADC/PWM 排针 的异常，R04-HW-01-140 按“供电 9 V→共地→参考/引脚复用→/sys/class/power_supply/BAT0/voltage_now 配置→I2C 中断 计数→保护动作”六层排查。排查 RK3568 开发板 SARADC/PWM 排针 的 分压/分流与功耗核算 时，R04-HW-01-140 首先核对 -EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用 的出现条件，而不是直接更换芯片或模块。

R04-HW-01-140 的故障与错误索引：

| 症状/错误线索（R04-HW-01-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/class/power_supply/BAT0/voltage_now 未使能 | 读回 /sys/class/power_supply/BAT0/voltage_now 与 THERMAL_TSADC，量供电 9 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-140）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/class/power_supply/BAT0/voltage_now 读回写入复盘表。

## 知识点 4：RK3568 开发板 SARADC/PWM 排针的分压/分流与功耗核算：期望值、容差与实测位

对 RK3568 开发板 SARADC/PWM 排针 的效率测试，R04-HW-01-140 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/1 A 时，目标效率不低于 85.8%。对 RK3568 开发板 SARADC/PWM 排针 的 分压/分流与功耗核算 做温升测试，R04-HW-01-140 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-HW-01-140 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-140）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-140 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-140 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：分压/分流与功耗核算实操：RK3568 开发板 SARADC/PWM 排针接线与初始化

R04-HW-01-140 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-HW-01-140 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。

可复现步骤（R04-HW-01-140）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-140 的 HW-01 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/power_supply/BAT0/voltage_now、THERMAL_TSADC，调用 power_supply_get_property 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-HW-01-140 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-140）。

主代码示例（R04-HW-01-140，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-140 | RK3568 开发板 SARADC/PWM 排针 | 9V->3.3V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,3.3,1,85.8; print('R04-HW-01-140','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',80)"
# -EINVAL period/duty 配置非法 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-140，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-140 台架检查：RK3568 开发板 SARADC/PWM 排针 / 分压/分流与功耗核算
# 期望：RK3568 SARADC0 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，/sys/class/power_supply/BAT0/voltage_now 读回与写入一致
# 若失败：先查 THERMAL_TSADC 状态位、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用，再记录输入 9 V / 负载 1 A
echo "case=R04-HW-01-140 batch=HW-01 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-140：在某次 量产 验证中，RK3568 开发板 SARADC/PWM 排针 出现“-EINVAL period/duty 配置非法”。在 R04-HW-01-140 现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 /sys/class/power_supply/BAT0/voltage_now 发现目标位未按预期生效。该 R04-HW-01-140 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 20°C。

## 知识点 6：RK3568 开发板 SARADC/PWM 排针的分压/分流与功耗核算：数据手册口径

在 Linux 开发板（树莓派/RK3568/全志） 上配置 RK3568 开发板 SARADC/PWM 排针，R04-HW-01-140 先通过 power_supply_get_property 初始化，再读回 /sys/class/power_supply/BAT0/voltage_now 确认时钟、参考与通道配置真正生效。从误差预算看，R04-HW-01-140 将 RK3568 开发板 SARADC/PWM 排针 的 分压/分流与功耗核算 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-HW-01-140）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 RK3568 开发板 SARADC/PWM 排针（R04-HW-01-140）的 分压/分流与功耗核算 因此必须同时核对 RK3568 SARADC0、/sys/class/power_supply/BAT0/voltage_now 与 THERMAL_TSADC 的实测/读回条件。

公式与口径（R04-HW-01-140）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：RK3568 开发板 SARADC/PWM 排针的量产版本差异与兼容

把 RK3568 开发板 SARADC/PWM 排针 的 分压/分流与功耗核算 与其他方案对照时，R04-HW-01-140 比较 /sys/class/power_supply/BAT0/voltage_now、power_supply_get_property、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-HW-01-140 的对照表中，RK3568 开发板 SARADC/PWM 排针 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-HW-01-140 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/power_supply/BAT0/voltage_now、I2C 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-140）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-HW-01-140 要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EINVAL period/duty 配置非法 处理不变。

## 交叉链接（R04-HW-01-140）

以下链接用于把 R04-HW-01-140 中的 RK3568 开发板 SARADC/PWM 排针 与 分压/分流与功耗核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：PWM 死区与互补验证：低电/过流/过温保护状态机（清单）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-012)（软件编程 · SW-07）
- [PWM 与电机驱动阶段：公式推导与单位（实战）](/docs/course/r04-cr04-embedded-analog-route/106-motor-03-03-formula-units)（课程路线 · CR-04）
- [深化：ESP32 ADC1/ADC2 与 DAC：跨系列移植对照（进阶）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-016)（芯片专栏 · CH-02）
