---
category: chips
description: RK3568 SARADC/IIO/PWM的实测基线与验收：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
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
title: RK3568 SARADC/IIO/PWM：实测基线与验收（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：实测基线与验收（面试）

> 本页速览：围绕 **RK3568 SARADC/IIO/PWM** 的 **实测基线与验收**，以记录号固定 CH-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：RK3568 SARADC/IIO/PWM · 实测基线与验收：面试结论与边界

 将 RK3568 SARADC/IIO/PWM 的实测基线与验收放回模拟/电源/电机/电池专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。RK3568 SARADC/IIO/PWM 的实测基线与验收常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。

记录号中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。将主题电池与充电与面试模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：面试；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/class/power_supply/BAT0/voltage_now 读回与 90.5% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 PWM 中断 |
| F5 异常与边界 | regulator 输出未使能；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 SARADC/IIO/PWM原理：实测基线与验收与SARADC_CTRL

对 RK3568 SARADC/IIO/PWM 的实测基线与验收，把信号链拆成前端调理、/sys/class/power_supply/BAT0/voltage_now 采样/定时与 thermal_zone_get_temp 数据处理三段，任何一段饱和都会让后级失真。若把 RK3568 SARADC/IIO/PWM 的实测基线与验收写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 RK3568 SARADC/IIO/PWM的实测基线与验收因此必须同时核对 RK3568 SARADC0、/sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：代码路径：RK3568 SARADC/IIO/PWM的实测基线与验收

 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为了复现 RK3568 SARADC/IIO/PWM 的实测基线与验收，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SARADC_CTRL 状态变化。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/power_supply/BAT0/voltage_now、SARADC_CTRL，调用 power_supply_get_property 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按记录偏差。
5. 注入 regulator 输出未使能对应异常，确认 PWM 中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#  | RK3568 SARADC/IIO/PWM | 9V->5.0V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,5.0,2,90.5; print('','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# regulator 输出未使能 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：RK3568 SARADC/IIO/PWM / 实测基线与验收
# 期望：RK3568 SARADC0 满足 1.8 V 参考、1 kHz / 5 kSPS 条件，/sys/class/power_supply/BAT0/voltage_now 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、regulator 输出未使能 与 -EINVAL period/duty 配置非法，再记录输入 9 V / 负载 2 A
echo "case= batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次面试验证中，RK3568 SARADC/IIO/PWM 出现“regulator 输出未使能”。在现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 PWM 中断是否有边沿/错误帧，随后读回 /sys/class/power_supply/BAT0/voltage_now 发现目标位未按预期生效。该案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 49°C。

## 知识点 4：移植视角：实测基线与验收的另一种实现

在的对照表中，RK3568 SARADC/IIO/PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，建议把 RK3568 SARADC/IIO/PWM 的关键参数集中到配置表，换料或换平台时只改板级适配层。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/power_supply/BAT0/voltage_now、PWM 中断与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，要求用同一组 1.8 V / 1 kHz / 5 kSPS 用例重跑，确认 power_supply_get_property 行为与 regulator 输出未使能处理不变。

## 知识点 5：RK3568 SARADC/IIO/PWM故障树与实测基线与验收错误码

在的排错记录里，RK3568 SARADC/IIO/PWM 的实测基线与验收最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 RK3568 SARADC/IIO/PWM 出现 regulator 输出未使能，建议先保存 SARADC_CTRL 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/class/power_supply/BAT0/voltage_now 未使能 | 读回 /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 2 A、环境 25°C 至 105°C、regulator 输出未使能与 -EINVAL period/duty 配置非法两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/class/power_supply/BAT0/voltage_now 读回写入复盘表。

## 知识点 6：交付前检查：RK3568 SARADC/IIO/PWM的实测基线与验收

在的 sign-off 清单里，任何未解释的 -EINVAL period/duty 配置非法日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 RK3568 SARADC/IIO/PWM 的实测基线与验收后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL，确认 power_supply_get_property 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测的 1 kHz、20%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成面试边界测试：9 V 拉偏、2 A 负载、105°C 过温与 -EINVAL period/duty 配置非法注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：测量记录：实测基线与验收在RK3568 SARADC/IIO/PWM上的表现

对 RK3568 SARADC/IIO/PWM 的实测基线与验收做拉偏测试，把输入电压调到 9 V 的 ±10%，观察 RK3568 SARADC0 与 5.0 V 输出是否仍在容差内。检查 RK3568 SARADC/IIO/PWM 的实测基线与验收时，用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 RK3568 SARADC/IIO/PWM 与实测基线与验收放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Mixly 图形化模拟/PWM：电机驱动正反转首例（对照）](/docs/quickstart/r04-qs-02-deepen/r04-deepen-qs-02-017)（快速上手 · QS-02）
- [热阻网络与瞬态温升：输入阻抗与采样保持核算（实战）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-012)（硬件开发 · HW-09）
- [三段式充电状态机：滤波与过采样实现（复盘）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-024)（软件编程 · SW-05）

---

**上一篇**：[RK3588/全志 H616 模拟与电源：中断/错误标志（排错）](./013-power-02-06-irq-error-flags.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568 SARADC/IIO/PWM：ADC 校准与偏移（热设计）](./015-battery-01-15-adc-calibration-offset.md)
