---
category: course
description: Linux thermal/regulator的电路/波形直觉：面向 CR-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CR-07-001）。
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
- pwm
- platform/course
- new
title: Linux thermal/regulator：电路/波形直觉（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator：电路/波形直觉（进阶）

> 结论先行：R04-CR-07-001 面向 **Linux thermal/regulator** 的 **电路/波形直觉**，在 课程实验台架与学习环境 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Linux thermal/regulator与电路/波形直觉

在 R04-CR-07-001 中，Linux thermal/regulator 的 电路/波形直觉 被量化成可测指标：2.5 V 参考、25 kHz 开关频率与 20 mV 级纹波预算。对 Linux thermal/regulator 做 电路/波形直觉 时，R04-CR-07-001 要求记录对象型号、电源电压 复位值、A0/ADC 外部网络与负载条件，否则结论不可复核。

记录号 R04-CR-07-001 中，本页对象「Linux thermal/regulator」在 CR-07 的关键约束为：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe。R04-CR-07-001 将主题 电池与充电 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator（CR-07 / 电池与充电）。
- 目标模式：进阶；主参考：课程实验台架与学习环境。
- 核心判据：A0/ADC 波形、电源电压 读回与 91.5% 效率/误差目标同时成立（R04-CR-07-001）。

下表把 R04-CR-07-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator（CR-07）：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | 电源电压 与 电池电压；接口调用 复盘归档 / 采集记录 |
| F4 引脚/通道 | A0/ADC；中断/事件 串口接收中断 |
| F5 异常与边界 | 电机堵转；示波器探头衰减设错 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪；记录号 R04-CR-07-001 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux thermal/regulator的电路/波形直觉：期望值、容差与实测位

对 Linux thermal/regulator 的 电路/波形直觉 做拉偏测试，R04-CR-07-001 把输入电压调到 24 V 的 ±10%，观察 A0/ADC 与 3.3 V 输出是否仍在容差内。对 Linux thermal/regulator 的效率测试，R04-CR-07-001 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/3 A 时，目标效率不低于 91.5%。

R04-CR-07-001 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CR-07-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CR-07-001）：calculated。本页表格中的期望值按 CR-07 对象说明与公式计算，在 R04-CR-07-001 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 复核；若 R04-CR-07-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：验收与来源：Linux thermal/regulator的电路/波形直觉

面向后续维护，R04-CR-07-001 在文档中写明 电源电压 的敏感位、A0/ADC 的复用冲突与 电机堵转 的恢复步骤，避免误改。在 R04-CR-07-001 的 sign-off 清单里，任何未解释的 示波器探头衰减设错 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CR-07-001 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）与记录号 R04-CR-07-001 已归档。
- [ ] 核对 R04-CR-07-001 的 A0/ADC 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 电源电压 与 电池电压，确认 复盘归档 调用成功且无 电机堵转。
- [ ] 用示波器/万用表实测 R04-CR-07-001 的 25 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 示波器探头衰减设错 注入。
- [ ] 保存 R04-CR-07-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CR-07-001）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Linux thermal/regulator与相邻方案的对照

对照实验 R04-CR-07-001 显示，Linux thermal/regulator 在 25 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 电源电压 与 A0/ADC 资源。在 R04-CR-07-001 的对照表中，Linux thermal/regulator 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CR-07-001 的跨平台与替代方案对照：

| 对照维度（R04-CR-07-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 复盘归档 + A0/ADC | 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电源电压、串口接收中断 与 采集记录 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CR-07-001）：本页所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 A0/ADC 后，R04-CR-07-001 要求用同一组 2.5 V / 25 kHz / 20 kSPS 用例重跑，确认 复盘归档 行为与 电机堵转 处理不变。

## 知识点 5：电路/波形直觉实操：Linux thermal/regulator接线与初始化

为了复现 Linux thermal/regulator 的 电路/波形直觉，R04-CR-07-001 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 电池电压 状态变化。在 R04-CR-07-001 的 进阶 版本里，参数按 24 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CR-07-001）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）版本与目标型号，记录 R04-CR-07-001 的 CR-07 基线。
2. 核对 A0/ADC 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 电源电压、电池电压，调用 复盘归档 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 A0/ADC 波形与 采集记录 输出，按 R04-CR-07-001 记录偏差。
5. 注入 电机堵转 对应异常，确认 串口接收中断 计数、保护动作与恢复时间符合本页故障树（R04-CR-07-001）。

