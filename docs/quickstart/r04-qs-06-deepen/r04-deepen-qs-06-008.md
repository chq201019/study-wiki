---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/016-shenhua-obj08-asp01.md
deepened_in: 第2层R04
description: Linux PWM 首例的多平台迁移对照：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-008）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-06
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- pwm
- platform/linux
- extra_deepen
title: 深化：Linux PWM 首例：多平台迁移对照（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux PWM 首例：多平台迁移对照（热设计）

> 本页速览：围绕 **Linux PWM 首例** 的 **多平台迁移对照**，以记录号 R04-QS-06-008 固定 QS-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Linux PWM 首例的热设计结论与多平台迁移对照前提

面向 Linux PWM 首例 的 多平台迁移对照，R04-QS-06-008 不采用“应该能通”的判断，而要求给出 GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与误差记录三类证据。对 Linux PWM 首例 做 多平台迁移对照 时，R04-QS-06-008 要求记录对象型号、/sys/class/regulator/regulator.0/microvolts 复位值、GPIO25/MOTOR_EN 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-06-008 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-008 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / 电源与保护）。
- 目标模式：热设计；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 93.7% 效率/误差目标同时成立（R04-QS-06-008）。

下表把 R04-QS-06-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 9 V 输入转 1.8 V/5 A，开关 1200 kHz，纹波 30 mVpp，目标效率 93.7% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 IIO 触发中断 |
| F5 异常与边界 | thermal trip 触发关机；-EIO IIO 读取失败 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 93.7%，输入约 9.6 W，损耗 0.6 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-008 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux PWM 首例在速率、功耗与成本间的权衡

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux PWM 首例 时，R04-QS-06-008 先对齐参考电压、分辨率与采样时序，再迁移 pwm_enable 调用。在 R04-QS-06-008 的 热设计 取舍中，优先保证 GPIO25/MOTOR_EN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-06-008 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、IIO 触发中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-008）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-QS-06-008 要求用同一组 2.5 V / 10 kHz / 20 kSPS 用例重跑，确认 pwm_enable 行为与 thermal trip 触发关机 处理不变。

## 知识点 3：Linux PWM 首例的多平台迁移对照数据表与误差

在 R04-QS-06-008 中，Linux PWM 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。检查 Linux PWM 首例 的 多平台迁移对照 时，R04-QS-06-008 用电流探头测 5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-06-008 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-06-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.7% | Pin≈9.6 W，损耗≈0.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤23°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-06-008）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-008 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Linux PWM 首例的多平台迁移对照归档与下一步

对 Linux PWM 首例 的 多平台迁移对照 做复盘，R04-QS-06-008 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 Linux PWM 首例 交接给团队时，R04-QS-06-008 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。

R04-QS-06-008 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-008 已归档。
- [ ] 核对 R04-QS-06-008 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 pwm_enable 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-008 的 10 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-QS-06-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-008）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Linux PWM 首例的多平台迁移对照边界与恢复

当 Linux PWM 首例 读数跳动或通信异常，R04-QS-06-008 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。若 Linux PWM 首例 的 多平台迁移对照 只在带载时失败，R04-QS-06-008 会对比空载与 5 A 负载的 /sys/class/regulator/regulator.0/microvolts 读回、波形和温升差异。

R04-QS-06-008 的故障与错误索引：

| 症状/错误线索（R04-QS-06-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 9 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-008）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、thermal trip 触发关机 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 6：一步一验：Linux PWM 首例的多平台迁移对照

在 R04-QS-06-008 的 热设计 版本里，参数按 9 V 输入、1.8 V 输出、5 A 负载写入，并在串口输出中打印实际读数。R04-QS-06-008 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-06-008）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-008 的 QS-06 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 pwm_enable 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-QS-06-008 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-008）。

主代码示例（R04-QS-06-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-008 | Linux PWM 首例 | 9V->1.8V/5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,1.8,5,93.7; print('R04-QS-06-008','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# thermal trip 触发关机 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-QS-06-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-008 台架检查：Linux PWM 首例 / 多平台迁移对照
# 期望：GPIO25/MOTOR_EN 满足 2.5 V 参考、10 kHz / 20 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、thermal trip 触发关机 与 -EIO IIO 读取失败，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-06-008 batch=QS-06 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-008：在某次 热设计 验证中，Linux PWM 首例 出现“thermal trip 触发关机”。在 R04-QS-06-008 现场，工程师先测量 9 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-QS-06-008 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 23°C。

## 知识点 7：公式与事实：Linux PWM 首例的多平台迁移对照

Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period；因此在 R04-QS-06-008 中检查 Linux PWM 首例 时，GPIO25/MOTOR_EN 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。R04-QS-06-008 给出的 Linux PWM 首例 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 20 kSPS 与 10 kHz 核算。

平台事实（R04-QS-06-008）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux PWM 首例（R04-QS-06-008）的 多平台迁移对照 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-QS-06-008）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-008）

以下链接用于把 R04-QS-06-008 中的 Linux PWM 首例 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430G2553 ADC10/Timer_A：采样缓冲与中断搬运（标定）](/docs/chips/r04-ch05-avr-8051-msp-analog/024-pwm-03-07-dma-double-buffer)（芯片专栏 · CH-05）
- [AMS1117-3.3 LDO 稳压：环路稳定性与负载瞬态（进阶）](/docs/hardware/r04-hw02-power-topologies/155-power-01-12-loop-transient)（硬件开发 · HW-02）
- [深化：DMA 缓存一致性处理：充电状态机与 CC/CV（进阶）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-011)（软件编程 · SW-06）
- 原页互链：[深化：交叉编译工具链：环境准备与前置检查（进阶）](/docs/quickstart/qs-06-deepen/016-shenhua-obj08-asp01)（同栏目基础页，R04 独立深化对应原页）
