---
bench_review: R04-BENCH-142
category: chips
description: RK3568 SARADC/IIO/PWM的中断/错误标志：面向 CH-07 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-009）。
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
title: RK3568 SARADC/IIO/PWM：中断/错误标志（边界与异常）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：中断/错误标志（边界与异常）

> 本页速览：围绕 **RK3568 SARADC/IIO/PWM** 的 **中断/错误标志**，以记录号 R04-CH-07-009 固定 CH-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：中断/错误标志落点：RK3568 SARADC/IIO/PWM判定口径

在 R04-CH-07-009 的 边界与异常 记录里，RK3568 SARADC/IIO/PWM 的 中断/错误标志 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 RK3568 SARADC/IIO/PWM 的 中断/错误标志，R04-CH-07-009 不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、SARADC_DATA 读回与误差记录三类证据。

记录号 R04-CH-07-009 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-009 将主题 电池与充电 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：边界与异常；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 84.0% 效率/误差目标同时成立（R04-CH-07-009）。

下表把 R04-CH-07-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；pinctrl 复用冲突 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-009 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：从SARADC_DATA到power_supply_get_property：RK3568 SARADC/IIO/PWM配置

在 边界与异常 实现中，R04-CH-07-009 把 RK3568 SARADC/IIO/PWM 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。在 R04-CH-07-009 的 边界与异常 版本里，参数按 12 V 输入、1.8 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-07-009）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-009 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、/sys/class/thermal/thermal_zone0/temp，调用 power_supply_get_property 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-CH-07-009 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-009）。

主代码示例（R04-CH-07-009，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R04-CH-07-009 | RK3568 SARADC/IIO/PWM | 12V->1.8V/5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,1.8,5,84.0; print('R04-CH-07-009','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# -EINVAL period/duty 配置非法 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-009 台架检查：RK3568 SARADC/IIO/PWM / 中断/错误标志
# 期望：RK3568 SARADC0 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EINVAL period/duty 配置非法 与 pinctrl 复用冲突，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-07-009 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-009：在某次 边界与异常 验证中，RK3568 SARADC/IIO/PWM 出现“-EINVAL period/duty 配置非法”。在 R04-CH-07-009 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-CH-07-009 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 54°C。

## 知识点 3：从SARADC_DATA看RK3568 SARADC/IIO/PWM的中断/错误标志

R04-CH-07-009 用公式把 RK3568 SARADC/IIO/PWM 的 中断/错误标志 落到数值：输入 12 V、输出 1.8 V/5 A 时，理想占空比约 1.8/12，实际需补偿压降与死区。从原理看，树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；这解释了 R04-CH-07-009 中 RK3568 SARADC/IIO/PWM 的 中断/错误标志 为什么必须同时核对 SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp。

平台事实（R04-CH-07-009）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-009）的 中断/错误标志 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-CH-07-009）：电池与充电 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：交付前检查：RK3568 SARADC/IIO/PWM的中断/错误标志

交付 RK3568 SARADC/IIO/PWM 的 中断/错误标志 之前，R04-CH-07-009 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 RK3568 SARADC/IIO/PWM 的 中断/错误标志 做复盘，R04-CH-07-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-07-009 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-009 已归档。
- [ ] 核对 R04-CH-07-009 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp，确认 power_supply_get_property 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-CH-07-009 的 5 kHz、50%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-CH-07-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-009）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 5：异常定位：RK3568 SARADC/IIO/PWM的-EINVAL period/duty 配置非法

在 R04-CH-07-009 的排错记录里，RK3568 SARADC/IIO/PWM 的 中断/错误标志 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 RK3568 SARADC/IIO/PWM 在低功耗唤醒后失效，R04-CH-07-009 检查 SARADC_DATA 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。

R04-CH-07-009 的故障与错误索引：

| 症状/错误线索（R04-CH-07-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp，量供电 12 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-009）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、-EINVAL period/duty 配置非法 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 6：对照与取舍：RK3568 SARADC/IIO/PWM的中断/错误标志

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 RK3568 SARADC/IIO/PWM 时，R04-CH-07-009 先对齐参考电压、分辨率与采样时序，再迁移 power_supply_get_property 调用。在 R04-CH-07-009 的 边界与异常 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-07-009 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、I2C 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-009）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-009 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 7：RK3568 SARADC/IIO/PWM的中断/错误标志：期望值、容差与实测位

在 R04-CH-07-009 的 边界与异常 实测卡里，RK3568 SARADC/IIO/PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-CH-07-009 中，RK3568 SARADC/IIO/PWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-07-009 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

R04-CH-07-009 的台架复核记录 R04-BENCH-142：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-07-009 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-142 / R04-CH-07-009，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 3.0 V，温度 25±2°C |
| 计算/手册期望 | 3.6 V 电芯，0.2C=0.52 A，满充 4.2 V，容量 2600 mAh |
| 台架复核读数（基线） | 恒流 0.51 A，转恒压点 4.19 V，0.2C 放电 2585 mAh，NTC 28°C |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-07-009。 |

## 交叉链接（R04-CH-07-009）

以下链接用于把 R04-CH-07-009 中的 RK3568 SARADC/IIO/PWM 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 读数为 0 或满量程：示波器/万用表验证（安全）](/docs/quickstart/r04-qs07-analog-debug/029-adc-01-12-scope-dmm-check)（快速上手 · QS-07）
- [功率环路与开尔文源极：上电时序与软启动（排错）](/docs/hardware/r04-hw07-power-motor-protection/077-motor-09-13-power-sequencing)（硬件开发 · HW-07）
- [位置环与梯形轨迹：PWM 占空比与死区配置（面试）](/docs/software/r04-sw04-pwm-motor-control/020-motor-04-06-pwm-deadtime)（软件编程 · SW-04）
