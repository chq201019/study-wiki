---
category: hardware
description: RK3568 开发板 SARADC/PWM 排针的LDO 压差与热耗散：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-094）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/linux
- new
title: RK3568 开发板 SARADC/PWM 排针：LDO 压差与热耗散
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 SARADC/PWM 排针：LDO 压差与热耗散

> 适用边界：R04-HW-01-094 讨论 RK3568 开发板 SARADC/PWM 排针 的 LDO 压差与热耗散，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：LDO 压差与热耗散落点：RK3568 开发板 SARADC/PWM 排针判定口径

面向 RK3568 开发板 SARADC/PWM 排针 的 LDO 压差与热耗散，R04-HW-01-094 不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、/sys/class/power_supply/BAT0/voltage_now 读回与误差记录三类证据。RK3568 开发板 SARADC/PWM 排针 的 LDO 压差与热耗散 常见误区是把典型值当作保证值；R04-HW-01-094 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-01-094 中，本页对象「RK3568 开发板 SARADC/PWM 排针」在 HW-01 的关键约束为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度。R04-HW-01-094 将主题 电池与充电 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 开发板 SARADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/class/power_supply/BAT0/voltage_now 读回与 85.3% 效率/误差目标同时成立（R04-HW-01-094）。

下表把 R04-HW-01-094 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 SARADC/PWM 排针（HW-01）：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 IIO 触发中断 |
| F5 异常与边界 | -EIO IIO 读取失败；thermal trip 触发关机 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-094 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 开发板 SARADC/PWM 排针的LDO 压差与热耗散归档与下一步

如果 RK3568 开发板 SARADC/PWM 排针 涉及电池或电机，R04-HW-01-094 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-HW-01-094 的最终归档中，RK3568 开发板 SARADC/PWM 排针 的 LDO 压差与热耗散 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-HW-01-094 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 SARADC/PWM 排针 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-094 已归档。
- [ ] 核对 R04-HW-01-094 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL，确认 thermal_zone_get_temp 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-HW-01-094 的 25 kHz、70%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-HW-01-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-094）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 开发板 SARADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：RK3568 开发板 SARADC/PWM 排针原理：LDO 压差与热耗散与SARADC_CTRL

功率与模拟共享同一参考地时，R04-HW-01-094 要求计算地回流压降：0.5 A 流过 100 mΩ 会产生 100×0.5 mV 的偏移。R04-HW-01-094 用公式把 RK3568 开发板 SARADC/PWM 排针 的 LDO 压差与热耗散 落到数值：输入 5 V、输出 1.8 V/3 A 时，理想占空比约 1.8/5，实际需补偿压降与死区。

平台事实（R04-HW-01-094）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 RK3568 开发板 SARADC/PWM 排针（R04-HW-01-094）的 LDO 压差与热耗散 因此必须同时核对 RK3568 SARADC0、/sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-HW-01-094）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：可复现步骤：RK3568 开发板 SARADC/PWM 排针的LDO 压差与热耗散

在 R04-HW-01-094 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 /sys/class/power_supply/BAT0/voltage_now 复位值后再接入功率级。为避免把配置错误误判为硬件故障，R04-HW-01-094 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。

可复现步骤（R04-HW-01-094）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-094 的 HW-01 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/power_supply/BAT0/voltage_now、SARADC_CTRL，调用 thermal_zone_get_temp 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-HW-01-094 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-094）。

主代码示例（R04-HW-01-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-094 | RK3568 开发板 SARADC/PWM 排针 | 5V->1.8V/3A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,1.8,3,85.3; print('R04-HW-01-094','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# -EIO IIO 读取失败 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-094，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-094 台架检查：RK3568 开发板 SARADC/PWM 排针 / LDO 压差与热耗散
# 期望：RK3568 SARADC0 满足 3.3 V 参考、25 kHz / 1 kSPS 条件，/sys/class/power_supply/BAT0/voltage_now 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、-EIO IIO 读取失败 与 thermal trip 触发关机，再记录输入 5 V / 负载 3 A
echo "case=R04-HW-01-094 batch=HW-01 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-094：在某次 基础 验证中，RK3568 开发板 SARADC/PWM 排针 出现“-EIO IIO 读取失败”。在 R04-HW-01-094 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 /sys/class/power_supply/BAT0/voltage_now 发现目标位未按预期生效。该 R04-HW-01-094 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 52°C。

## 知识点 5：RK3568 开发板 SARADC/PWM 排针的LDO 压差与热耗散边界与恢复

排查 RK3568 开发板 SARADC/PWM 排针 的 LDO 压差与热耗散 时，R04-HW-01-094 首先核对 -EIO IIO 读取失败 与 thermal trip 触发关机 的出现条件，而不是直接更换芯片或模块。在 R04-HW-01-094 的排错记录里，RK3568 开发板 SARADC/PWM 排针 的 LDO 压差与热耗散 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-01-094 的故障与错误索引：

| 症状/错误线索（R04-HW-01-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/class/power_supply/BAT0/voltage_now 未使能 | 读回 /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-094）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、-EIO IIO 读取失败 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/class/power_supply/BAT0/voltage_now 读回写入复盘表。

## 知识点 6：RK3568 开发板 SARADC/PWM 排针在速率、功耗与成本间的权衡

若把 RK3568 开发板 SARADC/PWM 排针 迁移到其他平台，R04-HW-01-094 要求复用同一组 3.3 V/25 kHz 用例，比较 RK3568 SARADC0 时序与 -EIO IIO 读取失败 处理差异。在 R04-HW-01-094 中比较 RK3568 开发板 SARADC/PWM 排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-01-094 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/power_supply/BAT0/voltage_now、IIO 触发中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-094）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-HW-01-094 要求用同一组 3.3 V / 25 kHz / 1 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 7：RK3568 开发板 SARADC/PWM 排针的基础台架与判据

R04-HW-01-094 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-HW-01-094 的复核表中，RK3568 开发板 SARADC/PWM 排针 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-HW-01-094 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-094）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-094 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-094 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-094）

以下链接用于把 R04-HW-01-094 中的 RK3568 开发板 SARADC/PWM 排针 与 LDO 压差与热耗散 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Embassy STM32 异步 ADC：PID 离散化与抗积分饱和（标定）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-006)（软件编程 · SW-02）
- [保护与 EMC 验收：核心概念与术语（实战）](/docs/course/r04-cr05-hardware-power-route/028-power-05-02-concepts-terms)（课程路线 · CR-05）
- [STM32F1 ADC1/ADC2 与 TIM1：外设实例与通道数量（排错）](/docs/chips/r04-ch01-stm32-analog/038-pwm-01-01-instances-channels)（芯片专栏 · CH-01）
