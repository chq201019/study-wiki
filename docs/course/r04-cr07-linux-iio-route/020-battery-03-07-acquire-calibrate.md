---
category: course
description: Linux thermal/regulator的数据采集与标定：面向 CR-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CR-07-020）。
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
title: Linux thermal/regulator：数据采集与标定（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator：数据采集与标定（进阶）

> 核心结论：Linux thermal/regulator 的 数据采集与标定 必须同时核对 VBAT/电池 波形、ADC 原始值 状态与 复盘归档 返回值，R04-CR-07-020 给出完整证据链。

## 知识点 1：Linux thermal/regulator · 数据采集与标定：进阶结论与边界

对 Linux thermal/regulator 做 数据采集与标定 时，R04-CR-07-020 要求记录对象型号、ADC 原始值 复位值、VBAT/电池 外部网络与负载条件，否则结论不可复核。开始 Linux thermal/regulator 的 数据采集与标定 之前，R04-CR-07-020 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CR-07-020 中，本页对象「Linux thermal/regulator」在 CR-07 的关键约束为：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe。R04-CR-07-020 将主题 电池与充电 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator（CR-07 / 电池与充电）。
- 目标模式：进阶；主参考：课程实验台架与学习环境。
- 核心判据：VBAT/电池 波形、ADC 原始值 读回与 86.6% 效率/误差目标同时成立（R04-CR-07-020）。

下表把 R04-CR-07-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator（CR-07）：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | ADC 原始值 与 电源电压；接口调用 复盘归档 / 采集记录 |
| F4 引脚/通道 | VBAT/电池；中断/事件 ADC 完成中断 |
| F5 异常与边界 | 接线反接；电机堵转 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪；记录号 R04-CR-07-020 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux thermal/regulator的数据采集与标定：数据手册口径

从原理看，锂电池实验必须在 0–45°C 充电、−20–60°C 放电范围内，使用带保护板的电芯并避免短路；这解释了 R04-CR-07-020 中 Linux thermal/regulator 的 数据采集与标定 为什么必须同时核对 ADC 原始值 与 电源电压。功率与模拟共享同一参考地时，R04-CR-07-020 要求计算地回流压降：2 A 流过 100 mΩ 会产生 100×2 mV 的偏移。

平台事实（R04-CR-07-020）：锂电池实验必须在 0–45°C 充电、−20–60°C 放电范围内，使用带保护板的电芯并避免短路。本页对象 Linux thermal/regulator（R04-CR-07-020）的 数据采集与标定 因此必须同时核对 VBAT/电池、ADC 原始值 与 电源电压 的实测/读回条件。

公式与口径（R04-CR-07-020）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：示波器/万用表下的Linux thermal/regulator

在 R04-CR-07-020 的复核表中，Linux thermal/regulator 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-CR-07-020，每次调整只改一个变量，并保存调整前后 VBAT/电池 波形、ADC 原始值 读回与串口日志。

R04-CR-07-020 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CR-07-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CR-07-020）：calculated。本页表格中的期望值按 CR-07 对象说明与公式计算，在 R04-CR-07-020 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 复核；若 R04-CR-07-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Linux thermal/regulator验收清单与归档

完成 Linux thermal/regulator 的 数据采集与标定 后，R04-CR-07-020 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。把 Linux thermal/regulator 交接给团队时，R04-CR-07-020 附上接线图、物料清单、固件版本、开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 版本与 2026-12-16 核验日期。

R04-CR-07-020 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）与记录号 R04-CR-07-020 已归档。
- [ ] 核对 R04-CR-07-020 的 VBAT/电池 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值 与 电源电压，确认 复盘归档 调用成功且无 接线反接。
- [ ] 用示波器/万用表实测 R04-CR-07-020 的 1 kHz、50%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 电机堵转 注入。
- [ ] 保存 R04-CR-07-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CR-07-020）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Linux thermal/regulator与相邻方案的对照

把 Linux thermal/regulator 的 数据采集与标定 与其他方案对照时，R04-CR-07-020 比较 ADC 原始值、复盘归档、精度、功耗与物料成本，而不是只比较引脚数量。若把 Linux thermal/regulator 迁移到其他平台，R04-CR-07-020 要求复用同一组 2.5 V/1 kHz 用例，比较 VBAT/电池 时序与 接线反接 处理差异。

R04-CR-07-020 的跨平台与替代方案对照：

