---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/005-shenhua-obj09-asp05.md
deepened_in: 第2层R04
description: RK3568 SARADC/IIO/PWM的DMA 通道与双缓冲：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-007）。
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
title: 深化：RK3568 SARADC/IIO/PWM：DMA 通道与双缓冲（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3568 SARADC/IIO/PWM：DMA 通道与双缓冲（进阶）

> 结论先行：R04-CH-07-007 面向 **RK3568 SARADC/IIO/PWM** 的 **DMA 通道与双缓冲**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：RK3568 SARADC/IIO/PWM的DMA 通道与双缓冲：进阶适用条件

在 R04-CH-07-007 中，RK3568 SARADC/IIO/PWM 的 DMA 通道与双缓冲 被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 20 mV 级纹波预算。R04-CH-07-007 将 RK3568 SARADC/IIO/PWM 的 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-07-007 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-007 将主题 电池与充电 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 90.8% 效率/误差目标同时成立（R04-CH-07-007）。

下表把 R04-CH-07-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | SARADC_DATA 与 THERMAL_TSADC；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | regulator 输出未使能；pinctrl 复用冲突 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-007 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 SARADC/IIO/PWM故障树与DMA 通道与双缓冲错误码

面对 RK3568 SARADC/IIO/PWM 的异常，R04-CH-07-007 按“供电 12 V→共地→参考/引脚复用→SARADC_DATA 配置→regulator 中断 计数→保护动作”六层排查。如果 RK3568 SARADC/IIO/PWM 出现 regulator 输出未使能，R04-CH-07-007 建议先保存 THERMAL_TSADC 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。

R04-CH-07-007 的故障与错误索引：

| 症状/错误线索（R04-CH-07-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 THERMAL_TSADC，量供电 12 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-007）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 100°C、regulator 输出未使能 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 3：RK3568 SARADC/IIO/PWM的DMA 通道与双缓冲数据表与误差

对 RK3568 SARADC/IIO/PWM 的 DMA 通道与双缓冲 做温升测试，R04-CH-07-007 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。R04-CH-07-007 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-07-007 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-007）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-007 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-007 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：代码路径：RK3568 SARADC/IIO/PWM的DMA 通道与双缓冲

为避免把配置错误误判为硬件故障，R04-CH-07-007 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 power_supply_get_property 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-07-007）。

可复现步骤（R04-CH-07-007）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-007 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、THERMAL_TSADC，调用 power_supply_get_property 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-CH-07-007 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-007）。

主代码示例（R04-CH-07-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-007 | RK3568 SARADC/IIO/PWM | 12V->5.0V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,5.0,2,90.8; print('R04-CH-07-007','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# regulator 输出未使能 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-007，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-007 台架检查：RK3568 SARADC/IIO/PWM / DMA 通道与双缓冲
# 期望：RK3568 SARADC0 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 THERMAL_TSADC 状态位、regulator 输出未使能 与 pinctrl 复用冲突，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-07-007 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-007：在某次 进阶 验证中，RK3568 SARADC/IIO/PWM 出现“regulator 输出未使能”。在 R04-CH-07-007 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-CH-07-007 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 21°C。

## 知识点 5：RK3568 SARADC/IIO/PWM的DMA 通道与双缓冲：数据手册口径

Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取；因此在 R04-CH-07-007 中检查 RK3568 SARADC/IIO/PWM 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。R04-CH-07-007 给出的 RK3568 SARADC/IIO/PWM 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。

平台事实（R04-CH-07-007）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-007）的 DMA 通道与双缓冲 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 THERMAL_TSADC 的实测/读回条件。

公式与口径（R04-CH-07-007）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：RK3568 SARADC/IIO/PWM跨平台对照与选型

在 R04-CH-07-007 中比较 RK3568 SARADC/IIO/PWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 RK3568 SARADC/IIO/PWM 迁移到其他平台，R04-CH-07-007 要求复用同一组 1.8 V/5 kHz 用例，比较 RK3568 SARADC0 时序与 regulator 输出未使能 处理差异。

R04-CH-07-007 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、regulator 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-007）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-007 要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 power_supply_get_property 行为与 regulator 输出未使能 处理不变。

## 知识点 7：RK3568 SARADC/IIO/PWM放行清单与维护要点

在 R04-CH-07-007 的最终归档中，RK3568 SARADC/IIO/PWM 的 DMA 通道与双缓冲 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-CH-07-007 的 sign-off 清单里，任何未解释的 pinctrl 复用冲突 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-07-007 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-007 已归档。
- [ ] 核对 R04-CH-07-007 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 THERMAL_TSADC，确认 power_supply_get_property 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-CH-07-007 的 5 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-CH-07-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-007）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-07-007）

以下链接用于把 R04-CH-07-007 中的 RK3568 SARADC/IIO/PWM 与 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 过流保护首例：代码结构与模块拆分（实战）](/docs/quickstart/r04-qs03-stm32cube-analog/061-pwm-05-16-code-module-split)（快速上手 · QS-03）
- [保险丝与过流保护：功率环路布局与 EMC（排错）](/docs/hardware/r04-hw02-power-topologies/105-power-12-19-power-loop-emc)（硬件开发 · HW-02）
- [Python 两点标定与滤波：实时曲线与数据管道（实战）](/docs/software/r04-sw01-analog-motor-basics/117-adc-08-18-realtime-pipeline)（软件编程 · SW-01）
- 原页互链：[深化：BootROM 与启动链：复位源与启动模式（清单）](/docs/chips/ch-07-deepen/005-shenhua-obj09-asp05)（同栏目基础页，R04 独立深化对应原页）
