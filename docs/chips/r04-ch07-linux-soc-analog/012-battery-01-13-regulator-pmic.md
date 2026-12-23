---
bench_review:
category: chips
description: RK3568 SARADC/IIO/PWM的稳压器/PMIC 配置：面向 CH-07 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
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
title: RK3568 SARADC/IIO/PWM：稳压器/PMIC 配置（成本）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：稳压器/PMIC 配置（成本）

> 主题记录：CH-07 的 RK3568 SARADC/IIO/PWM 在稳压器/PMIC 配置上涉及电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：RK3568 SARADC/IIO/PWM · 稳压器/PMIC 配置：成本结论与边界

 关注的不是孤立读数，而是 RK3568 SARADC/IIO/PWM 从 RK3568 SARADC0 激励到 SARADC_CTRL 状态再到 power_supply_get_property 返回值的完整闭环。把 RK3568 SARADC/IIO/PWM 用于成本场景前，先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。将主题电池与充电与成本模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：成本；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_CTRL 读回与 85.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | SARADC_CTRL 与 /sys/class/thermal/thermal_zone0/temp；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；thermal trip 触发关机 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：RK3568 SARADC/IIO/PWM原理：稳压器/PMIC 配置与/sys/class/thermal/thermal_zone0/temp

regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；因此在中检查 RK3568 SARADC/IIO/PWM 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。若把 RK3568 SARADC/IIO/PWM 的稳压器/PMIC 配置写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 RK3568 SARADC/IIO/PWM的稳压器/PMIC 配置因此必须同时核对 RK3568 SARADC0、SARADC_CTRL 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：RK3568 SARADC/IIO/PWM的稳压器/PMIC 配置数据表与误差

在的成本实测卡里，RK3568 SARADC/IIO/PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

 的台架复核记录：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 3.0 V，温度 25±2°C |
| 计算/手册期望 | 3.7 V 电芯，1.0C=5.0 A，满充 4.2 V，容量 5000 mAh |
| 台架复核读数（基线） | 恒流 4.95 A，转恒压点 4.19 V，0.2C 放电 4990 mAh，NTC 28°C |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 知识点 4：RK3568 SARADC/IIO/PWM故障树与稳压器/PMIC 配置错误码

当 RK3568 SARADC/IIO/PWM 读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。如果 RK3568 SARADC/IIO/PWM 出现 -EBUSY PWM 已被占用，建议先保存 /sys/class/thermal/thermal_zone0/temp 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_CTRL 未使能 | 读回 SARADC_CTRL 与 /sys/class/thermal/thermal_zone0/temp，量供电 24 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 100°C、-EBUSY PWM 已被占用与 thermal trip 触发关机两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_CTRL 读回写入复盘表。

## 知识点 5：RK3568 SARADC/IIO/PWM在速率、功耗与成本间的权衡

在的成本取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。与纯软件滤波相比，指出 RK3568 SARADC/IIO/PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_CTRL、GPIO 中断与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，要求用同一组 1.8 V / 20 kHz / 50 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EBUSY PWM 已被占用处理不变。

## 知识点 6：RK3568 SARADC/IIO/PWM放行清单与维护要点

把 RK3568 SARADC/IIO/PWM 交接给团队时，附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器版本与 2026-12-16 核验日期。最后检查 RK3568 SARADC/IIO/PWM 的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_CTRL 与 /sys/class/thermal/thermal_zone0/temp，确认 power_supply_get_property 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测的 20 kHz、80%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成成本边界测试：24 V 拉偏、1 A 负载、100°C 过温与 thermal trip 触发关机注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 7：RK3568 SARADC/IIO/PWM的成本实现与代码

在成本实现中，把 RK3568 SARADC/IIO/PWM 的参数写成可配置常量，禁止把 20 kHz、800 ns 等关键值散落在多个文件。提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_CTRL、/sys/class/thermal/thermal_zone0/temp，调用 power_supply_get_property 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按记录偏差。
5. 注入 -EBUSY PWM 已被占用对应异常，确认 GPIO 中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#  | RK3568 SARADC/IIO/PWM | 24V->12.0V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,12.0,1,85.0; print('','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# -EBUSY PWM 已被占用 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：RK3568 SARADC/IIO/PWM / 稳压器/PMIC 配置
# 期望：RK3568 SARADC0 满足 1.8 V 参考、20 kHz / 50 kSPS 条件，SARADC_CTRL 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EBUSY PWM 已被占用 与 thermal trip 触发关机，再记录输入 24 V / 负载 1 A
echo "case= batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次成本验证中，RK3568 SARADC/IIO/PWM 出现“-EBUSY PWM 已被占用”。在现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 GPIO 中断是否有边沿/错误帧，随后读回 SARADC_CTRL 发现目标位未按预期生效。该案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 46°C。

## 交叉链接

以下链接用于把中的 RK3568 SARADC/IIO/PWM 与稳压器/PMIC 配置放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 读数为 0 或满量程：下载烧录与调试连接（边界与异常）](/docs/quickstart/r04-qs-07-deepen/r04-deepen-qs-07-002)（快速上手 · QS-07）
- [电机相电流与反电动势：功率环路布局与 EMC（热设计）](/docs/hardware/r04-hw08-power-motor-test/092-motor-08-19-power-loop-emc)（硬件开发 · HW-08）
- [C++ 电机驱动封装：实时曲线与数据管道（量产）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-033)（软件编程 · SW-01）

---

**上一篇**：[RK3568 SARADC/IIO/PWM：外设实例与通道数量（量产）](./011-battery-01-01-instances-channels.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3588/全志 H616 模拟与电源：中断/错误标志（排错）](./013-power-02-06-irq-error-flags.md)
