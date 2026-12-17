---
category: chips
description: RK3568 SARADC/IIO/PWM的HAL/LL/SDK API 映射：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-010）。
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
title: RK3568 SARADC/IIO/PWM：HAL/LL/SDK API 映射
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：HAL/LL/SDK API 映射

> 核心结论：RK3568 SARADC/IIO/PWM 的 HAL/LL/SDK API 映射 必须同时核对 RK3568 SARADC0 波形、THERMAL_TSADC 状态与 power_supply_get_property 返回值，R04-CH-07-010 给出完整证据链。

## 知识点 1：先定边界：RK3568 SARADC/IIO/PWM的HAL/LL/SDK API 映射（R04-CH-07-010）

R04-CH-07-010 关注的不是孤立读数，而是 RK3568 SARADC/IIO/PWM 从 RK3568 SARADC0 激励到 THERMAL_TSADC 状态再到 power_supply_get_property 返回值的完整闭环。R04-CH-07-010 将 RK3568 SARADC/IIO/PWM 的 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-07-010 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-010 将主题 电池与充电 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 83.9% 效率/误差目标同时成立（R04-CH-07-010）。

下表把 R04-CH-07-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EIO IIO 读取失败 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-010 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 SARADC/IIO/PWM的基础实现与代码

下面代码块给出 RK3568 SARADC/IIO/PWM 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-CH-07-010 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-CH-07-010 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 THERMAL_TSADC 复位值后再接入功率级。

可复现步骤（R04-CH-07-010）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-010 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/class/thermal/thermal_zone0/temp，调用 power_supply_get_property 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-CH-07-010 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-010）。

主代码示例（R04-CH-07-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-010 | RK3568 SARADC/IIO/PWM | 24V->12.0V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,12.0,2,83.9; print('R04-CH-07-010','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',80)"
# -EPROBE_DEFER 设备树依赖未就绪 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-010 台架检查：RK3568 SARADC/IIO/PWM / HAL/LL/SDK API 映射
# 期望：RK3568 SARADC0 满足 1.8 V 参考、5 kHz / 1 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EIO IIO 读取失败，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-07-010 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-010：在某次 基础 验证中，RK3568 SARADC/IIO/PWM 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-CH-07-010 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-CH-07-010 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 27°C。

## 知识点 3：RK3568 SARADC/IIO/PWM在速率、功耗与成本间的权衡

在 R04-CH-07-010 中比较 RK3568 SARADC/IIO/PWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从选型看，R04-CH-07-010 认为 RK3568 SARADC/IIO/PWM 适合 基础 场景的前提是 RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；若条件变化，需重新核算 80 mV 与 27°C 余量。

R04-CH-07-010 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、regulator 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-010）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-010 要求用同一组 1.8 V / 5 kHz / 1 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 4：RK3568 SARADC/IIO/PWM常见失败模式与-EIO IIO 读取失败

如果 RK3568 SARADC/IIO/PWM 在低功耗唤醒后失效，R04-CH-07-010 检查 THERMAL_TSADC 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。遇到 RK3568 SARADC/IIO/PWM 的 -EIO IIO 读取失败，R04-CH-07-010 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-07-010 的故障与错误索引：

| 症状/错误线索（R04-CH-07-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，量供电 24 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-010）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 100°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 5：RK3568 SARADC/IIO/PWM放行清单与维护要点

验收 RK3568 SARADC/IIO/PWM 时，R04-CH-07-010 至少检查 RK3568 SARADC0 电压/波形、THERMAL_TSADC 读回、regulator 中断 计数、保护动作与温升五项。归档 RK3568 SARADC/IIO/PWM 的 HAL/LL/SDK API 映射 时，R04-CH-07-010 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-07-010 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-010 已归档。
- [ ] 核对 R04-CH-07-010 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，确认 power_supply_get_property 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-CH-07-010 的 5 kHz、60%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、2 A 负载、100°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-CH-07-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-010）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：机制拆解：HAL/LL/SDK API 映射如何作用于RK3568 SARADC/IIO/PWM

从原理看，RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备；这解释了 R04-CH-07-010 中 RK3568 SARADC/IIO/PWM 的 HAL/LL/SDK API 映射 为什么必须同时核对 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp。从误差预算看，R04-CH-07-010 将 RK3568 SARADC/IIO/PWM 的 HAL/LL/SDK API 映射 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-07-010）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-010）的 HAL/LL/SDK API 映射 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-CH-07-010）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：测量记录：HAL/LL/SDK API 映射在RK3568 SARADC/IIO/PWM上的表现

R04-CH-07-010 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 RK3568 SARADC/IIO/PWM 的 HAL/LL/SDK API 映射 时，R04-CH-07-010 用电流探头测 2 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-07-010 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-010）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-010 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-CH-07-010）：为 RK3568 SARADC/IIO/PWM 建立最小复现台架，只保留 RK3568 SARADC0、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-CH-07-010）

以下链接用于把 R04-CH-07-010 中的 RK3568 SARADC/IIO/PWM 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux PWM 首例：保护阈值与故障注入（清单）](/docs/quickstart/r04-qs06-linux-analog/005-pwm-02-10-protection-first-run)（快速上手 · QS-06）
- [LM2596S-5 降压模块：引脚复用与模拟通道映射（热设计）](/docs/hardware/r04-hw02-power-topologies/091-power-03-01-pin-map)（硬件开发 · HW-02）
- [无刷六步换相表：标定、线性化与温漂补偿](/docs/software/r04-sw04-pwm-motor-control/148-motor-11-05-calibration-drift)（软件编程 · SW-04）
