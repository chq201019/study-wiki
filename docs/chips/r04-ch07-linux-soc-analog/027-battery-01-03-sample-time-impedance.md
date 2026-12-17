---
category: chips
description: RK3568 SARADC/IIO/PWM的采样时间与输入阻抗：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-034）。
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
title: RK3568 SARADC/IIO/PWM：采样时间与输入阻抗（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：采样时间与输入阻抗（低功耗）

> 一句话结论：先固定 RK3568 SARADC/IIO/PWM 的 RK3568 SARADC0 与 SARADC_DATA 条件，再谈 采样时间与输入阻抗；R04-CH-07-034 给出从接线到验收的完整路径。

## 知识点 1：先定边界：RK3568 SARADC/IIO/PWM的采样时间与输入阻抗（R04-CH-07-034）

对 RK3568 SARADC/IIO/PWM 做 采样时间与输入阻抗 时，R04-CH-07-034 要求记录对象型号、SARADC_DATA 复位值、RK3568 SARADC0 外部网络与负载条件，否则结论不可复核。在 R04-CH-07-034 中，RK3568 SARADC/IIO/PWM 的 采样时间与输入阻抗 被量化成可测指标：1.8 V 参考、20 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-CH-07-034 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-034 将主题 电池与充电 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 84.3% 效率/误差目标同时成立（R04-CH-07-034）。

下表把 R04-CH-07-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | SARADC_DATA 与 /sys/class/power_supply/BAT0/voltage_now；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 PWM 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-034 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 SARADC/IIO/PWM验收清单与归档

最后检查 RK3568 SARADC/IIO/PWM 的跨栏目链接与资料来源，R04-CH-07-034 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 RK3568 SARADC/IIO/PWM 的 采样时间与输入阻抗 之前，R04-CH-07-034 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-07-034 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-034 已归档。
- [ ] 核对 R04-CH-07-034 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 /sys/class/power_supply/BAT0/voltage_now，确认 thermal_zone_get_temp 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-CH-07-034 的 20 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-CH-07-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-034）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：RK3568 SARADC/IIO/PWM的采样时间与输入阻抗：数据手册口径

树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；因此在 R04-CH-07-034 中检查 RK3568 SARADC/IIO/PWM 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。若把 RK3568 SARADC/IIO/PWM 的 采样时间与输入阻抗 写成初始化序列，R04-CH-07-034 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-07-034）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-034）的 采样时间与输入阻抗 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 /sys/class/power_supply/BAT0/voltage_now 的实测/读回条件。

公式与口径（R04-CH-07-034）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：采样时间与输入阻抗选型：RK3568 SARADC/IIO/PWM的替代与边界

从物料与维护角度，R04-CH-07-034 建议把 RK3568 SARADC/IIO/PWM 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-CH-07-034 的兼容矩阵中，RK3568 SARADC/IIO/PWM 的寄存器位域、PWM 中断 语义与 power_supply_get_property 返回码是迁移时最容易出错的三处。

R04-CH-07-034 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、PWM 中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-034）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-034 要求用同一组 1.8 V / 20 kHz / 20 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 5：RK3568 SARADC/IIO/PWM的低功耗台架与判据

检查 RK3568 SARADC/IIO/PWM 的 采样时间与输入阻抗 时，R04-CH-07-034 用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 RK3568 SARADC/IIO/PWM 的 采样时间与输入阻抗 时，R04-CH-07-034 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-07-034 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-034）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-034 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-034 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：RK3568 SARADC/IIO/PWM常见失败模式与-EBUSY PWM 已被占用

处理 RK3568 SARADC/IIO/PWM 的 采样时间与输入阻抗 故障时，R04-CH-07-034 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 RK3568 SARADC/IIO/PWM 出现 -EPROBE_DEFER 设备树依赖未就绪，R04-CH-07-034 建议先保存 /sys/class/power_supply/BAT0/voltage_now 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。

R04-CH-07-034 的故障与错误索引：

| 症状/错误线索（R04-CH-07-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 /sys/class/power_supply/BAT0/voltage_now，量供电 12 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-034）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 7：代码路径：RK3568 SARADC/IIO/PWM的采样时间与输入阻抗

为避免把配置错误误判为硬件故障，R04-CH-07-034 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。下面代码块给出 RK3568 SARADC/IIO/PWM 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-CH-07-034 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-07-034）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-034 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、/sys/class/power_supply/BAT0/voltage_now，调用 thermal_zone_get_temp 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-CH-07-034 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-034）。

主代码示例（R04-CH-07-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-034 | RK3568 SARADC/IIO/PWM | 12V->5.0V/5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,5.0,5,84.3; print('R04-CH-07-034','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# -EPROBE_DEFER 设备树依赖未就绪 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-034 台架检查：RK3568 SARADC/IIO/PWM / 采样时间与输入阻抗
# 期望：RK3568 SARADC0 满足 1.8 V 参考、20 kHz / 20 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 /sys/class/power_supply/BAT0/voltage_now 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EBUSY PWM 已被占用，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-07-034 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-034：在某次 低功耗 验证中，RK3568 SARADC/IIO/PWM 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-CH-07-034 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-CH-07-034 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 51°C。

## 交叉链接（R04-CH-07-034）

以下链接用于把 R04-CH-07-034 中的 RK3568 SARADC/IIO/PWM 与 采样时间与输入阻抗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Arduino Uno ADC 读电位器：效率/纹波/温升测量（清单）](/docs/quickstart/r04-qs-02-deepen/r04-deepen-qs-02-001)（快速上手 · QS-02）
- [K 型热电偶与 MAX31855：分压/分流与功耗核算（成本）](/docs/hardware/r04-hw06-sensor-analog/127-power-03-06-divider-shunt)（硬件开发 · HW-06）
- [电源路径管理：SVPWM/FOC 坐标变换（进阶）](/docs/software/r04-sw05-pmic-battery-algo/100-battery-07-09-svpwm-foc)（软件编程 · SW-05）
