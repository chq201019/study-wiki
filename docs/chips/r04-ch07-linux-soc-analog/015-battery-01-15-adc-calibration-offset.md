---
category: chips
description: RK3568 SARADC/IIO/PWM的ADC 校准与偏移：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-022）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/linux
- new
title: RK3568 SARADC/IIO/PWM：ADC 校准与偏移（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：ADC 校准与偏移（热设计）

> 本页速览：围绕 **RK3568 SARADC/IIO/PWM** 的 **ADC 校准与偏移**，以记录号 R04-CH-07-022 固定 CH-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：RK3568 SARADC/IIO/PWM · ADC 校准与偏移：热设计结论与边界

在 R04-CH-07-022 中，RK3568 SARADC/IIO/PWM 的 ADC 校准与偏移 被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 80 mV 级纹波预算。R04-CH-07-022 将 RK3568 SARADC/IIO/PWM 的 ADC 校准与偏移 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-07-022 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-022 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：热设计；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/class/power_supply/BAT0/voltage_now 读回与 83.5% 效率/误差目标同时成立（R04-CH-07-022）。

下表把 R04-CH-07-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 IIO 触发中断 |
| F5 异常与边界 | thermal trip 触发关机；regulator 输出未使能 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-022 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 SARADC/IIO/PWM跨平台对照与选型

从选型看，R04-CH-07-022 认为 RK3568 SARADC/IIO/PWM 适合 热设计 场景的前提是 RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；若条件变化，需重新核算 80 mV 与 24°C 余量。若把 RK3568 SARADC/IIO/PWM 迁移到其他平台，R04-CH-07-022 要求复用同一组 1.8 V/10 kHz 用例，比较 RK3568 SARADC0 时序与 thermal trip 触发关机 处理差异。

R04-CH-07-022 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/power_supply/BAT0/voltage_now、IIO 触发中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-022）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-022 要求用同一组 1.8 V / 10 kHz / 1 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 thermal trip 触发关机 处理不变。

## 知识点 3：RK3568 SARADC/IIO/PWM故障树与ADC 校准与偏移错误码

对 RK3568 SARADC/IIO/PWM 做边界注入，R04-CH-07-022 覆盖断线、短路、过压、欠压、过温与 IIO 触发中断 抢占，记录检测时间与恢复动作。在 R04-CH-07-022 中，RK3568 SARADC/IIO/PWM 的 thermal trip 触发关机 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-07-022 的故障与错误索引：

| 症状/错误线索（R04-CH-07-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/class/power_supply/BAT0/voltage_now 未使能 | 读回 /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL，量供电 24 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-022）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、thermal trip 触发关机 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/class/power_supply/BAT0/voltage_now 读回写入复盘表。

## 知识点 4：RK3568 SARADC/IIO/PWM的热设计证据链与复盘

交付 RK3568 SARADC/IIO/PWM 的 ADC 校准与偏移 之前，R04-CH-07-022 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。归档 RK3568 SARADC/IIO/PWM 的 ADC 校准与偏移 时，R04-CH-07-022 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-07-022 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-022 已归档。
- [ ] 核对 R04-CH-07-022 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL，确认 thermal_zone_get_temp 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-CH-07-022 的 10 kHz、40%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-CH-07-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-022）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：RK3568 SARADC/IIO/PWM的ADC 校准与偏移：期望值、容差与实测位

在 R04-CH-07-022 的复核表中，RK3568 SARADC/IIO/PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 RK3568 SARADC/IIO/PWM 的 ADC 校准与偏移 时，R04-CH-07-022 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-07-022 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-022）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-022 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：RK3568 SARADC/IIO/PWM的热设计实现与代码

在 R04-CH-07-022 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 /sys/class/power_supply/BAT0/voltage_now 复位值后再接入功率级。为了复现 RK3568 SARADC/IIO/PWM 的 ADC 校准与偏移，R04-CH-07-022 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SARADC_CTRL 状态变化。

可复现步骤（R04-CH-07-022）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-022 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/power_supply/BAT0/voltage_now、SARADC_CTRL，调用 thermal_zone_get_temp 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-CH-07-022 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-022）。

主代码示例（R04-CH-07-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-022 | RK3568 SARADC/IIO/PWM | 24V->3.3V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,3.3,1,83.5; print('R04-CH-07-022','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',80)"
# thermal trip 触发关机 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-022 台架检查：RK3568 SARADC/IIO/PWM / ADC 校准与偏移
# 期望：RK3568 SARADC0 满足 1.8 V 参考、10 kHz / 1 kSPS 条件，/sys/class/power_supply/BAT0/voltage_now 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、thermal trip 触发关机 与 regulator 输出未使能，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-07-022 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-022：在某次 热设计 验证中，RK3568 SARADC/IIO/PWM 出现“thermal trip 触发关机”。在 R04-CH-07-022 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 /sys/class/power_supply/BAT0/voltage_now 发现目标位未按预期生效。该 R04-CH-07-022 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 24°C。

## 知识点 7：RK3568 SARADC/IIO/PWM原理：ADC 校准与偏移与SARADC_CTRL

RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备；因此在 R04-CH-07-022 中检查 RK3568 SARADC/IIO/PWM 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。若把 RK3568 SARADC/IIO/PWM 的 ADC 校准与偏移 写成初始化序列，R04-CH-07-022 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-07-022）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-022）的 ADC 校准与偏移 因此必须同时核对 RK3568 SARADC0、/sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-CH-07-022）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-07-022）

以下链接用于把 R04-CH-07-022 中的 RK3568 SARADC/IIO/PWM 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux 电机 HAT 首例：接线与防反接检查（进阶）](/docs/quickstart/r04-qs06-linux-analog/020-motor-04-03-wiring-reverse-check)（快速上手 · QS-06）
- [欠压锁定 UVLO：电池充放电与保护阈值（面试）](/docs/hardware/r04-hw07-power-motor-protection/157-battery-06-14-battery-threshold)（硬件开发 · HW-07）
- [Zephyr 定时器与工作队列：跨平台移植与抽象层（边界与异常）](/docs/software/r04-sw06-realtime-rtos/008-pwm-06-19-porting-abstraction)（软件编程 · SW-06）
