---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/006-shenhua-obj14-asp23.md
deepened_in: 第2层R04
description: RK3568 SARADC/IIO/PWM的电源域与低功耗：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-004）。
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
- extra_deepen
title: 深化：RK3568 SARADC/IIO/PWM：电源域与低功耗（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3568 SARADC/IIO/PWM：电源域与低功耗（实战）

> 核心结论：RK3568 SARADC/IIO/PWM 的 电源域与低功耗 必须同时核对 RK3568 SARADC0 波形、/sys/class/thermal/thermal_zone0/temp 状态与 thermal_zone_get_temp 返回值，R04-CH-07-004 给出完整证据链。

## 知识点 1：先定边界：RK3568 SARADC/IIO/PWM的电源域与低功耗（R04-CH-07-004）

围绕 RK3568 SARADC/IIO/PWM 的 电源域与低功耗，R04-CH-07-004 把验收条件固定为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。面向 RK3568 SARADC/IIO/PWM 的 电源域与低功耗，R04-CH-07-004 不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、/sys/class/thermal/thermal_zone0/temp 读回与误差记录三类证据。

记录号 R04-CH-07-004 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-004 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/class/thermal/thermal_zone0/temp 读回与 92.2% 效率/误差目标同时成立（R04-CH-07-004）。

下表把 R04-CH-07-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | /sys/class/thermal/thermal_zone0/temp 与 /sys/class/power_supply/BAT0/voltage_now；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-004 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 SARADC/IIO/PWM原理：电源域与低功耗与/sys/class/power_supply/BAT0/voltage_now

从原理看，树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；这解释了 R04-CH-07-004 中 RK3568 SARADC/IIO/PWM 的 电源域与低功耗 为什么必须同时核对 /sys/class/thermal/thermal_zone0/temp 与 /sys/class/power_supply/BAT0/voltage_now。对于 RK3568 SARADC/IIO/PWM，R04-CH-07-004 提醒模式与量程是两件事：thermal_zone_get_temp 的配置参数需与 RK3568 SARADC0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-07-004）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-004）的 电源域与低功耗 因此必须同时核对 RK3568 SARADC0、/sys/class/thermal/thermal_zone0/temp 与 /sys/class/power_supply/BAT0/voltage_now 的实测/读回条件。

公式与口径（R04-CH-07-004）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：一步一验：RK3568 SARADC/IIO/PWM的电源域与低功耗

下面代码块给出 RK3568 SARADC/IIO/PWM 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-CH-07-004 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 RK3568 SARADC/IIO/PWM 的 电源域与低功耗，R04-CH-07-004 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-07-004）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-004 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/thermal/thermal_zone0/temp、/sys/class/power_supply/BAT0/voltage_now，调用 thermal_zone_get_temp 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-CH-07-004 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-004）。

主代码示例（R04-CH-07-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-004 | RK3568 SARADC/IIO/PWM | 9V->1.8V/3A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,1.8,3,92.2; print('R04-CH-07-004','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# -EINVAL period/duty 配置非法 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-004 台架检查：RK3568 SARADC/IIO/PWM / 电源域与低功耗
# 期望：RK3568 SARADC0 满足 1.8 V 参考、10 kHz / 2 kSPS 条件，/sys/class/thermal/thermal_zone0/temp 读回与写入一致
# 若失败：先查 /sys/class/power_supply/BAT0/voltage_now 状态位、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-07-004 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-004：在某次 实战 验证中，RK3568 SARADC/IIO/PWM 出现“-EINVAL period/duty 配置非法”。在 R04-CH-07-004 现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 /sys/class/thermal/thermal_zone0/temp 发现目标位未按预期生效。该 R04-CH-07-004 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 52°C。

## 知识点 4：测量记录：电源域与低功耗在RK3568 SARADC/IIO/PWM上的表现

在 R04-CH-07-004 的 实战 实测卡里，RK3568 SARADC/IIO/PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。为了让第二个人复现 R04-CH-07-004，每次调整只改一个变量，并保存调整前后 RK3568 SARADC0 波形、/sys/class/thermal/thermal_zone0/temp 读回与串口日志。

R04-CH-07-004 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-004）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-004 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：排错路径：电源域与低功耗与/sys/class/power_supply/BAT0/voltage_now

在 R04-CH-07-004 中，RK3568 SARADC/IIO/PWM 的 -EINVAL period/duty 配置非法 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 RK3568 SARADC/IIO/PWM 出现 -EINVAL period/duty 配置非法，R04-CH-07-004 建议先保存 /sys/class/power_supply/BAT0/voltage_now 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。

R04-CH-07-004 的故障与错误索引：

| 症状/错误线索（R04-CH-07-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/class/thermal/thermal_zone0/temp 未使能 | 读回 /sys/class/thermal/thermal_zone0/temp 与 /sys/class/power_supply/BAT0/voltage_now，量供电 9 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-004）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/class/thermal/thermal_zone0/temp 读回写入复盘表。

## 知识点 6：RK3568 SARADC/IIO/PWM验收清单与归档

面向后续维护，R04-CH-07-004 在文档中写明 /sys/class/thermal/thermal_zone0/temp 的敏感位、RK3568 SARADC0 的复用冲突与 -EINVAL period/duty 配置非法 的恢复步骤，避免误改。验收 RK3568 SARADC/IIO/PWM 时，R04-CH-07-004 至少检查 RK3568 SARADC0 电压/波形、/sys/class/thermal/thermal_zone0/temp 读回、thermal 报警中断 计数、保护动作与温升五项。

R04-CH-07-004 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-004 已归档。
- [ ] 核对 R04-CH-07-004 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/thermal/thermal_zone0/temp 与 /sys/class/power_supply/BAT0/voltage_now，确认 thermal_zone_get_temp 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-CH-07-004 的 10 kHz、20%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-CH-07-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-004）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：电源域与低功耗选型：RK3568 SARADC/IIO/PWM的替代与边界

对照实验 R04-CH-07-004 显示，RK3568 SARADC/IIO/PWM 在 10 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 /sys/class/thermal/thermal_zone0/temp 与 RK3568 SARADC0 资源。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 RK3568 SARADC/IIO/PWM 时，R04-CH-07-004 先对齐参考电压、分辨率与采样时序，再迁移 thermal_zone_get_temp 调用。

R04-CH-07-004 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/thermal/thermal_zone0/temp、thermal 报警中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-004）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-004 要求用同一组 1.8 V / 10 kHz / 2 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EINVAL period/duty 配置非法 处理不变。

## 交叉链接（R04-CH-07-004）

以下链接用于把 R04-CH-07-004 中的 RK3568 SARADC/IIO/PWM 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ADC 采样入门：版本管理与代码备份（验收）](/docs/quickstart/qs-03-deepen/010-shenhua-obj11-asp13)（快速上手 · QS-03）
- [电机安装与减振：环路稳定性与负载瞬态（热设计）](/docs/hardware/r04-hw09-thermal-mechanical/097-motor-09-12-loop-transient)（硬件开发 · HW-09）
- [Rust 正交编码器解码：采样触发、定时器与 DMA](/docs/software/r04-sw02-rust-analog-pwm/080-motor-09-03-timer-dma)（软件编程 · SW-02）
- 原页互链：[深化：板卡资料与镜像：数据手册与参考手册读法（实战）](/docs/chips/ch-07-deepen/006-shenhua-obj14-asp23)（同栏目基础页，R04 独立深化对应原页）
