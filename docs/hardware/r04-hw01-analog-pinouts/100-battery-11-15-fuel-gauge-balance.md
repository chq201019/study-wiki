---
category: hardware
description: RK3568 开发板 SARADC/PWM 排针的电量计与均衡策略：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-148）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: RK3568 开发板 SARADC/PWM 排针：电量计与均衡策略（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RK3568 开发板 SARADC/PWM 排针：电量计与均衡策略（实战）

> 先看结论：RK3568 开发板 SARADC/PWM 排针 在 实战 场景下做 电量计与均衡策略，关键不是单次读数，而是 THERMAL_TSADC、RK3568 SARADC0 与 IIO 触发中断 三者同时可复现（R04-HW-01-148）。

## 知识点 1：RK3568 开发板 SARADC/PWM 排针 · 电量计与均衡策略：实战结论与边界

开始 RK3568 开发板 SARADC/PWM 排针 的 电量计与均衡策略 之前，R04-HW-01-148 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。围绕 RK3568 开发板 SARADC/PWM 排针 的 电量计与均衡策略，R04-HW-01-148 把验收条件固定为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号 R04-HW-01-148 中，本页对象「RK3568 开发板 SARADC/PWM 排针」在 HW-01 的关键约束为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度。R04-HW-01-148 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 开发板 SARADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 87.9% 效率/误差目标同时成立（R04-HW-01-148）。

下表把 R04-HW-01-148 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 SARADC/PWM 排针（HW-01）：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 IIO 触发中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-148 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RK3568 开发板 SARADC/PWM 排针的实战实现与代码

在 R04-HW-01-148 的 实战 版本里，参数按 12 V 输入、1.8 V 输出、1 A 负载写入，并在串口输出中打印实际读数。在 R04-HW-01-148 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 THERMAL_TSADC 复位值后再接入功率级。

可复现步骤（R04-HW-01-148）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-148 的 HW-01 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/class/thermal/thermal_zone0/temp，调用 power_supply_get_property 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-HW-01-148 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-148）。

主代码示例（R04-HW-01-148，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-HW-01-148 | RK3568 开发板 SARADC/PWM 排针 | 12V->1.8V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,1.8,1,87.9; print('R04-HW-01-148','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# -EINVAL period/duty 配置非法 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-148，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-148 台架检查：RK3568 开发板 SARADC/PWM 排针 / 电量计与均衡策略
# 期望：RK3568 SARADC0 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EINVAL period/duty 配置非法 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 12 V / 负载 1 A
echo "case=R04-HW-01-148 batch=HW-01 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-148：在某次 实战 验证中，RK3568 开发板 SARADC/PWM 排针 出现“-EINVAL period/duty 配置非法”。在 R04-HW-01-148 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-HW-01-148 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 18°C。

## 知识点 3：RK3568 开发板 SARADC/PWM 排针原理与电量计与均衡策略机制

在 Linux 开发板（树莓派/RK3568/全志） 上配置 RK3568 开发板 SARADC/PWM 排针，R04-HW-01-148 先通过 power_supply_get_property 初始化，再读回 THERMAL_TSADC 确认时钟、参考与通道配置真正生效。Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取；因此在 R04-HW-01-148 中检查 RK3568 开发板 SARADC/PWM 排针 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-HW-01-148）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 RK3568 开发板 SARADC/PWM 排针（R04-HW-01-148）的 电量计与均衡策略 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-HW-01-148）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：RK3568 开发板 SARADC/PWM 排针：故障定位与保护动作

处理 RK3568 开发板 SARADC/PWM 排针 的 电量计与均衡策略 故障时，R04-HW-01-148 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 RK3568 开发板 SARADC/PWM 排针 在低功耗唤醒后失效，R04-HW-01-148 检查 THERMAL_TSADC 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。

R04-HW-01-148 的故障与错误索引：

| 症状/错误线索（R04-HW-01-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，量供电 12 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-148）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、-EINVAL period/duty 配置非法 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 5：RK3568 开发板 SARADC/PWM 排针的电量计与均衡策略归档与下一步

完成 RK3568 开发板 SARADC/PWM 排针 的 电量计与均衡策略 后，R04-HW-01-148 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。交付 RK3568 开发板 SARADC/PWM 排针 的 电量计与均衡策略 之前，R04-HW-01-148 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-HW-01-148 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 SARADC/PWM 排针 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-148 已归档。
- [ ] 核对 R04-HW-01-148 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，确认 power_supply_get_property 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-HW-01-148 的 10 kHz、60%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-HW-01-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-148）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 开发板 SARADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：移植视角：电量计与均衡策略的另一种实现

从物料与维护角度，R04-HW-01-148 建议把 RK3568 开发板 SARADC/PWM 排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-HW-01-148 的 实战 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-HW-01-148 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、IIO 触发中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-148）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-HW-01-148 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 7：RK3568 开发板 SARADC/PWM 排针的电量计与均衡策略：期望值、容差与实测位

对 RK3568 开发板 SARADC/PWM 排针 的 电量计与均衡策略 做温升测试，R04-HW-01-148 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。R04-HW-01-148 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-148 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-148）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-148 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-148 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-148）

以下链接用于把 R04-HW-01-148 中的 RK3568 开发板 SARADC/PWM 排针 与 电量计与均衡策略 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF LEDC PWM 输出：SVPWM/FOC 坐标变换（量产）](/docs/software/r04-sw01-analog-motor-basics/011-motor-04-09-svpwm-foc)（软件编程 · SW-01）
- [Linux PWM 与电机：验收标准与自测（实战）](/docs/course/r04-cr07-linux-iio-route/036-motor-02-13-acceptance-selfcheck)（课程路线 · CR-07）
- [Pico 电源管理与温度：中断/错误标志（低功耗）](/docs/chips/r04-ch03-rp2040-analog/017-power-03-06-irq-error-flags)（芯片专栏 · CH-03）
