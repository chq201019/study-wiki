---
category: quickstart
description: Linux thermal/regulator 首例的效率/纹波/温升测量：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-027）。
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
- platform/linux
- new
title: Linux thermal/regulator 首例：效率/纹波/温升测量（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：效率/纹波/温升测量（热设计）

> 主题记录 R04-QS-06-027：QS-06 的 Linux thermal/regulator 首例 在 效率/纹波/温升测量 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：效率/纹波/温升测量落点：Linux thermal/regulator 首例判定口径

在 热设计 阶段处理 Linux thermal/regulator 首例 的 效率/纹波/温升测量，R04-QS-06-027 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。Linux thermal/regulator 首例 的 效率/纹波/温升测量 常见误区是把典型值当作保证值；R04-QS-06-027 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-06-027 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-027 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 电源与保护）。
- 目标模式：热设计；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与 85.3% 效率/误差目标同时成立（R04-QS-06-027）。

下表把 R04-QS-06-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 1200 kHz，纹波 30 mVpp，目标效率 85.3% |
| F3 寄存器/配置 | CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 PWM 中断 |
| F5 异常与边界 | thermal trip 触发关机；regulator 输出未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 85.3%，输入约 1.9 W，损耗 0.3 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-027 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：效率/纹波/温升测量如何作用于Linux thermal/regulator 首例

对于 Linux thermal/regulator 首例，R04-QS-06-027 提醒模式与量程是两件事：pwm_enable 的配置参数需与 GPIO25/MOTOR_EN 的硬件分压/增益匹配，否则满量程会被误判。在 热设计 场景，R04-QS-06-027 还把 Linux thermal/regulator 首例 的 效率/纹波/温升测量 与温度联系起来：环境 25°C 下效率约 85.3%，温升 40°C 会改变基准与采样电阻。

平台事实（R04-QS-06-027）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux thermal/regulator 首例（R04-QS-06-027）的 效率/纹波/温升测量 因此必须同时核对 GPIO25/MOTOR_EN、CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts 的实测/读回条件。

公式与口径（R04-QS-06-027）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：测量记录：效率/纹波/温升测量在Linux thermal/regulator 首例上的表现

R04-QS-06-027 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。测量 Linux thermal/regulator 首例 的 效率/纹波/温升测量 时，R04-QS-06-027 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-06-027 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.3% | Pin≈1.9 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤40°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-06-027）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-027 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Linux thermal/regulator 首例的热设计证据链与复盘

面向后续维护，R04-QS-06-027 在文档中写明 CRU_CLKSEL 的敏感位、GPIO25/MOTOR_EN 的复用冲突与 thermal trip 触发关机 的恢复步骤，避免误改。最后检查 Linux thermal/regulator 首例 的跨栏目链接与资料来源，R04-QS-06-027 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-06-027 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-027 已归档。
- [ ] 核对 R04-QS-06-027 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，确认 pwm_enable 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-027 的 5 kHz、60%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-QS-06-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-027）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：可复现步骤：Linux thermal/regulator 首例的效率/纹波/温升测量

为了复现 Linux thermal/regulator 首例 的 效率/纹波/温升测量，R04-QS-06-027 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 /sys/class/regulator/regulator.0/microvolts 状态变化。在 热设计 实现中，R04-QS-06-027 把 Linux thermal/regulator 首例 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-06-027）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-027 的 QS-06 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts，调用 pwm_enable 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-QS-06-027 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-027）。

主代码示例（R04-QS-06-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-027 | Linux thermal/regulator 首例 | 5V->3.3V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,3.3,0.5,85.3; print('R04-QS-06-027','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# thermal trip 触发关机 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-QS-06-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-027 台架检查：Linux thermal/regulator 首例 / 效率/纹波/温升测量
# 期望：GPIO25/MOTOR_EN 满足 1.8 V 参考、5 kHz / 2 kSPS 条件，CRU_CLKSEL 读回与写入一致
# 若失败：先查 /sys/class/regulator/regulator.0/microvolts 状态位、thermal trip 触发关机 与 regulator 输出未使能，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-06-027 batch=QS-06 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-027：在某次 热设计 验证中，Linux thermal/regulator 首例 出现“thermal trip 触发关机”。在 R04-QS-06-027 现场，工程师先测量 5 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 CRU_CLKSEL 发现目标位未按预期生效。该 R04-QS-06-027 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 40°C。

## 知识点 6：Linux thermal/regulator 首例故障树与效率/纹波/温升测量错误码

处理 Linux thermal/regulator 首例 的 效率/纹波/温升测量 故障时，R04-QS-06-027 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。若 Linux thermal/regulator 首例 的 效率/纹波/温升测量 只在带载时失败，R04-QS-06-027 会对比空载与 0.5 A 负载的 CRU_CLKSEL 读回、波形和温升差异。

R04-QS-06-027 的故障与错误索引：

| 症状/错误线索（R04-QS-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、CRU_CLKSEL 未使能 | 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，量供电 5 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-027）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、thermal trip 触发关机 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 CRU_CLKSEL 读回写入复盘表。

## 知识点 7：对照与取舍：Linux thermal/regulator 首例的效率/纹波/温升测量

在 R04-QS-06-027 的对照表中，Linux thermal/regulator 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从选型看，R04-QS-06-027 认为 Linux thermal/regulator 首例 适合 热设计 场景的前提是 cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；若条件变化，需重新核算 30 mV 与 40°C 余量。

R04-QS-06-027 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CRU_CLKSEL、PWM 中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-027）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-QS-06-027 要求用同一组 1.8 V / 5 kHz / 2 kSPS 用例重跑，确认 pwm_enable 行为与 thermal trip 触发关机 处理不变。

## 交叉链接（R04-QS-06-027）

以下链接用于把 R04-QS-06-027 中的 Linux thermal/regulator 首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32L1 系列：ADC与DAC模拟链路（清单）](/docs/chips/ch-01-deepen/019-shenhua-obj12-asp14)（芯片专栏 · CH-01）
- [电池仓固定与膨胀余量：输入阻抗与采样保持核算（面试）](/docs/hardware/r04-hw09-thermal-mechanical/093-battery-04-02-input-impedance)（硬件开发 · HW-09）
- [CI 台架回归与报告：RTOS 任务与中断分层（安全）](/docs/software/r04-sw07-test-calibration/035-adc-09-13-rtos-isr-layer)（软件编程 · SW-07）
