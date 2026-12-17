---
category: course
description: Linux thermal/regulator的分步实验与接线：面向 CR-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CR-07-016）。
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
title: Linux thermal/regulator：分步实验与接线（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator：分步实验与接线（标定）

> 本页速览：围绕 **Linux thermal/regulator** 的 **分步实验与接线**，以记录号 R04-CR-07-016 固定 CR-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：分步实验与接线落点：Linux thermal/regulator判定口径

对 Linux thermal/regulator 做 分步实验与接线 时，R04-CR-07-016 要求记录对象型号、电源电压 复位值、VBAT/电池 外部网络与负载条件，否则结论不可复核。Linux thermal/regulator 的 分步实验与接线 常见误区是把典型值当作保证值；R04-CR-07-016 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CR-07-016 中，本页对象「Linux thermal/regulator」在 CR-07 的关键约束为：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe。R04-CR-07-016 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator（CR-07 / 电池与充电）。
- 目标模式：标定；主参考：课程实验台架与学习环境。
- 核心判据：VBAT/电池 波形、电源电压 读回与 86.7% 效率/误差目标同时成立（R04-CR-07-016）。

下表把 R04-CR-07-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator（CR-07）：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | 电源电压 与 电池电压；接口调用 采集记录 / 复盘归档 |
| F4 引脚/通道 | VBAT/电池；中断/事件 定时器中断 |
| F5 异常与边界 | 示波器探头衰减设错；接线反接 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪；记录号 R04-CR-07-016 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：Linux thermal/regulator的分步实验与接线

在 R04-CR-07-016 的对照表中，Linux thermal/regulator 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-CR-07-016 中比较 Linux thermal/regulator 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CR-07-016 的跨平台与替代方案对照：

| 对照维度（R04-CR-07-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 采集记录 + VBAT/电池 | 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电源电压、定时器中断 与 复盘归档 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CR-07-016）：本页所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/电池 后，R04-CR-07-016 要求用同一组 5.0 V / 20 kHz / 1 kSPS 用例重跑，确认 采集记录 行为与 示波器探头衰减设错 处理不变。

## 知识点 3：Linux thermal/regulator放行清单与维护要点

把 Linux thermal/regulator 交接给团队时，R04-CR-07-016 附上接线图、物料清单、固件版本、开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 版本与 2026-12-16 核验日期。量产前复核 Linux thermal/regulator，R04-CR-07-016 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CR-07-016 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）与记录号 R04-CR-07-016 已归档。
- [ ] 核对 R04-CR-07-016 的 VBAT/电池 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 电源电压 与 电池电压，确认 采集记录 调用成功且无 示波器探头衰减设错。
- [ ] 用示波器/万用表实测 R04-CR-07-016 的 20 kHz、70%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、0.5 A 负载、85°C 过温与 接线反接 注入。
- [ ] 保存 R04-CR-07-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CR-07-016）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：从电源电压看Linux thermal/regulator的分步实验与接线

排错顺序是供电与共地、参考电压与引脚复用、配置寄存器、波形与协议、保护与边界；因此在 R04-CR-07-016 中检查 Linux thermal/regulator 时，VBAT/电池 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。若把 Linux thermal/regulator 的 分步实验与接线 写成初始化序列，R04-CR-07-016 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CR-07-016）：排错顺序是供电与共地、参考电压与引脚复用、配置寄存器、波形与协议、保护与边界。本页对象 Linux thermal/regulator（R04-CR-07-016）的 分步实验与接线 因此必须同时核对 VBAT/电池、电源电压 与 电池电压 的实测/读回条件。

公式与口径（R04-CR-07-016）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：异常定位：Linux thermal/regulator的示波器探头衰减设错

处理 Linux thermal/regulator 的 分步实验与接线 故障时，R04-CR-07-016 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-CR-07-016 的排错记录里，Linux thermal/regulator 的 分步实验与接线 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CR-07-016 的故障与错误索引：

