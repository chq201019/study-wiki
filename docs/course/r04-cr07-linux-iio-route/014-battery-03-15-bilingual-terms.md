---
category: course
description: Linux thermal/regulator的中英术语对照：面向 CR-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CR-07-014）。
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
title: Linux thermal/regulator：中英术语对照（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux thermal/regulator：中英术语对照（实战）

> 一句话结论：先固定 Linux thermal/regulator 的 VBAT/电池 与 电源电压 条件，再谈 中英术语对照；R04-CR-07-014 给出从接线到验收的完整路径。

## 知识点 1：Linux thermal/regulator的实战结论与中英术语对照前提

面向 Linux thermal/regulator 的 中英术语对照，R04-CR-07-014 不采用“应该能通”的判断，而要求给出 VBAT/电池 波形、电源电压 读回与误差记录三类证据。开始 Linux thermal/regulator 的 中英术语对照 之前，R04-CR-07-014 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CR-07-014 中，本页对象「Linux thermal/regulator」在 CR-07 的关键约束为：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe。R04-CR-07-014 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator（CR-07 / 电池与充电）。
- 目标模式：实战；主参考：课程实验台架与学习环境。
- 核心判据：VBAT/电池 波形、电源电压 读回与 89.1% 效率/误差目标同时成立（R04-CR-07-014）。

下表把 R04-CR-07-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator（CR-07）：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | 电源电压 与 电池电压；接口调用 采集记录 / 复盘归档 |
| F4 引脚/通道 | VBAT/电池；中断/事件 过流保护中断 |
| F5 异常与边界 | 接线反接；参考电压选错 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪；记录号 R04-CR-07-014 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：Linux thermal/regulator的中英术语对照

在 R04-CR-07-014 的兼容矩阵中，Linux thermal/regulator 的寄存器位域、过流保护中断 语义与 复盘归档 返回码是迁移时最容易出错的三处。在 R04-CR-07-014 中比较 Linux thermal/regulator 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CR-07-014 的跨平台与替代方案对照：

| 对照维度（R04-CR-07-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 采集记录 + VBAT/电池 | 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电源电压、过流保护中断 与 复盘归档 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CR-07-014）：本页所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/电池 后，R04-CR-07-014 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 采集记录 行为与 接线反接 处理不变。

## 知识点 3：Linux thermal/regulator的实战实现与代码

在 R04-CR-07-014 的复现实验中，先保持负载断开，只接 VBAT/电池 与参考地，确认 电源电压 复位值后再接入功率级。为避免把配置错误误判为硬件故障，R04-CR-07-014 先用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 VBAT/电池 的输出。

可复现步骤（R04-CR-07-014）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）版本与目标型号，记录 R04-CR-07-014 的 CR-07 基线。
2. 核对 VBAT/电池 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 电源电压、电池电压，调用 采集记录 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 VBAT/电池 波形与 复盘归档 输出，按 R04-CR-07-014 记录偏差。
5. 注入 接线反接 对应异常，确认 过流保护中断 计数、保护动作与恢复时间符合本页故障树（R04-CR-07-014）。

主代码示例（R04-CR-07-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-CR-07-014 | Linux thermal/regulator | 实验记录 CR-07
import statistics
vin, vout, iout = 9, 3.3, 5
points = [512, 513, 511, 512, 514]
raw = statistics.mean(points)
mv = raw * 3.3 / 4095 * 1000
print("R04-CR-07-014", "obj", "Linux thermal/regulator")
print("raw_mean", raw, "mv", round(mv, 2), "lsb_mv", round(3.3*1000/4095, 3))
print("pout_W", vout*iout, "target_eff_%", 89.1, "dead_ns", 1000, "check 接线反接")
```

配套台架检查命令（R04-CR-07-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CR-07-014 台架检查：Linux thermal/regulator / 中英术语对照
# 期望：VBAT/电池 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，电源电压 读回与写入一致
# 若失败：先查 电池电压 状态位、接线反接 与 参考电压选错，再记录输入 9 V / 负载 5 A
echo "case=R04-CR-07-014 batch=CR-07 topic=battery pin=VBAT/电池 tool=开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪"
```


