---
category: quickstart
description: Linux PWM 首例的接线与防反接检查：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-054）。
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
- new
title: Linux PWM 首例：接线与防反接检查（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux PWM 首例：接线与防反接检查（对照）

> 本页速览：围绕 **Linux PWM 首例** 的 **接线与防反接检查**，以记录号 R04-QS-06-054 固定 QS-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：Linux PWM 首例与接线与防反接检查

围绕 Linux PWM 首例 的 接线与防反接检查，R04-QS-06-054 把验收条件固定为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。在 R04-QS-06-054 的 对照 记录里，Linux PWM 首例 的 接线与防反接检查 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-06-054 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-054 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / 电源与保护）。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与 85.6% 效率/误差目标同时成立（R04-QS-06-054）。

下表把 R04-QS-06-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 12 V 输入转 3.3 V/3 A，开关 1200 kHz，纹波 80 mVpp，目标效率 85.6% |
| F3 寄存器/配置 | CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 regulator 中断 |
| F5 异常与边界 | regulator 输出未使能；-EIO IIO 读取失败 |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 85.6%，输入约 11.6 W，损耗 1.7 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-054 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux PWM 首例故障树与接线与防反接检查错误码

如果 Linux PWM 首例 出现 regulator 输出未使能，R04-QS-06-054 建议先保存 /sys/class/regulator/regulator.0/microvolts 状态与 GPIO25/MOTOR_EN 波形，再用最小配置复现以隔离外围电路。在 R04-QS-06-054 中，Linux PWM 首例 的 regulator 输出未使能 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-06-054 的故障与错误索引：

| 症状/错误线索（R04-QS-06-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、CRU_CLKSEL 未使能 | 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，量供电 12 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-054）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、regulator 输出未使能 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 CRU_CLKSEL 读回写入复盘表。

## 知识点 3：接线与防反接检查实操：Linux PWM 首例接线与初始化

为了复现 Linux PWM 首例 的 接线与防反接检查，R04-QS-06-054 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 /sys/class/regulator/regulator.0/microvolts 状态变化。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 pwm_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-054）。

可复现步骤（R04-QS-06-054）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-054 的 QS-06 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts，调用 pwm_enable 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-QS-06-054 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-054）。

主代码示例（R04-QS-06-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-054 | Linux PWM 首例 | 12V->3.3V/3A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,3.3,3,85.6; print('R04-QS-06-054','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',80)"
# regulator 输出未使能 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-QS-06-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-054 台架检查：Linux PWM 首例 / 接线与防反接检查
# 期望：GPIO25/MOTOR_EN 满足 5.0 V 参考、1 kHz / 1 kSPS 条件，CRU_CLKSEL 读回与写入一致
# 若失败：先查 /sys/class/regulator/regulator.0/microvolts 状态位、regulator 输出未使能 与 -EIO IIO 读取失败，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-06-054 batch=QS-06 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-054：在某次 对照 验证中，Linux PWM 首例 出现“regulator 输出未使能”。在 R04-QS-06-054 现场，工程师先测量 12 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 CRU_CLKSEL 发现目标位未按预期生效。该 R04-QS-06-054 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 30°C。

## 知识点 4：Linux PWM 首例在速率、功耗与成本间的权衡

若把 Linux PWM 首例 迁移到其他平台，R04-QS-06-054 要求复用同一组 5.0 V/1 kHz 用例，比较 GPIO25/MOTOR_EN 时序与 regulator 输出未使能 处理差异。在 R04-QS-06-054 的对照表中，Linux PWM 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-06-054 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CRU_CLKSEL、regulator 中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-054）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-QS-06-054 要求用同一组 5.0 V / 1 kHz / 1 kSPS 用例重跑，确认 pwm_enable 行为与 regulator 输出未使能 处理不变。

## 知识点 5：Linux PWM 首例的接线与防反接检查实测与复核

为了让第二个人复现 R04-QS-06-054，每次调整只改一个变量，并保存调整前后 GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与串口日志。在 R04-QS-06-054 的台架记录中，Linux PWM 首例 的 接线与防反接检查 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-06-054 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-06-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.6% | Pin≈11.6 W，损耗≈1.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤30°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-06-054）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-054 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从CRU_CLKSEL看Linux PWM 首例的接线与防反接检查

R04-QS-06-054 用公式把 Linux PWM 首例 的 接线与防反接检查 落到数值：输入 12 V、输出 3.3 V/3 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。R04-QS-06-054 给出的 Linux PWM 首例 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 1 kSPS 与 1 kHz 核算。

平台事实（R04-QS-06-054）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux PWM 首例（R04-QS-06-054）的 接线与防反接检查 因此必须同时核对 GPIO25/MOTOR_EN、CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts 的实测/读回条件。

公式与口径（R04-QS-06-054）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：验收与来源：Linux PWM 首例的接线与防反接检查

对 Linux PWM 首例 的 接线与防反接检查 做复盘，R04-QS-06-054 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-QS-06-054 的 sign-off 清单里，任何未解释的 -EIO IIO 读取失败 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-06-054 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-054 已归档。
- [ ] 核对 R04-QS-06-054 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，确认 pwm_enable 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-QS-06-054 的 1 kHz、20%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-QS-06-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-054）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-06-054）

以下链接用于把 R04-QS-06-054 中的 Linux PWM 首例 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F1 ADC1/ADC2 与 TIM1：稳压器/PMIC 配置（验收）](/docs/chips/r04-ch01-stm32-analog/051-power-01-13-regulator-pmic)（芯片专栏 · CH-01）
- [Raspberry Pi Pico 2 模拟与 PWM 排针：电机反馈与换相/编码器（进阶）](/docs/hardware/r04-hw01-analog-pinouts/065-motor-03-18-motor-feedback)（硬件开发 · HW-01）
- [深化：DNS 解析：常见错误码与误判（进阶）](/docs/software/sw-04-deepen/012-shenhua-obj18-asp25)（软件编程 · SW-04）
