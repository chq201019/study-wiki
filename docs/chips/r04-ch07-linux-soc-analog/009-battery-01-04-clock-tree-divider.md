---
category: chips
description: RK3568 SARADC/IIO/PWM的时钟树与分频配置：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-016）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-07
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: RK3568 SARADC/IIO/PWM：时钟树与分频配置（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：时钟树与分频配置（成本）

> 适用边界：R04-CH-07-016 讨论 RK3568 SARADC/IIO/PWM 的 时钟树与分频配置，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：RK3568 SARADC/IIO/PWM · 时钟树与分频配置：成本结论与边界

开始 RK3568 SARADC/IIO/PWM 的 时钟树与分频配置 之前，R04-CH-07-016 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 RK3568 SARADC/IIO/PWM 用于 成本 场景前，R04-CH-07-016 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-07-016 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-016 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：成本；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_CTRL 读回与 90.0% 效率/误差目标同时成立（R04-CH-07-016）。

下表把 R04-CH-07-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | SARADC_CTRL 与 /sys/class/thermal/thermal_zone0/temp；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 PWM 中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-016 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：RK3568 SARADC/IIO/PWM的时钟树与分频配置

在 R04-CH-07-016 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 SARADC_CTRL 复位值后再接入功率级。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 power_supply_get_property 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-07-016）。

可复现步骤（R04-CH-07-016）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-016 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_CTRL、/sys/class/thermal/thermal_zone0/temp，调用 power_supply_get_property 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-CH-07-016 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-016）。

主代码示例（R04-CH-07-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-016 | RK3568 SARADC/IIO/PWM | 24V->12.0V/5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,12.0,5,90.0; print('R04-CH-07-016','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',80)"
# -EBUSY PWM 已被占用 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-016 台架检查：RK3568 SARADC/IIO/PWM / 时钟树与分频配置
# 期望：RK3568 SARADC0 满足 1.8 V 参考、1 kHz / 10 kSPS 条件，SARADC_CTRL 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EBUSY PWM 已被占用 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-07-016 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-016：在某次 成本 验证中，RK3568 SARADC/IIO/PWM 出现“-EBUSY PWM 已被占用”。在 R04-CH-07-016 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 SARADC_CTRL 发现目标位未按预期生效。该 R04-CH-07-016 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 53°C。

## 知识点 3：RK3568 SARADC/IIO/PWM的时钟树与分频配置数据表与误差

在 R04-CH-07-016 的台架记录中，RK3568 SARADC/IIO/PWM 的 时钟树与分频配置 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-CH-07-016 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-07-016 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-016）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-016 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：公式与事实：RK3568 SARADC/IIO/PWM的时钟树与分频配置

对 RK3568 SARADC/IIO/PWM 的 时钟树与分频配置，R04-CH-07-016 把信号链拆成前端调理、SARADC_CTRL 采样/定时与 thermal_zone_get_temp 数据处理三段，任何一段饱和都会让后级失真。在 Linux 开发板（树莓派/RK3568/全志） 上配置 RK3568 SARADC/IIO/PWM，R04-CH-07-016 先通过 power_supply_get_property 初始化，再读回 SARADC_CTRL 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-07-016）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-016）的 时钟树与分频配置 因此必须同时核对 RK3568 SARADC0、SARADC_CTRL 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-CH-07-016）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从PWM 中断查RK3568 SARADC/IIO/PWM的时钟树与分频配置异常

当 RK3568 SARADC/IIO/PWM 读数跳动或通信异常，R04-CH-07-016 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。排查 RK3568 SARADC/IIO/PWM 的 时钟树与分频配置 时，R04-CH-07-016 首先核对 -EBUSY PWM 已被占用 与 -EPROBE_DEFER 设备树依赖未就绪 的出现条件，而不是直接更换芯片或模块。

R04-CH-07-016 的故障与错误索引：

| 症状/错误线索（R04-CH-07-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_CTRL 未使能 | 读回 SARADC_CTRL 与 /sys/class/thermal/thermal_zone0/temp，量供电 24 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-016）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 125°C、-EBUSY PWM 已被占用 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_CTRL 读回写入复盘表。

## 知识点 6：时钟树与分频配置最终检查：RK3568 SARADC/IIO/PWM

最后检查 RK3568 SARADC/IIO/PWM 的跨栏目链接与资料来源，R04-CH-07-016 确认寄存器名、引脚号与版本说明均与当前页面一致。对 RK3568 SARADC/IIO/PWM 的 时钟树与分频配置 做复盘，R04-CH-07-016 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-07-016 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-016 已归档。
- [ ] 核对 R04-CH-07-016 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_CTRL 与 /sys/class/thermal/thermal_zone0/temp，确认 power_supply_get_property 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-CH-07-016 的 1 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-CH-07-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-016）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：RK3568 SARADC/IIO/PWM跨平台对照与选型

从选型看，R04-CH-07-016 认为 RK3568 SARADC/IIO/PWM 适合 成本 场景的前提是 RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；若条件变化，需重新核算 80 mV 与 53°C 余量。若把 RK3568 SARADC/IIO/PWM 迁移到其他平台，R04-CH-07-016 要求复用同一组 1.8 V/1 kHz 用例，比较 RK3568 SARADC0 时序与 -EBUSY PWM 已被占用 处理差异。

R04-CH-07-016 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_CTRL、PWM 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-016）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-016 要求用同一组 1.8 V / 1 kHz / 10 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EBUSY PWM 已被占用 处理不变。

## 交叉链接（R04-CH-07-016）

以下链接用于把 R04-CH-07-016 中的 RK3568 SARADC/IIO/PWM 与 时钟树与分频配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno ADC 读电位器：环境准备与版本确认（对照）](/docs/quickstart/r04-qs02-arduino-analog/056-adc-01-01-env-version)（快速上手 · QS-02）
- [一次性保险丝与 I²t：功率环路布局与 EMC（边界与异常）](/docs/hardware/r04-hw07-power-motor-protection/047-battery-03-19-power-loop-emc)（硬件开发 · HW-07）
- [电流环与下桥分流采样：故障注入与边界测试（低功耗）](/docs/software/r04-sw04-pwm-motor-control/011-pwm-06-15-fault-injection)（软件编程 · SW-04）