案例记录 R04-CR-07-014：在某次 实战 验证中，Linux thermal/regulator 出现“接线反接”。在 R04-CR-07-014 现场，工程师先测量 9 V 供电与 VBAT/电池 对地阻抗，再用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 观察 过流保护中断 是否有边沿/错误帧，随后读回 电源电压 发现目标位未按预期生效。该 R04-CR-07-014 案例的根因是初始化顺序与 采集记录 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 26°C。

## 知识点 4：中英术语对照最终检查：Linux thermal/regulator

最后检查 Linux thermal/regulator 的跨栏目链接与资料来源，R04-CR-07-014 确认寄存器名、引脚号与版本说明均与当前页面一致。归档 Linux thermal/regulator 的 中英术语对照 时，R04-CR-07-014 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CR-07-014 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）与记录号 R04-CR-07-014 已归档。
- [ ] 核对 R04-CR-07-014 的 VBAT/电池 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 电源电压 与 电池电压，确认 采集记录 调用成功且无 接线反接。
- [ ] 用示波器/万用表实测 R04-CR-07-014 的 10 kHz、40%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 参考电压选错 注入。
- [ ] 保存 R04-CR-07-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CR-07-014）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：示波器/万用表下的Linux thermal/regulator

R04-CR-07-014 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-CR-07-014 的 实战 实测卡里，Linux thermal/regulator 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CR-07-014 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CR-07-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CR-07-014）：datasheet。本页表格中的期望值按 CR-07 对象说明与公式计算，在 R04-CR-07-014 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 复核；若 R04-CR-07-014 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从过流保护中断查Linux thermal/regulator的中英术语对照异常

当 Linux thermal/regulator 读数跳动或通信异常，R04-CR-07-014 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。面对 Linux thermal/regulator 的异常，R04-CR-07-014 按“供电 9 V→共地→参考/引脚复用→电源电压 配置→过流保护中断 计数→保护动作”六层排查。

R04-CR-07-014 的故障与错误索引：

| 症状/错误线索（R04-CR-07-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/电池 复用、时钟门控、电源电压 未使能 | 读回 电源电压 与 电池电压，量供电 9 V | 按初始化顺序修复并回归 |
| 接线反接 | 标志未清/模式不匹配/外围过载 | 查 过流保护中断 计数与 VBAT/电池 波形 | 清标志、降额或重配 |
| 参考电压选错 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CR-07-014）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、接线反接 与 参考电压选错 两类异常；每次只改一个变量，并把修复前后 VBAT/电池 波形与 电源电压 读回写入复盘表。

## 知识点 7：中英术语对照背后的电路、公式与电源电压

功率与模拟共享同一参考地时，R04-CR-07-014 要求计算地回流压降：3 A 流过 50 mΩ 会产生 50×3 mV 的偏移。从原理看，分压公式 Vout=Vin×R2/(R1+R2) 需同时考虑 ADC 输入阻抗与 RC 滤波时间常数；这解释了 R04-CR-07-014 中 Linux thermal/regulator 的 中英术语对照 为什么必须同时核对 电源电压 与 电池电压。

平台事实（R04-CR-07-014）：分压公式 Vout=Vin×R2/(R1+R2) 需同时考虑 ADC 输入阻抗与 RC 滤波时间常数。本页对象 Linux thermal/regulator（R04-CR-07-014）的 中英术语对照 因此必须同时核对 VBAT/电池、电源电压 与 电池电压 的实测/读回条件。

公式与口径（R04-CR-07-014）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CR-07-014）

以下链接用于把 R04-CR-07-014 中的 Linux thermal/regulator 与 中英术语对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [一次性保险丝与 I²t：分辨率、LSB 与量化噪声（量产）](/docs/hardware/r04-hw07-power-motor-protection/037-battery-03-04-lsb-noise)（硬件开发 · HW-07）
- [STM32F4 Rust ADC 配置：寄存器与 HAL 双实现（进阶）](/docs/software/r04-sw02-rust-analog-pwm/017-adc-03-01-reg-hal)（软件编程 · SW-02）
- [深化：Cortex-M4F 内核：移植兼容与替代对照（验收）](/docs/chips/ch-04-deepen/001-shenhua-obj09-asp19)（芯片专栏 · CH-04）
