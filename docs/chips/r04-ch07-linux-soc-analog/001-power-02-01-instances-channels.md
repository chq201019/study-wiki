---
category: chips
description: RK3588/全志 H616 模拟与电源的外设实例与通道数量：面向 CH-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-008）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: RK3588/全志 H616 模拟与电源：外设实例与通道数量（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：外设实例与通道数量（对照）

> 主题记录 R04-CH-07-008：CH-07 的 RK3588/全志 H616 模拟与电源 在 外设实例与通道数量 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：RK3588/全志 H616 模拟与电源的对照结论与外设实例与通道数量前提

如果只保留一条关于 RK3588/全志 H616 模拟与电源 的结论，R04-CH-07-008 认为是先把 GPIO25/MOTOR_EN 的物理条件量清楚，再读回 CRU_CLKSEL，不要直接在软件里反复改参数。面向 RK3588/全志 H616 模拟与电源 的 外设实例与通道数量，R04-CH-07-008 不采用“应该能通”的判断，而要求给出 GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与误差记录三类证据。

记录号 R04-CH-07-008 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-008 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与 86.9% 效率/误差目标同时成立（R04-CH-07-008）。

下表把 R04-CH-07-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 9 V 输入转 3.3 V/1 A，开关 1500 kHz，纹波 30 mVpp，目标效率 86.9% |
| F3 寄存器/配置 | CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 I2C 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 86.9%，输入约 3.8 W，损耗 0.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-008 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：RK3588/全志 H616 模拟与电源的外设实例与通道数量

接线前在 R04-CH-07-008 中用万用表确认 9 V 电源极性、共地与 GPIO25/MOTOR_EN 无短路，再上电执行 pwm_enable 初始化。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 pwm_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-07-008）。

可复现步骤（R04-CH-07-008）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-008 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts，调用 pwm_enable 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-CH-07-008 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-008）。

主代码示例（R04-CH-07-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-CH-07-008 | RK3588/全志 H616 模拟与电源 | 9V->3.3V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,3.3,1,86.9; print('R04-CH-07-008','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# -EPROBE_DEFER 设备树依赖未就绪 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-008 台架检查：RK3588/全志 H616 模拟与电源 / 外设实例与通道数量
# 期望：GPIO25/MOTOR_EN 满足 5.0 V 参考、1 kHz / 20 kSPS 条件，CRU_CLKSEL 读回与写入一致
# 若失败：先查 /sys/class/regulator/regulator.0/microvolts 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-07-008 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-008：在某次 对照 验证中，RK3588/全志 H616 模拟与电源 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-CH-07-008 现场，工程师先测量 9 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 CRU_CLKSEL 发现目标位未按预期生效。该 R04-CH-07-008 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 37°C。

## 知识点 3：外设实例与通道数量选型：RK3588/全志 H616 模拟与电源的替代与边界

在 R04-CH-07-008 的对照表中，RK3588/全志 H616 模拟与电源 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-CH-07-008 的兼容矩阵中，RK3588/全志 H616 模拟与电源 的寄存器位域、I2C 中断 语义与 regulator_set_voltage 返回码是迁移时最容易出错的三处。

R04-CH-07-008 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CRU_CLKSEL、I2C 中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-008）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-008 要求用同一组 5.0 V / 1 kHz / 20 kSPS 用例重跑，确认 pwm_enable 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 4：RK3588/全志 H616 模拟与电源的外设实例与通道数量：期望值、容差与实测位

对 RK3588/全志 H616 模拟与电源 的 外设实例与通道数量 做拉偏测试，R04-CH-07-008 把输入电压调到 9 V 的 ±10%，观察 GPIO25/MOTOR_EN 与 3.3 V 输出是否仍在容差内。在 R04-CH-07-008 中，RK3588/全志 H616 模拟与电源 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-07-008 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.9% | Pin≈3.8 W，损耗≈0.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤37°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-008）：calculated。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-008 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：验收与来源：RK3588/全志 H616 模拟与电源的外设实例与通道数量

对 RK3588/全志 H616 模拟与电源 的 外设实例与通道数量 做复盘，R04-CH-07-008 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 RK3588/全志 H616 模拟与电源 的 外设实例与通道数量 后，R04-CH-07-008 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-07-008 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-008 已归档。
- [ ] 核对 R04-CH-07-008 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，确认 pwm_enable 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-CH-07-008 的 1 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-CH-07-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-008）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：RK3588/全志 H616 模拟与电源原理：外设实例与通道数量与/sys/class/regulator/regulator.0/microvolts

若把 RK3588/全志 H616 模拟与电源 的 外设实例与通道数量 写成初始化序列，R04-CH-07-008 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从原理看，regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；这解释了 R04-CH-07-008 中 RK3588/全志 H616 模拟与电源 的 外设实例与通道数量 为什么必须同时核对 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts。

平台事实（R04-CH-07-008）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-008）的 外设实例与通道数量 因此必须同时核对 GPIO25/MOTOR_EN、CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts 的实测/读回条件。

公式与口径（R04-CH-07-008）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：异常定位：RK3588/全志 H616 模拟与电源的-EPROBE_DEFER 设备树依赖未就绪

若 RK3588/全志 H616 模拟与电源 的 外设实例与通道数量 只在带载时失败，R04-CH-07-008 会对比空载与 1 A 负载的 CRU_CLKSEL 读回、波形和温升差异。遇到 RK3588/全志 H616 模拟与电源 的 -EINVAL period/duty 配置非法，R04-CH-07-008 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-07-008 的故障与错误索引：

| 症状/错误线索（R04-CH-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、CRU_CLKSEL 未使能 | 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，量供电 9 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-008）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 CRU_CLKSEL 读回写入复盘表。

## 交叉链接（R04-CH-07-008）

以下链接用于把 R04-CH-07-008 中的 RK3588/全志 H616 模拟与电源 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Pico SDK PWM 首例：下载烧录与调试连接（安全）](/docs/quickstart/r04-qs-04-deepen/r04-deepen-qs-04-009)（快速上手 · QS-04）
- [深化：TMC2209 静音步进驱动：电感饱和与开关节点（边界与异常）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-032)（硬件开发 · HW-05）
- [Zephyr 定时器与工作队列：实时曲线与数据管道（量产）](/docs/software/r04-sw06-realtime-rtos/153-pwm-06-18-realtime-pipeline)（软件编程 · SW-06）