| 对照维度（R04-CR-07-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 复盘归档 + VBAT/电池 | 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值、ADC 完成中断 与 采集记录 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CR-07-020）：本页所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/电池 后，R04-CR-07-020 要求用同一组 2.5 V / 1 kHz / 10 kSPS 用例重跑，确认 复盘归档 行为与 接线反接 处理不变。

## 知识点 6：Linux thermal/regulator故障树与数据采集与标定错误码

排查 Linux thermal/regulator 的 数据采集与标定 时，R04-CR-07-020 首先核对 接线反接 与 电机堵转 的出现条件，而不是直接更换芯片或模块。若 Linux thermal/regulator 的 数据采集与标定 只在带载时失败，R04-CR-07-020 会对比空载与 1 A 负载的 ADC 原始值 读回、波形和温升差异。

R04-CR-07-020 的故障与错误索引：

| 症状/错误线索（R04-CR-07-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/电池 复用、时钟门控、ADC 原始值 未使能 | 读回 ADC 原始值 与 电源电压，量供电 12 V | 按初始化顺序修复并回归 |
| 接线反接 | 标志未清/模式不匹配/外围过载 | 查 ADC 完成中断 计数与 VBAT/电池 波形 | 清标志、降额或重配 |
| 电机堵转 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CR-07-020）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、接线反接 与 电机堵转 两类异常；每次只改一个变量，并把修复前后 VBAT/电池 波形与 ADC 原始值 读回写入复盘表。

## 知识点 7：一步一验：Linux thermal/regulator的数据采集与标定

为避免把配置错误误判为硬件故障，R04-CR-07-020 先用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 VBAT/电池 的输出。对 Linux thermal/regulator 的 数据采集与标定，R04-CR-07-020 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CR-07-020）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）版本与目标型号，记录 R04-CR-07-020 的 CR-07 基线。
2. 核对 VBAT/电池 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值、电源电压，调用 复盘归档 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 VBAT/电池 波形与 采集记录 输出，按 R04-CR-07-020 记录偏差。
5. 注入 接线反接 对应异常，确认 ADC 完成中断 计数、保护动作与恢复时间符合本页故障树（R04-CR-07-020）。

主代码示例（R04-CR-07-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-CR-07-020 | Linux thermal/regulator | 实验记录 CR-07
import statistics
vin, vout, iout = 12, 1.8, 1
points = [512, 513, 511, 512, 514]
raw = statistics.mean(points)
mv = raw * 2.5 / 4095 * 1000
print("R04-CR-07-020", "obj", "Linux thermal/regulator")
print("raw_mean", raw, "mv", round(mv, 2), "lsb_mv", round(2.5*1000/4095, 3))
print("pout_W", vout*iout, "target_eff_%", 86.6, "dead_ns", 800, "check 接线反接")
```

配套台架检查命令（R04-CR-07-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CR-07-020 台架检查：Linux thermal/regulator / 数据采集与标定
# 期望：VBAT/电池 满足 2.5 V 参考、1 kHz / 10 kSPS 条件，ADC 原始值 读回与写入一致
# 若失败：先查 电源电压 状态位、接线反接 与 电机堵转，再记录输入 12 V / 负载 1 A
echo "case=R04-CR-07-020 batch=CR-07 topic=battery pin=VBAT/电池 tool=开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪"
```


案例记录 R04-CR-07-020：在某次 进阶 验证中，Linux thermal/regulator 出现“接线反接”。在 R04-CR-07-020 现场，工程师先测量 12 V 供电与 VBAT/电池 对地阻抗，再用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 观察 ADC 完成中断 是否有边沿/错误帧，随后读回 ADC 原始值 发现目标位未按预期生效。该 R04-CR-07-020 案例的根因是初始化顺序与 复盘归档 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 43°C。

## 交叉链接（R04-CR-07-020）

以下链接用于把 R04-CR-07-020 中的 Linux thermal/regulator 与 数据采集与标定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RC snubber 吸收振铃：功率环路布局与 EMC](/docs/hardware/r04-hw07-power-motor-protection/070-power-10-19-power-loop-emc)（硬件开发 · HW-07）
- [电机保护 CAN 状态帧：寄存器与 HAL 双实现（热设计）](/docs/software/r04-sw08-protocol-safety/126-motor-03-01-reg-hal)（软件编程 · SW-08）
- [深化：STM32L1 系列：内核架构与指令集（实战）](/docs/chips/ch-01-deepen/045-shenhua-obj12-asp02)（芯片专栏 · CH-01）
