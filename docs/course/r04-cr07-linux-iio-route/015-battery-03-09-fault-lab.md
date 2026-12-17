---
category: course
description: Linux thermal/regulator的故障模拟与排错：面向 CR-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CR-07-015）。
round: R04
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料（核验日期 2026-12-16）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- course
- cr-07
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/course
- new
title: Linux thermal/regulator：故障模拟与排错（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator：故障模拟与排错（复盘）

> 主题记录 R04-CR-07-015：CR-07 的 Linux thermal/regulator 在 故障模拟与排错 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Linux thermal/regulator的复盘结论与故障模拟与排错前提

如果只保留一条关于 Linux thermal/regulator 的结论，R04-CR-07-015 认为是先把 VBAT/电池 的物理条件量清楚，再读回 电池电压，不要直接在软件里反复改参数。R04-CR-07-015 关注的不是孤立读数，而是 Linux thermal/regulator 从 VBAT/电池 激励到 电池电压 状态再到 采集记录 返回值的完整闭环。

记录号 R04-CR-07-015 中，本页对象「Linux thermal/regulator」在 CR-07 的关键约束为：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe。R04-CR-07-015 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator（CR-07 / 电池与充电）。
- 目标模式：复盘；主参考：课程实验台架与学习环境。
- 核心判据：VBAT/电池 波形、电池电压 读回与 93.9% 效率/误差目标同时成立（R04-CR-07-015）。

下表把 R04-CR-07-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator（CR-07）：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | 电池电压 与 电源电压；接口调用 采集记录 / 复盘归档 |
| F4 引脚/通道 | VBAT/电池；中断/事件 过流保护中断 |
| F5 异常与边界 | 参考电压选错；示波器探头衰减设错 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪；记录号 R04-CR-07-015 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Linux thermal/regulator的故障模拟与排错

归档 Linux thermal/regulator 的 故障模拟与排错 时，R04-CR-07-015 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。对 Linux thermal/regulator 的 故障模拟与排错 做复盘，R04-CR-07-015 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CR-07-015 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）与记录号 R04-CR-07-015 已归档。
- [ ] 核对 R04-CR-07-015 的 VBAT/电池 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 电池电压 与 电源电压，确认 采集记录 调用成功且无 参考电压选错。
- [ ] 用示波器/万用表实测 R04-CR-07-015 的 25 kHz、70%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 示波器探头衰减设错 注入。
- [ ] 保存 R04-CR-07-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CR-07-015）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：异常定位：Linux thermal/regulator的参考电压选错

在 R04-CR-07-015 中，Linux thermal/regulator 的 参考电压选错 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。对 Linux thermal/regulator 做边界注入，R04-CR-07-015 覆盖断线、短路、过压、欠压、过温与 过流保护中断 抢占，记录检测时间与恢复动作。

R04-CR-07-015 的故障与错误索引：

| 症状/错误线索（R04-CR-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/电池 复用、时钟门控、电池电压 未使能 | 读回 电池电压 与 电源电压，量供电 12 V | 按初始化顺序修复并回归 |
| 参考电压选错 | 标志未清/模式不匹配/外围过载 | 查 过流保护中断 计数与 VBAT/电池 波形 | 清标志、降额或重配 |
| 示波器探头衰减设错 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CR-07-015）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、参考电压选错 与 示波器探头衰减设错 两类异常；每次只改一个变量，并把修复前后 VBAT/电池 波形与 电池电压 读回写入复盘表。

## 知识点 4：从电池电压到采集记录：Linux thermal/regulator配置

在 R04-CR-07-015 的 复盘 版本里，参数按 12 V 输入、5.0 V 输出、1 A 负载写入，并在串口输出中打印实际读数。接线前在 R04-CR-07-015 中用万用表确认 12 V 电源极性、共地与 VBAT/电池 无短路，再上电执行 采集记录 初始化。

可复现步骤（R04-CR-07-015）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）版本与目标型号，记录 R04-CR-07-015 的 CR-07 基线。
2. 核对 VBAT/电池 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 电池电压、电源电压，调用 采集记录 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 VBAT/电池 波形与 复盘归档 输出，按 R04-CR-07-015 记录偏差。
5. 注入 参考电压选错 对应异常，确认 过流保护中断 计数、保护动作与恢复时间符合本页故障树（R04-CR-07-015）。

