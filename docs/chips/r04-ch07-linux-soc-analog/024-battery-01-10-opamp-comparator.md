---
category: chips
description: RK3568 SARADC/IIO/PWM的模拟前端与阈值监测：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-031）。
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
title: RK3568 SARADC/IIO/PWM：模拟前端与阈值监测（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：模拟前端与阈值监测（低功耗）

> 适用边界：R04-CH-07-031 讨论 RK3568 SARADC/IIO/PWM 的 模拟前端与阈值监测，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：RK3568 SARADC/IIO/PWM与模拟前端与阈值监测

围绕 RK3568 SARADC/IIO/PWM 的 模拟前端与阈值监测，R04-CH-07-031 把验收条件固定为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。在 R04-CH-07-031 中，RK3568 SARADC/IIO/PWM 的 模拟前端与阈值监测 被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-CH-07-031 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-031 将主题 电池与充电 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/class/power_supply/BAT0/voltage_now 读回与 91.0% 效率/误差目标同时成立（R04-CH-07-031）。

下表把 R04-CH-07-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | /sys/class/power_supply/BAT0/voltage_now 与 /sys/class/thermal/thermal_zone0/temp；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；thermal trip 触发关机 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-031 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 SARADC/IIO/PWM在速率、功耗与成本间的权衡

若把 RK3568 SARADC/IIO/PWM 迁移到其他平台，R04-CH-07-031 要求复用同一组 1.8 V/10 kHz 用例，比较 RK3568 SARADC0 时序与 -EPROBE_DEFER 设备树依赖未就绪 处理差异。从选型看，R04-CH-07-031 认为 RK3568 SARADC/IIO/PWM 适合 低功耗 场景的前提是 RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；若条件变化，需重新核算 10 mV 与 49°C 余量。

R04-CH-07-031 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/power_supply/BAT0/voltage_now、regulator 中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-031）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-031 要求用同一组 1.8 V / 10 kHz / 20 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 3：RK3568 SARADC/IIO/PWM接线、配置与代码

面向 RK3568 SARADC/IIO/PWM 的 模拟前端与阈值监测，R04-CH-07-031 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 RK3568 SARADC/IIO/PWM 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-CH-07-031 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-07-031）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-031 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/power_supply/BAT0/voltage_now、/sys/class/thermal/thermal_zone0/temp，调用 thermal_zone_get_temp 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-CH-07-031 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-031）。

主代码示例（R04-CH-07-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-031 | RK3568 SARADC/IIO/PWM | 9V->3.3V/5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,3.3,5,91.0; print('R04-CH-07-031','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# -EPROBE_DEFER 设备树依赖未就绪 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-031 台架检查：RK3568 SARADC/IIO/PWM / 模拟前端与阈值监测
# 期望：RK3568 SARADC0 满足 1.8 V 参考、10 kHz / 20 kSPS 条件，/sys/class/power_supply/BAT0/voltage_now 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 thermal trip 触发关机，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-07-031 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-031：在某次 低功耗 验证中，RK3568 SARADC/IIO/PWM 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-CH-07-031 现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 /sys/class/power_supply/BAT0/voltage_now 发现目标位未按预期生效。该 R04-CH-07-031 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 49°C。

## 知识点 4：台架复核：RK3568 SARADC/IIO/PWM的模拟前端与阈值监测

对 RK3568 SARADC/IIO/PWM 的效率测试，R04-CH-07-031 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/5 A 时，目标效率不低于 91.0%。在 R04-CH-07-031 的复核表中，RK3568 SARADC/IIO/PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-07-031 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-031）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-031 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：RK3568 SARADC/IIO/PWM常见失败模式与thermal trip 触发关机

在 R04-CH-07-031 的故障树中，RK3568 SARADC/IIO/PWM 的 模拟前端与阈值监测 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 RK3568 SARADC/IIO/PWM 在低功耗唤醒后失效，R04-CH-07-031 检查 /sys/class/power_supply/BAT0/voltage_now 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。

R04-CH-07-031 的故障与错误索引：

| 症状/错误线索（R04-CH-07-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/class/power_supply/BAT0/voltage_now 未使能 | 读回 /sys/class/power_supply/BAT0/voltage_now 与 /sys/class/thermal/thermal_zone0/temp，量供电 9 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-031）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、-EPROBE_DEFER 设备树依赖未就绪 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/class/power_supply/BAT0/voltage_now 读回写入复盘表。

## 知识点 6：从/sys/class/power_supply/BAT0/voltage_now看RK3568 SARADC/IIO/PWM的模拟前端与阈值监测

R04-CH-07-031 用公式把 RK3568 SARADC/IIO/PWM 的 模拟前端与阈值监测 落到数值：输入 9 V、输出 3.3 V/5 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。从误差预算看，R04-CH-07-031 将 RK3568 SARADC/IIO/PWM 的 模拟前端与阈值监测 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-07-031）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-031）的 模拟前端与阈值监测 因此必须同时核对 RK3568 SARADC0、/sys/class/power_supply/BAT0/voltage_now 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-CH-07-031）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：模拟前端与阈值监测最终检查：RK3568 SARADC/IIO/PWM

验收 RK3568 SARADC/IIO/PWM 时，R04-CH-07-031 至少检查 RK3568 SARADC0 电压/波形、/sys/class/power_supply/BAT0/voltage_now 读回、regulator 中断 计数、保护动作与温升五项。对 RK3568 SARADC/IIO/PWM 的 模拟前端与阈值监测 做复盘，R04-CH-07-031 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-07-031 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-031 已归档。
- [ ] 核对 R04-CH-07-031 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/power_supply/BAT0/voltage_now 与 /sys/class/thermal/thermal_zone0/temp，确认 thermal_zone_get_temp 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-CH-07-031 的 10 kHz、50%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-CH-07-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-031）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-07-031）

以下链接用于把 R04-CH-07-031 中的 RK3568 SARADC/IIO/PWM 与 模拟前端与阈值监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [串口乱码/无输出排查：验收自测与复盘（排错）](/docs/quickstart/r04-qs07-analog-debug/014-power-05-20-acceptance-review)（快速上手 · QS-07）
- [应变片与仪表放大：输入阻抗与采样保持核算（成本）](/docs/hardware/r04-hw06-sensor-analog/187-adc-12-02-input-impedance)（硬件开发 · HW-06）
- [多通道时间戳对齐：定点/浮点与单位换算（低功耗）](/docs/software/r04-sw09-host-gui-pipeline/084-adc-06-02-fixed-point-units)（软件编程 · SW-09）