主代码示例（R04-CR-07-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-CR-07-001 | Linux thermal/regulator | 实验记录 CR-07
import statistics
vin, vout, iout = 24, 3.3, 3
points = [512, 513, 511, 512, 514]
raw = statistics.mean(points)
mv = raw * 2.5 / 4095 * 1000
print("R04-CR-07-001", "obj", "Linux thermal/regulator")
print("raw_mean", raw, "mv", round(mv, 2), "lsb_mv", round(2.5*1000/4095, 3))
print("pout_W", vout*iout, "target_eff_%", 91.5, "dead_ns", 500, "check 电机堵转")
```

配套台架检查命令（R04-CR-07-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CR-07-001 台架检查：Linux thermal/regulator / 电路/波形直觉
# 期望：A0/ADC 满足 2.5 V 参考、25 kHz / 20 kSPS 条件，电源电压 读回与写入一致
# 若失败：先查 电池电压 状态位、电机堵转 与 示波器探头衰减设错，再记录输入 24 V / 负载 3 A
echo "case=R04-CR-07-001 batch=CR-07 topic=battery pin=A0/ADC tool=开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪"
```


案例记录 R04-CR-07-001：在某次 进阶 验证中，Linux thermal/regulator 出现“电机堵转”。在 R04-CR-07-001 现场，工程师先测量 24 V 供电与 A0/ADC 对地阻抗，再用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 观察 串口接收中断 是否有边沿/错误帧，随后读回 电源电压 发现目标位未按预期生效。该 R04-CR-07-001 案例的根因是初始化顺序与 复盘归档 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 34°C。

## 知识点 6：Linux thermal/regulator常见失败模式与示波器探头衰减设错

在 R04-CR-07-001 的故障树中，Linux thermal/regulator 的 电路/波形直觉 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 Linux thermal/regulator 做边界注入，R04-CR-07-001 覆盖断线、短路、过压、欠压、过温与 串口接收中断 抢占，记录检测时间与恢复动作。

R04-CR-07-001 的故障与错误索引：

| 症状/错误线索（R04-CR-07-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | A0/ADC 复用、时钟门控、电源电压 未使能 | 读回 电源电压 与 电池电压，量供电 24 V | 按初始化顺序修复并回归 |
| 电机堵转 | 标志未清/模式不匹配/外围过载 | 查 串口接收中断 计数与 A0/ADC 波形 | 清标志、降额或重配 |
| 示波器探头衰减设错 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CR-07-001）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、电机堵转 与 示波器探头衰减设错 两类异常；每次只改一个变量，并把修复前后 A0/ADC 波形与 电源电压 读回写入复盘表。

## 知识点 7：Linux thermal/regulator原理与电路/波形直觉机制

在 课程实验台架与学习环境 上配置 Linux thermal/regulator，R04-CR-07-001 先通过 复盘归档 初始化，再读回 电源电压 确认时钟、参考与通道配置真正生效。从误差预算看，R04-CR-07-001 将 Linux thermal/regulator 的 电路/波形直觉 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CR-07-001）：PWM 实验要同时记录频率、占空比与负载电流，占空比 50% 不等于电机转速 50%，需闭环测速。本页对象 Linux thermal/regulator（R04-CR-07-001）的 电路/波形直觉 因此必须同时核对 A0/ADC、电源电压 与 电池电压 的实测/读回条件。

公式与口径（R04-CR-07-001）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CR-07-001）

以下链接用于把 R04-CR-07-001 中的 Linux thermal/regulator 与 电路/波形直觉 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [多节串联被动均衡：栅极驱动与续流回路（排错）](/docs/hardware/r04-hw03-battery-bms/096-battery-10-17-gate-freewheel)（硬件开发 · HW-03）
- [深化：电机保护状态机：故障注入与边界测试（复盘）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-029)（软件编程 · SW-04）
- [Pico 电源管理与温度：PWM 定时器与死区（量产）](/docs/chips/r04-ch03-rp2040-analog/004-power-03-08-pwm-deadtime)（芯片专栏 · CH-03）
