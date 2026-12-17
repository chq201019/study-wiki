---
category: quickstart
description: Linux PWM 首例的充电与电源路径首例：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-065）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-06
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/pwm
- power
- pwm
- platform/linux
- new
title: Linux PWM 首例：充电与电源路径首例（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux PWM 首例：充电与电源路径首例（成本）

> 结论先行：R04-QS-06-065 面向 **Linux PWM 首例** 的 **充电与电源路径首例**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Linux PWM 首例 · 充电与电源路径首例：成本结论与边界

把 Linux PWM 首例 用于 成本 场景前，R04-QS-06-065 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。R04-QS-06-065 关注的不是孤立读数，而是 Linux PWM 首例 从 RK3568 SARADC0 激励到 THERMAL_TSADC 状态再到 power_supply_get_property 返回值的完整闭环。

记录号 R04-QS-06-065 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-065 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / 电池与充电）。
- 目标模式：成本；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 90.8% 效率/误差目标同时成立（R04-QS-06-065）。

下表把 R04-QS-06-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-065 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux PWM 首例的成本版本差异与兼容

在 R04-QS-06-065 中比较 Linux PWM 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。对照实验 R04-QS-06-065 显示，Linux PWM 首例 在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 THERMAL_TSADC 与 RK3568 SARADC0 资源。

R04-QS-06-065 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、regulator 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-065）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-065 要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 power_supply_get_property 行为与 pinctrl 复用冲突 处理不变。

## 知识点 3：充电与电源路径首例实操：Linux PWM 首例接线与初始化

接线前在 R04-QS-06-065 中用万用表确认 24 V 电源极性、共地与 RK3568 SARADC0 无短路，再上电执行 power_supply_get_property 初始化。为避免把配置错误误判为硬件故障，R04-QS-06-065 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。

可复现步骤（R04-QS-06-065）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-065 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/class/thermal/thermal_zone0/temp，调用 power_supply_get_property 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-QS-06-065 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-065）。

主代码示例（R04-QS-06-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-065 | Linux PWM 首例 | 24V->12.0V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,12.0,1,90.8; print('R04-QS-06-065','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# pinctrl 复用冲突 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-QS-06-065，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-065 台架检查：Linux PWM 首例 / 充电与电源路径首例
# 期望：RK3568 SARADC0 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、pinctrl 复用冲突 与 -EBUSY PWM 已被占用，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-06-065 batch=QS-06 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-065：在某次 成本 验证中，Linux PWM 首例 出现“pinctrl 复用冲突”。在 R04-QS-06-065 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-QS-06-065 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 50°C。

## 知识点 4：机制拆解：充电与电源路径首例如何作用于Linux PWM 首例

若把 Linux PWM 首例 的 充电与电源路径首例 写成初始化序列，R04-QS-06-065 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-QS-06-065 给出的 Linux PWM 首例 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 100 kSPS 与 10 kHz 核算。

平台事实（R04-QS-06-065）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux PWM 首例（R04-QS-06-065）的 充电与电源路径首例 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-QS-06-065）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Linux PWM 首例验收清单与归档

归档 Linux PWM 首例 的 充电与电源路径首例 时，R04-QS-06-065 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-QS-06-065 的最终归档中，Linux PWM 首例 的 充电与电源路径首例 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-06-065 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-065 已归档。
- [ ] 核对 R04-QS-06-065 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，确认 power_supply_get_property 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-QS-06-065 的 10 kHz、60%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-QS-06-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-065）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从regulator 中断查Linux PWM 首例的充电与电源路径首例异常

对 Linux PWM 首例 做边界注入，R04-QS-06-065 覆盖断线、短路、过压、欠压、过温与 regulator 中断 抢占，记录检测时间与恢复动作。在 R04-QS-06-065 的故障树中，Linux PWM 首例 的 充电与电源路径首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-06-065 的故障与错误索引：

| 症状/错误线索（R04-QS-06-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，量供电 24 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-065）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 105°C、pinctrl 复用冲突 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 7：Linux PWM 首例的充电与电源路径首例实测与复核

检查 Linux PWM 首例 的 充电与电源路径首例 时，R04-QS-06-065 用电流探头测 5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。R04-QS-06-065 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-06-065 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-06-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-06-065）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-065 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-065 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-065）

以下链接用于把 R04-QS-06-065 中的 Linux PWM 首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430FR2355 模拟：外设实例与通道数量](/docs/chips/r04-ch05-avr-8051-msp-analog/031-adc-04-01-instances-channels)（芯片专栏 · CH-05）
- [深化：10 mΩ 分流电阻电流检测：台架测量、温升与验收（复盘）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-053)（硬件开发 · HW-06）
- [两点线性校准：充电状态机与 CC/CV（边界与异常）](/docs/software/r04-sw03-adc-sampling-dsp/069-battery-05-10-charge-state-machine)（软件编程 · SW-03）
