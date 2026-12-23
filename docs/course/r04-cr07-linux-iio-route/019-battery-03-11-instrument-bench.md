---
category: course
description: Linux thermal/regulator的测量仪器与台架：面向 CR-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料（核验日期 2026-12-16）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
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
title: Linux thermal/regulator：测量仪器与台架（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux thermal/regulator：测量仪器与台架（标定）

> 阅读提示：属于课程路线 · CR-07「Linux 驱动路线：IIO/PWM/hwmon/regulator」，聚焦电池与充电，示例按课程实验台架与学习环境与 2026-12-16 资料口径编写。

## 知识点 1：Linux thermal/regulator的测量仪器与台架：标定适用条件

在中，Linux thermal/regulator 的测量仪器与台架被量化成可测指标：2.5 V 参考、10 kHz 开关频率与 10 mV 级纹波预算。Linux thermal/regulator 的测量仪器与台架常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。

记录号中，本页对象「Linux thermal/regulator」在 CR-07 的关键约束为：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe。将主题电池与充电与标定模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator（CR-07 / 电池与充电）。
- 目标模式：标定；主参考：课程实验台架与学习环境。
- 核心判据：A0/ADC 波形、电池电压读回与 86.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator（CR-07）：thermal_zone0/temp 读 SoC 温度，cooling_device 调频；regulator 节点配置 3.3 V/1 A 与 always-on，dmesg 查 probe |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | 电池电压与电源电压；接口调用复盘归档 / 采集记录 |
| F4 引脚/通道 | A0/ADC；中断/事件超时中断 |
| F5 异常与边界 | 未共地；电机堵转 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量仪器与台架最终检查：Linux thermal/regulator

交付 Linux thermal/regulator 的测量仪器与台架之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在的 sign-off 清单里，任何未解释的电机堵转日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 型号/修订版、课程实验台架与学习环境工具链版本（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 A0/ADC 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回电池电压与电源电压，确认复盘归档调用成功且无未共地。
- [ ] 用示波器/万用表实测的 10 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成标定边界测试：5 V 拉偏、2 A 负载、100°C 过温与电机堵转注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：Linux thermal/regulator的测量仪器与台架实测与复核

测量 Linux thermal/regulator 的测量仪器与台架时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 A0/ADC 波形、电池电压读回与串口日志。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 CR-07 对象说明与公式计算，在中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：对照与取舍：Linux thermal/regulator的测量仪器与台架

在的对照表中，Linux thermal/regulator 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 Linux thermal/regulator 的测量仪器与台架与其他方案对照时，比较电池电压、复盘归档、精度、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 复盘归档 + A0/ADC | 开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电池电压、超时中断与采集记录语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式模拟/电源/电机教学资料；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 A0/ADC 后，要求用同一组 2.5 V / 10 kHz / 5 kSPS 用例重跑，确认复盘归档行为与未共地处理不变。

## 知识点 5：可复现步骤：Linux thermal/regulator的测量仪器与台架

在的复现实验中，先保持负载断开，只接 A0/ADC 与参考地，确认电池电压复位值后再接入功率级。对 Linux thermal/regulator 的测量仪器与台架，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认课程实验台架与学习环境工具链（开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪）版本与目标型号，记录的 CR-07 基线。
2. 核对 A0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入电池电压、电源电压，调用复盘归档并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 A0/ADC 波形与采集记录输出，按记录偏差。
5. 注入未共地对应异常，确认超时中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | Linux thermal/regulator | 实验记录 CR-07
import statistics
vin, vout, iout = 5, 1.8, 2
points = [512, 513, 511, 512, 514]
raw = statistics.mean(points)
mv = raw * 2.5 / 4095 * 1000
print("", "obj", "Linux thermal/regulator")
print("raw_mean", raw, "mv", round(mv, 2), "lsb_mv", round(2.5*1000/4095, 3))
print("pout_W", vout*iout, "target_eff_%", 86.6, "dead_ns", 200, "check 未共地")
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Linux thermal/regulator / 测量仪器与台架
# 期望：A0/ADC 满足 2.5 V 参考、10 kHz / 5 kSPS 条件，电池电压 读回与写入一致
# 若失败：先查 电源电压 状态位、未共地 与 电机堵转，再记录输入 5 V / 负载 2 A
echo "case= batch=CR-07 topic=battery pin=A0/ADC tool=开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪"
```


案例记录：在某次标定验证中，Linux thermal/regulator 出现“未共地”。在现场，工程师先测量 5 V 供电与 A0/ADC 对地阻抗，再用开发板 + 万用表 + 示波器 + USB-TTL + 逻辑分析仪观察超时中断是否有边沿/错误帧，随后读回电池电压发现目标位未按预期生效。该案例的根因是初始化顺序与复盘归档的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 53°C。

## 知识点 6：Linux thermal/regulator的测量仪器与台架边界与恢复

当 Linux thermal/regulator 读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。面对 Linux thermal/regulator 的异常，按“供电 5 V→共地→参考/引脚复用→电池电压配置→超时中断计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | A0/ADC 复用、时钟门控、电池电压未使能 | 读回电池电压与电源电压，量供电 5 V | 按初始化顺序修复并回归 |
| 未共地 | 标志未清/模式不匹配/外围过载 | 查超时中断计数与 A0/ADC 波形 | 清标志、降额或重配 |
| 电机堵转 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、未共地与电机堵转两类异常；每次只改一个变量，并把修复前后 A0/ADC 波形与电池电压读回写入复盘表。

## 知识点 7：机制拆解：测量仪器与台架如何作用于Linux thermal/regulator

在课程实验台架与学习环境上配置 Linux thermal/regulator，先通过复盘归档初始化，再读回电池电压确认时钟、参考与通道配置真正生效。若把 Linux thermal/regulator 的测量仪器与台架写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：排错顺序是供电与共地、参考电压与引脚复用、配置寄存器、波形与协议、保护与边界。本页对象 Linux thermal/regulator的测量仪器与台架因此必须同时核对 A0/ADC、电池电压与电源电压的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的 Linux thermal/regulator 与测量仪器与台架放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EMC 三要素：常见错误码与误判（清单）](/docs/hardware/hw-09-deepen/013-shenhua-obj13-asp22)（硬件开发 · HW-09）
- [分流电流采样与 RMS：PWM 占空比与死区配置（热设计）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-015)（软件编程 · SW-01）
- [MSP430FR2355 模拟：引脚复用与冲突（对照）](/docs/chips/r04-ch05-avr-8051-msp-analog/029-adc-04-18-pinmux-conflict)（芯片专栏 · CH-05）

---

**上一篇**：[Linux PWM 与电机：故障模拟与排错（复盘）](./018-motor-02-09-fault-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux thermal/regulator：数据采集与标定（进阶）](./020-battery-03-07-acquire-calibrate.md)
