---
category: course
description: Linux thermal/regulator的验收标准与自测：面向 CR-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CR-07-059）。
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
title: Linux thermal/regulator：验收标准与自测（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator：验收标准与自测（对照）

> 阅读提示：R04-CR-07-059 属于 课程路线 · CR-07「Linux 驱动路线：IIO/PWM/hwmon/regulator」，聚焦 电池与充电，示例按 课程实验台架与学习环境 与 2026-12-16 资料口径编写。

## 知识点 1：验收标准与自测落点：Linux thermal/regulator判定口径

把 Linux thermal/regulator 用于 对照 场景前，R04-CR-07-059 先界定安全边界：供电不得超过 课程实验台架与学习环境 允许上限，模拟输入不得高于参考电压域。在 R04-CR-07-059 中，Linux thermal/regulator 的 验收标准与自测 被量化成可测指标：5.0 V 参考、1 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-CR-07-059 中，本页对象「Linux thermal/regulator」在 CR-07 的关键约束为：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe。R04-CR-07-059 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator（CR-07 / 电池与充电）。
- 目标模式：对照；主参考：课程实验台架与学习环境。
- 核心判据：A0/ADC 波形、电池电压 读回与 92.9% 效率/误差目标同时成立（R04-CR-07-059）。

下表把 R04-CR-07-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator（CR-07）：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | 电池电压 与 ADC 原始值；接口调用 采集记录 / 复盘归档 |
| F4 引脚/通道 | A0/ADC；中断/事件 过流保护中断 |
| F5 异常与边界 | 参考电压选错；电池过放 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪；记录号 R04-CR-07-059 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux thermal/regulator的验收标准与自测归档与下一步

对 Linux thermal/regulator 的 验收标准与自测 做复盘，R04-CR-07-059 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 Linux thermal/regulator 的跨栏目链接与资料来源，R04-CR-07-059 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CR-07-059 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）与记录号 R04-CR-07-059 已归档。
- [ ] 核对 R04-CR-07-059 的 A0/ADC 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 电池电压 与 ADC 原始值，确认 采集记录 调用成功且无 参考电压选错。
- [ ] 用示波器/万用表实测 R04-CR-07-059 的 1 kHz、70%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 电池过放 注入。
- [ ] 保存 R04-CR-07-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CR-07-059）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Linux thermal/regulator的验收标准与自测：数据手册口径

在 课程实验台架与学习环境 上配置 Linux thermal/regulator，R04-CR-07-059 先通过 采集记录 初始化，再读回 电池电压 确认时钟、参考与通道配置真正生效。若把 Linux thermal/regulator 的 验收标准与自测 写成初始化序列，R04-CR-07-059 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CR-07-059）：学习模拟与电源要先固定供电、共地与参考电压，再用万用表核对静态电压，最后用示波器看动态波形。本页对象 Linux thermal/regulator（R04-CR-07-059）的 验收标准与自测 因此必须同时核对 A0/ADC、电池电压 与 ADC 原始值 的实测/读回条件。

公式与口径（R04-CR-07-059）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Linux thermal/regulator故障树与验收标准与自测错误码

如果 Linux thermal/regulator 在低功耗唤醒后失效，R04-CR-07-059 检查 电池电压 是否掉电复位、时钟是否稳定以及 A0/ADC 是否保持模拟高阻。遇到 Linux thermal/regulator 的 电池过放，R04-CR-07-059 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CR-07-059 的故障与错误索引：

| 症状/错误线索（R04-CR-07-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | A0/ADC 复用、时钟门控、电池电压 未使能 | 读回 电池电压 与 ADC 原始值，量供电 12 V | 按初始化顺序修复并回归 |
| 参考电压选错 | 标志未清/模式不匹配/外围过载 | 查 过流保护中断 计数与 A0/ADC 波形 | 清标志、降额或重配 |
| 电池过放 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CR-07-059）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、参考电压选错 与 电池过放 两类异常；每次只改一个变量，并把修复前后 A0/ADC 波形与 电池电压 读回写入复盘表。

## 知识点 5：Linux thermal/regulator跨平台对照与选型

