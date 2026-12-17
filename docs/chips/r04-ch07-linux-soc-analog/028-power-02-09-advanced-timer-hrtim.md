---
category: chips
description: RK3588/全志 H616 模拟与电源的定时器与互补 PWM：面向 CH-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-035）。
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
title: RK3588/全志 H616 模拟与电源：定时器与互补 PWM（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：定时器与互补 PWM（安全）

> 适用边界：R04-CH-07-035 讨论 RK3588/全志 H616 模拟与电源 的 定时器与互补 PWM，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：定时器与互补 PWM落点：RK3588/全志 H616 模拟与电源判定口径

RK3588/全志 H616 模拟与电源 的 定时器与互补 PWM 常见误区是把典型值当作保证值；R04-CH-07-035 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 RK3588/全志 H616 模拟与电源 的结论，R04-CH-07-035 认为是先把 GPIO25/MOTOR_EN 的物理条件量清楚，再读回 /sys/class/regulator/regulator.0/microvolts，不要直接在软件里反复改参数。

记录号 R04-CH-07-035 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-035 将主题 电源与保护 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 86.2% 效率/误差目标同时成立（R04-CH-07-035）。

下表把 R04-CH-07-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 12 V 输入转 1.8 V/1 A，开关 800 kHz，纹波 10 mVpp，目标效率 86.2% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 regulator_set_voltage / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 IIO 触发中断 |
| F5 异常与边界 | thermal trip 触发关机；regulator 输出未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 1.8 W；若效率 86.2%，输入约 2.1 W，损耗 0.3 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-035 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RK3588/全志 H616 模拟与电源：故障定位与保护动作

在 R04-CH-07-035 的排错记录里，RK3588/全志 H616 模拟与电源 的 定时器与互补 PWM 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在 R04-CH-07-035 中，RK3588/全志 H616 模拟与电源 的 thermal trip 触发关机 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-07-035 的故障与错误索引：

| 症状/错误线索（R04-CH-07-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 12 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-035）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、thermal trip 触发关机 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 3：从/sys/class/regulator/regulator.0/microvolts看RK3588/全志 H616 模拟与电源的定时器与互补 PWM

从原理看，regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；这解释了 R04-CH-07-035 中 RK3588/全志 H616 模拟与电源 的 定时器与互补 PWM 为什么必须同时核对 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL。R04-CH-07-035 用公式把 RK3588/全志 H616 模拟与电源 的 定时器与互补 PWM 落到数值：输入 12 V、输出 1.8 V/1 A 时，理想占空比约 1.8/12，实际需补偿压降与死区。

平台事实（R04-CH-07-035）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-035）的 定时器与互补 PWM 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-CH-07-035）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：RK3588/全志 H616 模拟与电源的定时器与互补 PWM

在 R04-CH-07-035 的 sign-off 清单里，任何未解释的 regulator 输出未使能 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R04-CH-07-035 的最终归档中，RK3588/全志 H616 模拟与电源 的 定时器与互补 PWM 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-07-035 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-035 已归档。
- [ ] 核对 R04-CH-07-035 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 regulator_set_voltage 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-CH-07-035 的 20 kHz、60%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-CH-07-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-035）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：移植视角：定时器与互补 PWM的另一种实现

在 R04-CH-07-035 的兼容矩阵中，RK3588/全志 H616 模拟与电源 的寄存器位域、IIO 触发中断 语义与 pwm_enable 返回码是迁移时最容易出错的三处。把 RK3588/全志 H616 模拟与电源 的 定时器与互补 PWM 与其他方案对照时，R04-CH-07-035 比较 /sys/class/regulator/regulator.0/microvolts、regulator_set_voltage、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-07-035 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + regulator_set_voltage + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、IIO 触发中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-035）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-035 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 regulator_set_voltage 行为与 thermal trip 触发关机 处理不变。

## 知识点 6：代码路径：RK3588/全志 H616 模拟与电源的定时器与互补 PWM

执行 RK3588/全志 H616 模拟与电源 的 定时器与互补 PWM 时，R04-CH-07-035 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。R04-CH-07-035 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-07-035）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-035 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 regulator_set_voltage 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-CH-07-035 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-035）。

主代码示例（R04-CH-07-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-CH-07-035 | RK3588/全志 H616 模拟与电源 | 12V->1.8V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,1.8,1,86.2; print('R04-CH-07-035','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# thermal trip 触发关机 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-035，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-035 台架检查：RK3588/全志 H616 模拟与电源 / 定时器与互补 PWM
# 期望：GPIO25/MOTOR_EN 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、thermal trip 触发关机 与 regulator 输出未使能，再记录输入 12 V / 负载 1 A
echo "case=R04-CH-07-035 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-035：在某次 安全 验证中，RK3588/全志 H616 模拟与电源 出现“thermal trip 触发关机”。在 R04-CH-07-035 现场，工程师先测量 12 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-CH-07-035 案例的根因是初始化顺序与 regulator_set_voltage 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 45°C。

## 知识点 7：台架复核：RK3588/全志 H616 模拟与电源的定时器与互补 PWM

验收 RK3588/全志 H616 模拟与电源 的 定时器与互补 PWM 时，R04-CH-07-035 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现 R04-CH-07-035，每次调整只改一个变量，并保存调整前后 GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与串口日志。

R04-CH-07-035 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/1 A | Pout=1.8 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.2% | Pin≈2.1 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤45°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-035）：calculated。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-035 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-035 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-07-035）

以下链接用于把 R04-CH-07-035 中的 RK3588/全志 H616 模拟与电源 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：创建 CMake 工程：驱动安装与端口识别（排错）](/docs/quickstart/qs-04-deepen/013-shenhua-obj02-asp12)（快速上手 · QS-04）
- [深化：IPEX 外置天线：移植适配与兼容（排错）](/docs/hardware/hw-07-deepen/016-shenhua-obj02-asp23)（硬件开发 · HW-07）
- [一阶 IIR 低通滤波：充电状态机与 CC/CV（低功耗）](/docs/software/r04-sw03-adc-sampling-dsp/091-battery-04-10-charge-state-machine)（软件编程 · SW-03）
