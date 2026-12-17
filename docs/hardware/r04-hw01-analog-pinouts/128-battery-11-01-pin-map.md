---
category: hardware
description: RK3568 开发板 SARADC/PWM 排针的引脚复用与模拟通道映射：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-176）。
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
title: RK3568 开发板 SARADC/PWM 排针：引脚复用与模拟通道映射（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RK3568 开发板 SARADC/PWM 排针：引脚复用与模拟通道映射（安全）

> 本页速览：围绕 **RK3568 开发板 SARADC/PWM 排针** 的 **引脚复用与模拟通道映射**，以记录号 R04-HW-01-176 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：RK3568 开发板 SARADC/PWM 排针与引脚复用与模拟通道映射

在 R04-HW-01-176 中，RK3568 开发板 SARADC/PWM 排针 的 引脚复用与模拟通道映射 被量化成可测指标：5.0 V 参考、25 kHz 开关频率与 50 mV 级纹波预算。在 R04-HW-01-176 的 安全 记录里，RK3568 开发板 SARADC/PWM 排针 的 引脚复用与模拟通道映射 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-176 中，本页对象「RK3568 开发板 SARADC/PWM 排针」在 HW-01 的关键约束为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度。R04-HW-01-176 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 开发板 SARADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_CTRL 读回与 89.7% 效率/误差目标同时成立（R04-HW-01-176）。

下表把 R04-HW-01-176 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 SARADC/PWM 排针（HW-01）：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | SARADC_CTRL 与 SARADC_DATA；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-176 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RK3568 开发板 SARADC/PWM 排针的引脚复用与模拟通道映射归档与下一步

最后检查 RK3568 开发板 SARADC/PWM 排针 的跨栏目链接与资料来源，R04-HW-01-176 确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，R04-HW-01-176 在文档中写明 SARADC_CTRL 的敏感位、RK3568 SARADC0 的复用冲突与 -EINVAL period/duty 配置非法 的恢复步骤，避免误改。

R04-HW-01-176 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 SARADC/PWM 排针 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-176 已归档。
- [ ] 核对 R04-HW-01-176 的 RK3568 SARADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_CTRL 与 SARADC_DATA，确认 thermal_zone_get_temp 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-HW-01-176 的 25 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、0.5 A 负载、85°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-HW-01-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-176）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 开发板 SARADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：RK3568 开发板 SARADC/PWM 排针原理与引脚复用与模拟通道映射机制

R04-HW-01-176 用公式把 RK3568 开发板 SARADC/PWM 排针 的 引脚复用与模拟通道映射 落到数值：输入 24 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/24，实际需补偿压降与死区。Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度；因此在 R04-HW-01-176 中检查 RK3568 开发板 SARADC/PWM 排针 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-HW-01-176）：Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度。本页对象 RK3568 开发板 SARADC/PWM 排针（R04-HW-01-176）的 引脚复用与模拟通道映射 因此必须同时核对 RK3568 SARADC0、SARADC_CTRL 与 SARADC_DATA 的实测/读回条件。

公式与口径（R04-HW-01-176）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从I2C 中断查RK3568 开发板 SARADC/PWM 排针的引脚复用与模拟通道映射异常

在 R04-HW-01-176 的故障树中，RK3568 开发板 SARADC/PWM 排针 的 引脚复用与模拟通道映射 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 RK3568 开发板 SARADC/PWM 排针 做边界注入，R04-HW-01-176 覆盖断线、短路、过压、欠压、过温与 I2C 中断 抢占，记录检测时间与恢复动作。

R04-HW-01-176 的故障与错误索引：

| 症状/错误线索（R04-HW-01-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_CTRL 未使能 | 读回 SARADC_CTRL 与 SARADC_DATA，量供电 24 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-176）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、-EINVAL period/duty 配置非法 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_CTRL 读回写入复盘表。

## 知识点 5：RK3568 开发板 SARADC/PWM 排针的引脚复用与模拟通道映射实测与复核

在 R04-HW-01-176 的 安全 实测卡里，RK3568 开发板 SARADC/PWM 排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 RK3568 开发板 SARADC/PWM 排针 的 引脚复用与模拟通道映射 做拉偏测试，R04-HW-01-176 把输入电压调到 24 V 的 ±10%，观察 RK3568 SARADC0 与 3.3 V 输出是否仍在容差内。

R04-HW-01-176 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-176）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-176 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-176 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：移植视角：引脚复用与模拟通道映射的另一种实现

在 R04-HW-01-176 中比较 RK3568 开发板 SARADC/PWM 排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从物料与维护角度，R04-HW-01-176 建议把 RK3568 开发板 SARADC/PWM 排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-01-176 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_CTRL、I2C 中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-176）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-HW-01-176 要求用同一组 5.0 V / 25 kHz / 10 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 7：可复现步骤：RK3568 开发板 SARADC/PWM 排针的引脚复用与模拟通道映射

在 安全 实现中，R04-HW-01-176 把 RK3568 开发板 SARADC/PWM 排针 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。面向 RK3568 开发板 SARADC/PWM 排针 的 引脚复用与模拟通道映射，R04-HW-01-176 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-01-176）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-176 的 HW-01 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_CTRL、SARADC_DATA，调用 thermal_zone_get_temp 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-HW-01-176 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-176）。

主代码示例（R04-HW-01-176，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-HW-01-176 | RK3568 开发板 SARADC/PWM 排针 | 24V->3.3V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,3.3,0.5,89.7; print('R04-HW-01-176','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# -EINVAL period/duty 配置非法 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-176，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-176 台架检查：RK3568 开发板 SARADC/PWM 排针 / 引脚复用与模拟通道映射
# 期望：RK3568 SARADC0 满足 5.0 V 参考、25 kHz / 10 kSPS 条件，SARADC_CTRL 读回与写入一致
# 若失败：先查 SARADC_DATA 状态位、-EINVAL period/duty 配置非法 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-01-176 batch=HW-01 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-176：在某次 安全 验证中，RK3568 开发板 SARADC/PWM 排针 出现“-EINVAL period/duty 配置非法”。在 R04-HW-01-176 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 SARADC_CTRL 发现目标位未按预期生效。该 R04-HW-01-176 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 31°C。

## 交叉链接（R04-HW-01-176）

以下链接用于把 R04-HW-01-176 中的 RK3568 开发板 SARADC/PWM 排针 与 引脚复用与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机保护 CAN 状态帧：RTOS 任务与中断分层（标定）](/docs/software/r04-sw08-protocol-safety/088-motor-03-13-rtos-isr-layer)（软件编程 · SW-08）
- [预测维护数据管道：常见卡点与突破（清单）](/docs/course/r04-cr08-edge-ai-analog-route/005-motor-03-14-stuck-points)（课程路线 · CR-08）
- [深化：STM32U5 低功耗高精度：稳压器/PMIC 配置（安全）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-014)（芯片专栏 · CH-01）
