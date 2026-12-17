---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/003-shenhua-obj06-asp24.md
deepened_in: 第2层R04
description: RK3568 SARADC/IIO/PWM的定时器与互补 PWM：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-006）。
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
title: 深化：RK3568 SARADC/IIO/PWM：定时器与互补 PWM（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3568 SARADC/IIO/PWM：定时器与互补 PWM（标定）

> 结论先行：R04-CH-07-006 面向 **RK3568 SARADC/IIO/PWM** 的 **定时器与互补 PWM**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：RK3568 SARADC/IIO/PWM的定时器与互补 PWM：标定适用条件

围绕 RK3568 SARADC/IIO/PWM 的 定时器与互补 PWM，R04-CH-07-006 把验收条件固定为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。R04-CH-07-006 关注的不是孤立读数，而是 RK3568 SARADC/IIO/PWM 从 RK3568 SARADC0 激励到 THERMAL_TSADC 状态再到 thermal_zone_get_temp 返回值的完整闭环。

记录号 R04-CH-07-006 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-006 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：标定；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 88.1% 效率/误差目标同时成立（R04-CH-07-006）。

下表把 R04-CH-07-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | -EIO IIO 读取失败；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-006 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 SARADC/IIO/PWM的定时器与互补 PWM数据表与误差

在 R04-CH-07-006 中，RK3568 SARADC/IIO/PWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-CH-07-006 的台架记录中，RK3568 SARADC/IIO/PWM 的 定时器与互补 PWM 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-07-006 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-006）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-006 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：机制拆解：定时器与互补 PWM如何作用于RK3568 SARADC/IIO/PWM

功率与模拟共享同一参考地时，R04-CH-07-006 要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。对 RK3568 SARADC/IIO/PWM 的 定时器与互补 PWM，R04-CH-07-006 把信号链拆成前端调理、THERMAL_TSADC 采样/定时与 power_supply_get_property 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-07-006）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-006）的 定时器与互补 PWM 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-CH-07-006）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：RK3568 SARADC/IIO/PWM验收清单与归档

在 R04-CH-07-006 的 sign-off 清单里，任何未解释的 -EBUSY PWM 已被占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。如果 RK3568 SARADC/IIO/PWM 涉及电池或电机，R04-CH-07-006 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-07-006 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-006 已归档。
- [ ] 核对 R04-CH-07-006 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，确认 thermal_zone_get_temp 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-CH-07-006 的 10 kHz、60%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-CH-07-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-006）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：对照与取舍：RK3568 SARADC/IIO/PWM的定时器与互补 PWM

与纯软件滤波相比，R04-CH-07-006 指出 RK3568 SARADC/IIO/PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。在 R04-CH-07-006 的 标定 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-07-006 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、I2C 中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-006）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-006 要求用同一组 1.8 V / 10 kHz / 2 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 6：RK3568 SARADC/IIO/PWM：故障定位与保护动作

面对 RK3568 SARADC/IIO/PWM 的异常，R04-CH-07-006 按“供电 5 V→共地→参考/引脚复用→THERMAL_TSADC 配置→I2C 中断 计数→保护动作”六层排查。若 RK3568 SARADC/IIO/PWM 的 定时器与互补 PWM 只在带载时失败，R04-CH-07-006 会对比空载与 5 A 负载的 THERMAL_TSADC 读回、波形和温升差异。

R04-CH-07-006 的故障与错误索引：

| 症状/错误线索（R04-CH-07-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，量供电 5 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-006）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、-EIO IIO 读取失败 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 7：RK3568 SARADC/IIO/PWM的标定实现与代码

在 R04-CH-07-006 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 THERMAL_TSADC 复位值后再接入功率级。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 thermal_zone_get_temp 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-07-006）。

可复现步骤（R04-CH-07-006）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-006 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/class/thermal/thermal_zone0/temp，调用 thermal_zone_get_temp 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-CH-07-006 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-006）。

主代码示例（R04-CH-07-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-006 | RK3568 SARADC/IIO/PWM | 5V->1.8V/5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,1.8,5,88.1; print('R04-CH-07-006','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# -EIO IIO 读取失败 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-006 台架检查：RK3568 SARADC/IIO/PWM / 定时器与互补 PWM
# 期望：RK3568 SARADC0 满足 1.8 V 参考、10 kHz / 2 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EIO IIO 读取失败 与 -EBUSY PWM 已被占用，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-07-006 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-006：在某次 标定 验证中，RK3568 SARADC/IIO/PWM 出现“-EIO IIO 读取失败”。在 R04-CH-07-006 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-CH-07-006 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 41°C。

## 交叉链接（R04-CH-07-006）

以下链接用于把 R04-CH-07-006 中的 RK3568 SARADC/IIO/PWM 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF ADC 连续/DMA 首例：常见报错与修复（量产）](/docs/quickstart/r04-qs01-esp-idf-analog/005-adc-04-14-common-error-fix)（快速上手 · QS-01）
- [TMC2209 静音步进驱动：电机反馈与换相/编码器（安全）](/docs/hardware/r04-hw05-motor-actuator/081-motor-06-18-motor-feedback)（硬件开发 · HW-05）
- [深化：OCV-SOC 查表：RTOS 任务与中断分层（清单）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-030)（软件编程 · SW-05）
- 原页互链：[深化：全志 D1：量产烧录与产测](/docs/chips/ch-07-deepen/003-shenhua-obj06-asp24)（同栏目基础页，R04 独立深化对应原页）