| 症状/错误线索（R04-CR-07-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/电池 复用、时钟门控、电源电压 未使能 | 读回 电源电压 与 电池电压，量供电 24 V | 按初始化顺序修复并回归 |
| 示波器探头衰减设错 | 标志未清/模式不匹配/外围过载 | 查 定时器中断 计数与 VBAT/电池 波形 | 清标志、降额或重配 |
| 接线反接 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CR-07-016）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、示波器探头衰减设错 与 接线反接 两类异常；每次只改一个变量，并把修复前后 VBAT/电池 波形与 电源电压 读回写入复盘表。

## 知识点 6：分步实验与接线实操：Linux thermal/regulator接线与初始化

在 R04-CR-07-016 的复现实验中，先保持负载断开，只接 VBAT/电池 与参考地，确认 电源电压 复位值后再接入功率级。为了复现 Linux thermal/regulator 的 分步实验与接线，R04-CR-07-016 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 电池电压 状态变化。

可复现步骤（R04-CR-07-016）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）版本与目标型号，记录 R04-CR-07-016 的 CR-07 基线。
2. 核对 VBAT/电池 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 电源电压、电池电压，调用 采集记录 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 VBAT/电池 波形与 复盘归档 输出，按 R04-CR-07-016 记录偏差。
5. 注入 示波器探头衰减设错 对应异常，确认 定时器中断 计数、保护动作与恢复时间符合本页故障树（R04-CR-07-016）。

主代码示例（R04-CR-07-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-CR-07-016 | Linux thermal/regulator | 实验记录 CR-07
import statistics
vin, vout, iout = 24, 3.3, 0.5
points = [512, 513, 511, 512, 514]
raw = statistics.mean(points)
mv = raw * 5.0 / 4095 * 1000
print("R04-CR-07-016", "obj", "Linux thermal/regulator")
print("raw_mean", raw, "mv", round(mv, 2), "lsb_mv", round(5.0*1000/4095, 3))
print("pout_W", vout*iout, "target_eff_%", 86.7, "dead_ns", 800, "check 示波器探头衰减设错")
```

配套台架检查命令（R04-CR-07-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CR-07-016 台架检查：Linux thermal/regulator / 分步实验与接线
# 期望：VBAT/电池 满足 5.0 V 参考、20 kHz / 1 kSPS 条件，电源电压 读回与写入一致
# 若失败：先查 电池电压 状态位、示波器探头衰减设错 与 接线反接，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CR-07-016 batch=CR-07 topic=battery pin=VBAT/电池 tool=开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪"
```


案例记录 R04-CR-07-016：在某次 标定 验证中，Linux thermal/regulator 出现“示波器探头衰减设错”。在 R04-CR-07-016 现场，工程师先测量 24 V 供电与 VBAT/电池 对地阻抗，再用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 观察 定时器中断 是否有边沿/错误帧，随后读回 电源电压 发现目标位未按预期生效。该 R04-CR-07-016 案例的根因是初始化顺序与 采集记录 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 49°C。

## 知识点 7：测量记录：分步实验与接线在Linux thermal/regulator上的表现

在 R04-CR-07-016 的 标定 实测卡里，Linux thermal/regulator 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 Linux thermal/regulator 的 分步实验与接线 时，R04-CR-07-016 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CR-07-016 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CR-07-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CR-07-016）：calculated。本页表格中的期望值按 CR-07 对象说明与公式计算，在 R04-CR-07-016 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 复核；若 R04-CR-07-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CR-07-016）

以下链接用于把 R04-CR-07-016 中的 Linux thermal/regulator 与 分步实验与接线 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 输入保护与钳位：电池充放电与保护阈值](/docs/hardware/r04-hw04-adc-dac-afe/068-battery-09-14-battery-threshold)（硬件开发 · HW-04）
- [电池监控 MQTT 看板：定点/浮点与单位换算（量产）](/docs/software/r04-sw09-host-gui-pipeline/027-battery-02-02-fixed-point-units)（软件编程 · SW-09）
- [STM32G4 混合信号与 HRTIM：HAL/LL/SDK API 映射（量产）](/docs/chips/r04-ch01-stm32-analog/052-power-03-17-hal-ll-sdk-map)（芯片专栏 · CH-01）
