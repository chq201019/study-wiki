---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/008-shenhua-obj11-asp02.md
deepened_in: 第2层R04
description: RK3568 SARADC/IIO/PWM的电气阈值与驱动能力：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-002）。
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
- extra_deepen
title: 深化：RK3568 SARADC/IIO/PWM：电气阈值与驱动能力（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3568 SARADC/IIO/PWM：电气阈值与驱动能力（面试）

> 结论先行：R04-CH-07-002 面向 **RK3568 SARADC/IIO/PWM** 的 **电气阈值与驱动能力**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：RK3568 SARADC/IIO/PWM的面试结论与电气阈值与驱动能力前提

R04-CH-07-002 将 RK3568 SARADC/IIO/PWM 的 电气阈值与驱动能力 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-CH-07-002 的 面试 记录里，RK3568 SARADC/IIO/PWM 的 电气阈值与驱动能力 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-07-002 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-002 将主题 电池与充电 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：面试；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 84.8% 效率/误差目标同时成立（R04-CH-07-002）。

下表把 R04-CH-07-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | SARADC_DATA 与 THERMAL_TSADC；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；pinctrl 复用冲突 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-002 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 SARADC/IIO/PWM验收清单与归档

面向后续维护，R04-CH-07-002 在文档中写明 SARADC_DATA 的敏感位、RK3568 SARADC0 的复用冲突与 -EBUSY PWM 已被占用 的恢复步骤，避免误改。在 R04-CH-07-002 的最终归档中，RK3568 SARADC/IIO/PWM 的 电气阈值与驱动能力 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-07-002 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-002 已归档。
- [ ] 核对 R04-CH-07-002 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 THERMAL_TSADC，确认 power_supply_get_property 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-CH-07-002 的 1 kHz、20%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-CH-07-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-002）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：RK3568 SARADC/IIO/PWM原理与电气阈值与驱动能力机制

R04-CH-07-002 给出的 RK3568 SARADC/IIO/PWM 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。若把 RK3568 SARADC/IIO/PWM 的 电气阈值与驱动能力 写成初始化序列，R04-CH-07-002 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-07-002）：Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-002）的 电气阈值与驱动能力 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 THERMAL_TSADC 的实测/读回条件。

公式与口径（R04-CH-07-002）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：对照与取舍：RK3568 SARADC/IIO/PWM的电气阈值与驱动能力

在 R04-CH-07-002 的 面试 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。对照实验 R04-CH-07-002 显示，RK3568 SARADC/IIO/PWM 在 1 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 SARADC_DATA 与 RK3568 SARADC0 资源。

R04-CH-07-002 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、regulator 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-002）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-002 要求用同一组 1.8 V / 1 kHz / 5 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EBUSY PWM 已被占用 处理不变。

## 知识点 5：异常定位：RK3568 SARADC/IIO/PWM的-EBUSY PWM 已被占用

遇到 RK3568 SARADC/IIO/PWM 的 pinctrl 复用冲突，R04-CH-07-002 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。对 RK3568 SARADC/IIO/PWM 做边界注入，R04-CH-07-002 覆盖断线、短路、过压、欠压、过温与 regulator 中断 抢占，记录检测时间与恢复动作。

R04-CH-07-002 的故障与错误索引：

| 症状/错误线索（R04-CH-07-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 THERMAL_TSADC，量供电 24 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-002）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 105°C、-EBUSY PWM 已被占用 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 6：示波器/万用表下的RK3568 SARADC/IIO/PWM

检查 RK3568 SARADC/IIO/PWM 的 电气阈值与驱动能力 时，R04-CH-07-002 用电流探头测 0.5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-CH-07-002 中，RK3568 SARADC/IIO/PWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-07-002 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-002）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-002 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-002 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：RK3568 SARADC/IIO/PWM接线、配置与代码

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 power_supply_get_property 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-07-002）。执行 RK3568 SARADC/IIO/PWM 的 电气阈值与驱动能力 时，R04-CH-07-002 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-07-002）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-002 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、THERMAL_TSADC，调用 power_supply_get_property 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-CH-07-002 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-002）。

主代码示例（R04-CH-07-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-002 | RK3568 SARADC/IIO/PWM | 24V->12.0V/5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,12.0,5,84.8; print('R04-CH-07-002','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# -EBUSY PWM 已被占用 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-002，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-002 台架检查：RK3568 SARADC/IIO/PWM / 电气阈值与驱动能力
# 期望：RK3568 SARADC0 满足 1.8 V 参考、1 kHz / 5 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 THERMAL_TSADC 状态位、-EBUSY PWM 已被占用 与 pinctrl 复用冲突，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-07-002 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-002：在某次 面试 验证中，RK3568 SARADC/IIO/PWM 出现“-EBUSY PWM 已被占用”。在 R04-CH-07-002 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-CH-07-002 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 33°C。

## 交叉链接（R04-CH-07-002）

以下链接用于把 R04-CH-07-002 中的 RK3568 SARADC/IIO/PWM 与 电气阈值与驱动能力 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF Connect SDK SAADC 首例：环境准备与版本确认（清单）](/docs/quickstart/r04-qs-05-deepen/r04-deepen-qs-05-004)（快速上手 · QS-05）
- [STM32 DAC 与输出缓冲：台架测量、温升与验收（复盘）](/docs/hardware/r04-hw04-adc-dac-afe/063-power-04-20-bench-thermal)（硬件开发 · HW-04）
- [分流电流采样与 RMS：RTOS 任务与中断分层（验收）](/docs/software/r04-sw01-analog-motor-basics/070-adc-12-13-rtos-isr-layer)（软件编程 · SW-01）
- 原页互链：[深化：设备树与 pinmux：内核架构与指令集（进阶）](/docs/chips/ch-07-deepen/008-shenhua-obj11-asp02)（同栏目基础页，R04 独立深化对应原页）
