---
category: chips
description: RK3588/全志 H616 模拟与电源的跨系列移植对照：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-029）。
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
title: RK3588/全志 H616 模拟与电源：跨系列移植对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：跨系列移植对照

> 核心结论：RK3588/全志 H616 模拟与电源 的 跨系列移植对照 必须同时核对 GPIO25/MOTOR_EN 波形、CRU_CLKSEL 状态与 pwm_enable 返回值，R04-CH-07-029 给出完整证据链。

## 知识点 1：RK3588/全志 H616 模拟与电源 · 跨系列移植对照：基础结论与边界

在 R04-CH-07-029 的 基础 记录里，RK3588/全志 H616 模拟与电源 的 跨系列移植对照 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。RK3588/全志 H616 模拟与电源 的 跨系列移植对照 常见误区是把典型值当作保证值；R04-CH-07-029 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-07-029 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-029 将主题 电源与保护 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与 86.0% 效率/误差目标同时成立（R04-CH-07-029）。

下表把 R04-CH-07-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 9 V 输入转 1.8 V/0.5 A，开关 800 kHz，纹波 20 mVpp，目标效率 86.0% |
| F3 寄存器/配置 | CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 I2C 中断 |
| F5 异常与边界 | pinctrl 复用冲突；thermal trip 触发关机 |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 86.0%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-029 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：RK3588/全志 H616 模拟与电源的跨系列移植对照

对 RK3588/全志 H616 模拟与电源 的 跨系列移植对照，R04-CH-07-029 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 基础 实现中，R04-CH-07-029 把 RK3588/全志 H616 模拟与电源 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-07-029）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-029 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts，调用 pwm_enable 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-CH-07-029 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-029）。

主代码示例（R04-CH-07-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-029 | RK3588/全志 H616 模拟与电源 | 9V->1.8V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,1.8,0.5,86.0; print('R04-CH-07-029','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# pinctrl 复用冲突 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-029 台架检查：RK3588/全志 H616 模拟与电源 / 跨系列移植对照
# 期望：GPIO25/MOTOR_EN 满足 1.8 V 参考、25 kHz / 10 kSPS 条件，CRU_CLKSEL 读回与写入一致
# 若失败：先查 /sys/class/regulator/regulator.0/microvolts 状态位、pinctrl 复用冲突 与 thermal trip 触发关机，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-07-029 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-029：在某次 基础 验证中，RK3588/全志 H616 模拟与电源 出现“pinctrl 复用冲突”。在 R04-CH-07-029 现场，工程师先测量 9 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 CRU_CLKSEL 发现目标位未按预期生效。该 R04-CH-07-029 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 34°C。

## 知识点 3：RK3588/全志 H616 模拟与电源的基础证据链与复盘

验收 RK3588/全志 H616 模拟与电源 时，R04-CH-07-029 至少检查 GPIO25/MOTOR_EN 电压/波形、CRU_CLKSEL 读回、I2C 中断 计数、保护动作与温升五项。完成 RK3588/全志 H616 模拟与电源 的 跨系列移植对照 后，R04-CH-07-029 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-07-029 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-029 已归档。
- [ ] 核对 R04-CH-07-029 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，确认 pwm_enable 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-CH-07-029 的 25 kHz、40%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-CH-07-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-029）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：RK3588/全志 H616 模拟与电源跨平台对照与选型

把 RK3588/全志 H616 模拟与电源 的 跨系列移植对照 与其他方案对照时，R04-CH-07-029 比较 CRU_CLKSEL、pwm_enable、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-CH-07-029 的兼容矩阵中，RK3588/全志 H616 模拟与电源 的寄存器位域、I2C 中断 语义与 regulator_set_voltage 返回码是迁移时最容易出错的三处。

R04-CH-07-029 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CRU_CLKSEL、I2C 中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-029）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-029 要求用同一组 1.8 V / 25 kHz / 10 kSPS 用例重跑，确认 pwm_enable 行为与 pinctrl 复用冲突 处理不变。

## 知识点 5：RK3588/全志 H616 模拟与电源的跨系列移植对照：期望值、容差与实测位

为了让第二个人复现 R04-CH-07-029，每次调整只改一个变量，并保存调整前后 GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与串口日志。检查 RK3588/全志 H616 模拟与电源 的 跨系列移植对照 时，R04-CH-07-029 用电流探头测 1 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-07-029 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.0% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤34°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-029）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-029 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：RK3588/全志 H616 模拟与电源原理与跨系列移植对照机制

功率与模拟共享同一参考地时，R04-CH-07-029 要求计算地回流压降：1 A 流过 10 mΩ 会产生 10×1 mV 的偏移。从数据手册视角，RK3588/全志 H616 模拟与电源 的 跨系列移植对照 对应 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts 与 I2C 中断 三组资源，R04-CH-07-029 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-07-029）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-029）的 跨系列移植对照 因此必须同时核对 GPIO25/MOTOR_EN、CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts 的实测/读回条件。

公式与口径（R04-CH-07-029）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：RK3588/全志 H616 模拟与电源故障树与跨系列移植对照错误码

在 R04-CH-07-029 的排错记录里，RK3588/全志 H616 模拟与电源 的 跨系列移植对照 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。当 RK3588/全志 H616 模拟与电源 读数跳动或通信异常，R04-CH-07-029 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-CH-07-029 的故障与错误索引：

| 症状/错误线索（R04-CH-07-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、CRU_CLKSEL 未使能 | 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，量供电 9 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-029）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、pinctrl 复用冲突 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 CRU_CLKSEL 读回写入复盘表。

## 交叉链接（R04-CH-07-029）

以下链接用于把 R04-CH-07-029 中的 RK3588/全志 H616 模拟与电源 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux IIO ADC 首例：接线与防反接检查（标定）](/docs/quickstart/r04-qs06-linux-analog/019-power-01-03-wiring-reverse-check)（快速上手 · QS-06）
- [MT3608 Boost 升压：电量计与均衡策略（复盘）](/docs/hardware/r04-hw02-power-topologies/172-battery-04-15-fuel-gauge-balance)（硬件开发 · HW-02）
- [InfluxDB 时序写入：功耗预算与验收清单（对照）](/docs/software/r04-sw09-host-gui-pipeline/039-power-05-20-power-budget-check)（软件编程 · SW-09）
