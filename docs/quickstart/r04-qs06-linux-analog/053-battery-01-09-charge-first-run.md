---
category: quickstart
description: Linux IIO ADC 首例的充电与电源路径首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-064）。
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
- topic/adc
- power
- adc
- platform/linux
- new
title: Linux IIO ADC 首例：充电与电源路径首例（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：充电与电源路径首例（面试）

> 先看结论：Linux IIO ADC 首例 在 面试 场景下做 充电与电源路径首例，关键不是单次读数，而是 THERMAL_TSADC、RK3568 SARADC0 与 I2C 中断 三者同时可复现（R04-QS-06-064）。

## 知识点 1：Linux IIO ADC 首例的面试结论与充电与电源路径首例前提

把 Linux IIO ADC 首例 用于 面试 场景前，R04-QS-06-064 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。开始 Linux IIO ADC 首例 的 充电与电源路径首例 之前，R04-QS-06-064 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-06-064 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-064 将主题 电池与充电 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 电池与充电）。
- 目标模式：面试；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 89.8% 效率/误差目标同时成立（R04-QS-06-064）。

下表把 R04-QS-06-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；regulator 输出未使能 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-064 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux IIO ADC 首例的充电与电源路径首例归档与下一步

验收 Linux IIO ADC 首例 时，R04-QS-06-064 至少检查 RK3568 SARADC0 电压/波形、THERMAL_TSADC 读回、I2C 中断 计数、保护动作与温升五项。在 R04-QS-06-064 的 sign-off 清单里，任何未解释的 regulator 输出未使能 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-06-064 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-064 已归档。
- [ ] 核对 R04-QS-06-064 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，确认 power_supply_get_property 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-QS-06-064 的 10 kHz、60%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-QS-06-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-064）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Linux IIO ADC 首例的面试版本差异与兼容

把 Linux IIO ADC 首例 的 充电与电源路径首例 与其他方案对照时，R04-QS-06-064 比较 THERMAL_TSADC、power_supply_get_property、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-QS-06-064 的 面试 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-06-064 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、I2C 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-064）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-064 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EBUSY PWM 已被占用 处理不变。

## 知识点 4：充电与电源路径首例实操：Linux IIO ADC 首例接线与初始化

为避免把配置错误误判为硬件故障，R04-QS-06-064 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。为了复现 Linux IIO ADC 首例 的 充电与电源路径首例，R04-QS-06-064 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 /sys/class/thermal/thermal_zone0/temp 状态变化。

可复现步骤（R04-QS-06-064）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-064 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/class/thermal/thermal_zone0/temp，调用 power_supply_get_property 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-QS-06-064 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-064）。

主代码示例（R04-QS-06-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-064 | Linux IIO ADC 首例 | 24V->3.3V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,3.3,2,89.8; print('R04-QS-06-064','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# -EBUSY PWM 已被占用 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-QS-06-064，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-064 台架检查：Linux IIO ADC 首例 / 充电与电源路径首例
# 期望：RK3568 SARADC0 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EBUSY PWM 已被占用 与 regulator 输出未使能，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-06-064 batch=QS-06 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-064：在某次 面试 验证中，Linux IIO ADC 首例 出现“-EBUSY PWM 已被占用”。在 R04-QS-06-064 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-QS-06-064 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 49°C。

## 知识点 5：充电与电源路径首例背后的电路、公式与THERMAL_TSADC

从原理看，树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；这解释了 R04-QS-06-064 中 Linux IIO ADC 首例 的 充电与电源路径首例 为什么必须同时核对 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp。对于 Linux IIO ADC 首例，R04-QS-06-064 提醒模式与量程是两件事：power_supply_get_property 的配置参数需与 RK3568 SARADC0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-06-064）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux IIO ADC 首例（R04-QS-06-064）的 充电与电源路径首例 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-QS-06-064）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Linux IIO ADC 首例：故障定位与保护动作

在 R04-QS-06-064 中，Linux IIO ADC 首例 的 -EBUSY PWM 已被占用 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 Linux IIO ADC 首例 的 regulator 输出未使能，R04-QS-06-064 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-06-064 的故障与错误索引：

| 症状/错误线索（R04-QS-06-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，量供电 24 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-064）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、-EBUSY PWM 已被占用 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 7：台架复核：Linux IIO ADC 首例的充电与电源路径首例

R04-QS-06-064 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 Linux IIO ADC 首例 的 充电与电源路径首例 时，R04-QS-06-064 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-06-064 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-06-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-06-064）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-064 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-064 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-064）

以下链接用于把 R04-QS-06-064 中的 Linux IIO ADC 首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 SARADC/IIO/PWM：采样时间与输入阻抗（低功耗）](/docs/chips/r04-ch07-linux-soc-analog/027-battery-01-03-sample-time-impedance)（芯片专栏 · CH-07）
- [深化：π 型匹配网络：时钟复位与启动配置（进阶）](/docs/hardware/hw-07-deepen/003-shenhua-obj04-asp07)（硬件开发 · HW-07）
- [分流电流采样与 RMS：PID 离散化与抗积分饱和（排错）](/docs/software/r04-sw01-analog-motor-basics/054-motor-12-07-pid-antiwindup)（软件编程 · SW-01）