在 课程实验台架与学习环境 与相邻平台之间移植 Linux thermal/regulator 时，R04-CR-07-059 先对齐参考电压、分辨率与采样时序，再迁移 采集记录 调用。把 Linux thermal/regulator 的 验收标准与自测 与其他方案对照时，R04-CR-07-059 比较 电池电压、采集记录、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CR-07-059 的跨平台与替代方案对照：

| 对照维度（R04-CR-07-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 采集记录 + A0/ADC | 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电池电压、过流保护中断 与 复盘归档 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CR-07-059）：本页所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 A0/ADC 后，R04-CR-07-059 要求用同一组 5.0 V / 1 kHz / 2 kSPS 用例重跑，确认 采集记录 行为与 参考电压选错 处理不变。

## 知识点 6：Linux thermal/regulator的对照台架与判据

在 R04-CR-07-059 的复核表中，Linux thermal/regulator 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。检查 Linux thermal/regulator 的 验收标准与自测 时，R04-CR-07-059 用电流探头测 3 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CR-07-059 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CR-07-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CR-07-059）：calculated。本页表格中的期望值按 CR-07 对象说明与公式计算，在 R04-CR-07-059 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 复核；若 R04-CR-07-059 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：验收标准与自测实操：Linux thermal/regulator接线与初始化

代码层面按 课程实验台架与学习环境 的 采集记录 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CR-07-059）。在 R04-CR-07-059 的 对照 版本里，参数按 12 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CR-07-059）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）版本与目标型号，记录 R04-CR-07-059 的 CR-07 基线。
2. 核对 A0/ADC 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 电池电压、ADC 原始值，调用 采集记录 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 A0/ADC 波形与 复盘归档 输出，按 R04-CR-07-059 记录偏差。
5. 注入 参考电压选错 对应异常，确认 过流保护中断 计数、保护动作与恢复时间符合本页故障树（R04-CR-07-059）。

主代码示例（R04-CR-07-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-CR-07-059 | Linux thermal/regulator | 实验记录 CR-07
import statistics
vin, vout, iout = 12, 3.3, 5
points = [512, 513, 511, 512, 514]
raw = statistics.mean(points)
mv = raw * 5.0 / 4095 * 1000
print("R04-CR-07-059", "obj", "Linux thermal/regulator")
print("raw_mean", raw, "mv", round(mv, 2), "lsb_mv", round(5.0*1000/4095, 3))
print("pout_W", vout*iout, "target_eff_%", 92.9, "dead_ns", 500, "check 参考电压选错")
```

配套台架检查命令（R04-CR-07-059，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CR-07-059 台架检查：Linux thermal/regulator / 验收标准与自测
# 期望：A0/ADC 满足 5.0 V 参考、1 kHz / 2 kSPS 条件，电池电压 读回与写入一致
# 若失败：先查 ADC 原始值 状态位、参考电压选错 与 电池过放，再记录输入 12 V / 负载 5 A
echo "case=R04-CR-07-059 batch=CR-07 topic=battery pin=A0/ADC tool=开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪"
```


案例记录 R04-CR-07-059：在某次 对照 验证中，Linux thermal/regulator 出现“参考电压选错”。在 R04-CR-07-059 现场，工程师先测量 12 V 供电与 A0/ADC 对地阻抗，再用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 观察 过流保护中断 是否有边沿/错误帧，随后读回 电池电压 发现目标位未按预期生效。该 R04-CR-07-059 案例的根因是初始化顺序与 采集记录 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 18°C。

## 交叉链接（R04-CR-07-059）

以下链接用于把 R04-CR-07-059 中的 Linux thermal/regulator 与 验收标准与自测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：USB 转串口芯片：模拟前端与信号链（验收）](/docs/hardware/hw-02-deepen/039-shenhua-obj17-asp29)（硬件开发 · HW-02）
- [MicroPython ADC 与 PWM：故障注入与边界测试（面试）](/docs/software/r04-sw01-analog-motor-basics/074-pwm-06-15-fault-injection)（软件编程 · SW-01）
- [ESP32 ADC1/ADC2 与 DAC：寄存器位域与初始化（边界与异常）](/docs/chips/r04-ch02-esp-analog/012-adc-01-05-reg-init-order)（芯片专栏 · CH-02）