主代码示例（R04-CR-07-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-CR-07-015 | Linux thermal/regulator | 实验记录 CR-07
import statistics
vin, vout, iout = 12, 5.0, 1
points = [512, 513, 511, 512, 514]
raw = statistics.mean(points)
mv = raw * 3.3 / 4095 * 1000
print("R04-CR-07-015", "obj", "Linux thermal/regulator")
print("raw_mean", raw, "mv", round(mv, 2), "lsb_mv", round(3.3*1000/4095, 3))
print("pout_W", vout*iout, "target_eff_%", 93.9, "dead_ns", 800, "check 参考电压选错")
```

配套台架检查命令（R04-CR-07-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CR-07-015 台架检查：Linux thermal/regulator / 故障模拟与排错
# 期望：VBAT/电池 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，电池电压 读回与写入一致
# 若失败：先查 电源电压 状态位、参考电压选错 与 示波器探头衰减设错，再记录输入 12 V / 负载 1 A
echo "case=R04-CR-07-015 batch=CR-07 topic=battery pin=VBAT/电池 tool=开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪"
```


案例记录 R04-CR-07-015：在某次 复盘 验证中，Linux thermal/regulator 出现“参考电压选错”。在 R04-CR-07-015 现场，工程师先测量 12 V 供电与 VBAT/电池 对地阻抗，再用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 观察 过流保护中断 是否有边沿/错误帧，随后读回 电池电压 发现目标位未按预期生效。该 R04-CR-07-015 案例的根因是初始化顺序与 采集记录 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 23°C。

## 知识点 5：Linux thermal/regulator的复盘版本差异与兼容

从物料与维护角度，R04-CR-07-015 建议把 Linux thermal/regulator 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-CR-07-015 的 复盘 取舍中，优先保证 VBAT/电池 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CR-07-015 的跨平台与替代方案对照：

| 对照维度（R04-CR-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 采集记录 + VBAT/电池 | 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电池电压、过流保护中断 与 复盘归档 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CR-07-015）：本页所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/电池 后，R04-CR-07-015 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 采集记录 行为与 参考电压选错 处理不变。

## 知识点 6：Linux thermal/regulator原理与故障模拟与排错机制

R04-CR-07-015 给出的 Linux thermal/regulator 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 2 kSPS 与 25 kHz 核算。从误差预算看，R04-CR-07-015 将 Linux thermal/regulator 的 故障模拟与排错 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CR-07-015）：分压公式 Vout=Vin×R2/(R1+R2) 需同时考虑 ADC 输入阻抗与 RC 滤波时间常数。本页对象 Linux thermal/regulator（R04-CR-07-015）的 故障模拟与排错 因此必须同时核对 VBAT/电池、电池电压 与 电源电压 的实测/读回条件。

公式与口径（R04-CR-07-015）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：示波器/万用表下的Linux thermal/regulator

验收 Linux thermal/regulator 的 故障模拟与排错 时，R04-CR-07-015 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R04-CR-07-015 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CR-07-015 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CR-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CR-07-015）：calculated。本页表格中的期望值按 CR-07 对象说明与公式计算，在 R04-CR-07-015 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 复核；若 R04-CR-07-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CR-07-015）

以下链接用于把 R04-CR-07-015 中的 Linux thermal/regulator 与 故障模拟与排错 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [P-MOS 反接保护：RC/磁珠/滤波与去耦（低功耗）](/docs/hardware/r04-hw07-power-motor-protection/148-power-04-08-filter-decouple)（硬件开发 · HW-07）
- [深化：HAL 分层设计：版本迁移与兼容策略（验收）](/docs/software/sw-06-deepen/011-shenhua-obj09-asp30)（软件编程 · SW-06）
- [GD32F303 ADC 与高级定时器：引脚复用与冲突（安全）](/docs/chips/r04-ch06-riscv-domestic-analog/020-pwm-01-18-pinmux-conflict)（芯片专栏 · CH-06）
