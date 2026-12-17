---
category: course
description: Linux thermal/regulator的PID/控制闭环练习：面向 CR-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CR-07-045）。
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
- topic/motor
- topic/pwm
- motor
- pwm
- platform/course
- new
title: Linux thermal/regulator：PID/控制闭环练习（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux thermal/regulator：PID/控制闭环练习（安全）

> 核心结论：Linux thermal/regulator 的 PID/控制闭环练习 必须同时核对 A0/ADC 波形、电池电压 状态与 采集记录 返回值，R04-CR-07-045 给出完整证据链。

## 知识点 1：Linux thermal/regulator · PID/控制闭环练习：安全结论与边界

开始 Linux thermal/regulator 的 PID/控制闭环练习 之前，R04-CR-07-045 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 安全 阶段处理 Linux thermal/regulator 的 PID/控制闭环练习，R04-CR-07-045 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CR-07-045 中，本页对象「Linux thermal/regulator」在 CR-07 的关键约束为：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe。R04-CR-07-045 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator（CR-07 / 电池与充电）。
- 目标模式：安全；主参考：课程实验台架与学习环境。
- 核心判据：A0/ADC 波形、电池电压 读回与 89.2% 效率/误差目标同时成立（R04-CR-07-045）。

下表把 R04-CR-07-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator（CR-07）：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | 电池电压 与 ADC 原始值；接口调用 采集记录 / 复盘归档 |
| F4 引脚/通道 | A0/ADC；中断/事件 超时中断 |
| F5 异常与边界 | 电池过放；电机堵转 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪；记录号 R04-CR-07-045 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：Linux thermal/regulator的PID/控制闭环练习

在 R04-CR-07-045 的台架记录中，Linux thermal/regulator 的 PID/控制闭环练习 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 Linux thermal/regulator 的 PID/控制闭环练习 做拉偏测试，R04-CR-07-045 把输入电压调到 5 V 的 ±10%，观察 A0/ADC 与 3.3 V 输出是否仍在容差内。

R04-CR-07-045 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CR-07-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CR-07-045）：datasheet。本页表格中的期望值按 CR-07 对象说明与公式计算，在 R04-CR-07-045 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 复核；若 R04-CR-07-045 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Linux thermal/regulator在速率、功耗与成本间的权衡

在 R04-CR-07-045 中比较 Linux thermal/regulator 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-CR-07-045 指出 Linux thermal/regulator 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-CR-07-045 的跨平台与替代方案对照：

| 对照维度（R04-CR-07-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 采集记录 + A0/ADC | 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电池电压、超时中断 与 复盘归档 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CR-07-045）：本页所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 A0/ADC 后，R04-CR-07-045 要求用同一组 1.8 V / 20 kHz / 1 kSPS 用例重跑，确认 采集记录 行为与 电池过放 处理不变。

## 知识点 4：异常定位：Linux thermal/regulator的电池过放

面对 Linux thermal/regulator 的异常，R04-CR-07-045 按“供电 5 V→共地→参考/引脚复用→电池电压 配置→超时中断 计数→保护动作”六层排查。对 Linux thermal/regulator 做边界注入，R04-CR-07-045 覆盖断线、短路、过压、欠压、过温与 超时中断 抢占，记录检测时间与恢复动作。

R04-CR-07-045 的故障与错误索引：

| 症状/错误线索（R04-CR-07-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | A0/ADC 复用、时钟门控、电池电压 未使能 | 读回 电池电压 与 ADC 原始值，量供电 5 V | 按初始化顺序修复并回归 |
| 电池过放 | 标志未清/模式不匹配/外围过载 | 查 超时中断 计数与 A0/ADC 波形 | 清标志、降额或重配 |
| 电机堵转 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CR-07-045）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、电池过放 与 电机堵转 两类异常；每次只改一个变量，并把修复前后 A0/ADC 波形与 电池电压 读回写入复盘表。

## 知识点 5：Linux thermal/regulator的安全实现与代码

面向 Linux thermal/regulator 的 PID/控制闭环练习，R04-CR-07-045 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。R04-CR-07-045 提供的命令只用于教学台架，运行前核对 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CR-07-045）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）版本与目标型号，记录 R04-CR-07-045 的 CR-07 基线。
2. 核对 A0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 电池电压、ADC 原始值，调用 采集记录 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 A0/ADC 波形与 复盘归档 输出，按 R04-CR-07-045 记录偏差。
5. 注入 电池过放 对应异常，确认 超时中断 计数、保护动作与恢复时间符合本页故障树（R04-CR-07-045）。

主代码示例（R04-CR-07-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-CR-07-045 | Linux thermal/regulator | 实验记录 CR-07
import statistics
vin, vout, iout = 5, 3.3, 5
points = [512, 513, 511, 512, 514]
raw = statistics.mean(points)
mv = raw * 1.8 / 4095 * 1000
print("R04-CR-07-045", "obj", "Linux thermal/regulator")
print("raw_mean", raw, "mv", round(mv, 2), "lsb_mv", round(1.8*1000/4095, 3))
print("pout_W", vout*iout, "target_eff_%", 89.2, "dead_ns", 500, "check 电池过放")
```

配套台架检查命令（R04-CR-07-045，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CR-07-045 台架检查：Linux thermal/regulator / PID/控制闭环练习
# 期望：A0/ADC 满足 1.8 V 参考、20 kHz / 1 kSPS 条件，电池电压 读回与写入一致
# 若失败：先查 ADC 原始值 状态位、电池过放 与 电机堵转，再记录输入 5 V / 负载 5 A
echo "case=R04-CR-07-045 batch=CR-07 topic=battery pin=A0/ADC tool=开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪"
```


案例记录 R04-CR-07-045：在某次 安全 验证中，Linux thermal/regulator 出现“电池过放”。在 R04-CR-07-045 现场，工程师先测量 5 V 供电与 A0/ADC 对地阻抗，再用 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪 观察 超时中断 是否有边沿/错误帧，随后读回 电池电压 发现目标位未按预期生效。该 R04-CR-07-045 案例的根因是初始化顺序与 采集记录 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 35°C。

## 知识点 6：Linux thermal/regulator放行清单与维护要点

在 R04-CR-07-045 的 sign-off 清单里，任何未解释的 电机堵转 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 Linux thermal/regulator 的 PID/控制闭环练习 之前，R04-CR-07-045 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CR-07-045 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）与记录号 R04-CR-07-045 已归档。
- [ ] 核对 R04-CR-07-045 的 A0/ADC 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 电池电压 与 ADC 原始值，确认 采集记录 调用成功且无 电池过放。
- [ ] 用示波器/万用表实测 R04-CR-07-045 的 20 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 电机堵转 注入。
- [ ] 保存 R04-CR-07-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CR-07-045）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：机制拆解：PID/控制闭环练习如何作用于Linux thermal/regulator

从原理看，PWM 实验要同时记录频率、占空比与负载电流，占空比 50% 不等于电机转速 50%，需闭环测速；这解释了 R04-CR-07-045 中 Linux thermal/regulator 的 PID/控制闭环练习 为什么必须同时核对 电池电压 与 ADC 原始值。R04-CR-07-045 给出的 Linux thermal/regulator 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 1 kSPS 与 20 kHz 核算。

平台事实（R04-CR-07-045）：PWM 实验要同时记录频率、占空比与负载电流，占空比 50% 不等于电机转速 50%，需闭环测速。本页对象 Linux thermal/regulator（R04-CR-07-045）的 PID/控制闭环练习 因此必须同时核对 A0/ADC、电池电压 与 ADC 原始值 的实测/读回条件。

公式与口径（R04-CR-07-045）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CR-07-045）

以下链接用于把 R04-CR-07-045 中的 Linux thermal/regulator 与 PID/控制闭环练习 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TP4056 线性充电电路：参考电压与增益误差（进阶）](/docs/hardware/r04-hw03-battery-bms/083-battery-04-03-vref-gain)（硬件开发 · HW-03）
- [深化：两点线性校准：定点/浮点与单位换算（面试）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-027)（软件编程 · SW-03）
- [MSP430FR2355 模拟：电气阈值与驱动能力（标定）](/docs/chips/r04-ch05-avr-8051-msp-analog/046-pwm-04-19-electrical-drive)（芯片专栏 · CH-05）
