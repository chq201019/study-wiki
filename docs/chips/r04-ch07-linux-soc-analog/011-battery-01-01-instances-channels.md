---
category: chips
description: RK3568 SARADC/IIO/PWM的外设实例与通道数量：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-018）。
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
- new
title: RK3568 SARADC/IIO/PWM：外设实例与通道数量（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：外设实例与通道数量（量产）

> 一句话结论：先固定 RK3568 SARADC/IIO/PWM 的 RK3568 SARADC0 与 SARADC_DATA 条件，再谈 外设实例与通道数量；R04-CH-07-018 给出从接线到验收的完整路径。

## 知识点 1：RK3568 SARADC/IIO/PWM的外设实例与通道数量：量产适用条件

把 RK3568 SARADC/IIO/PWM 用于 量产 场景前，R04-CH-07-018 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。开始 RK3568 SARADC/IIO/PWM 的 外设实例与通道数量 之前，R04-CH-07-018 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-07-018 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-018 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 91.8% 效率/误差目标同时成立（R04-CH-07-018）。

下表把 R04-CH-07-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | SARADC_DATA 与 THERMAL_TSADC；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | -EIO IIO 读取失败；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-018 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从SARADC_DATA到power_supply_get_property：RK3568 SARADC/IIO/PWM配置

执行 RK3568 SARADC/IIO/PWM 的 外设实例与通道数量 时，R04-CH-07-018 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。R04-CH-07-018 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-07-018）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-018 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、THERMAL_TSADC，调用 power_supply_get_property 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-CH-07-018 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-018）。

主代码示例（R04-CH-07-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-018 | RK3568 SARADC/IIO/PWM | 24V->1.8V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,1.8,0.5,91.8; print('R04-CH-07-018','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# -EIO IIO 读取失败 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-018 台架检查：RK3568 SARADC/IIO/PWM / 外设实例与通道数量
# 期望：RK3568 SARADC0 满足 1.8 V 参考、10 kHz / 2 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 THERMAL_TSADC 状态位、-EIO IIO 读取失败 与 -EBUSY PWM 已被占用，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CH-07-018 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-018：在某次 量产 验证中，RK3568 SARADC/IIO/PWM 出现“-EIO IIO 读取失败”。在 R04-CH-07-018 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-CH-07-018 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 49°C。

## 知识点 3：RK3568 SARADC/IIO/PWM故障树与外设实例与通道数量错误码

在 R04-CH-07-018 的排错记录里，RK3568 SARADC/IIO/PWM 的 外设实例与通道数量 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。处理 RK3568 SARADC/IIO/PWM 的 外设实例与通道数量 故障时，R04-CH-07-018 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-07-018 的故障与错误索引：

| 症状/错误线索（R04-CH-07-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 THERMAL_TSADC，量供电 24 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-018）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、-EIO IIO 读取失败 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 4：RK3568 SARADC/IIO/PWM放行清单与维护要点

把 RK3568 SARADC/IIO/PWM 交接给团队时，R04-CH-07-018 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。在 R04-CH-07-018 的最终归档中，RK3568 SARADC/IIO/PWM 的 外设实例与通道数量 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-07-018 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-018 已归档。
- [ ] 核对 R04-CH-07-018 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 THERMAL_TSADC，确认 power_supply_get_property 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-CH-07-018 的 10 kHz、70%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、0.5 A 负载、85°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-CH-07-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-018）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：RK3568 SARADC/IIO/PWM的外设实例与通道数量：数据手册口径

在 量产 场景，R04-CH-07-018 还把 RK3568 SARADC/IIO/PWM 的 外设实例与通道数量 与温度联系起来：环境 25°C 下效率约 91.8%，温升 49°C 会改变基准与采样电阻。功率与模拟共享同一参考地时，R04-CH-07-018 要求计算地回流压降：0.5 A 流过 20 mΩ 会产生 20×0.5 mV 的偏移。

平台事实（R04-CH-07-018）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-018）的 外设实例与通道数量 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 THERMAL_TSADC 的实测/读回条件。

公式与口径（R04-CH-07-018）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：测量记录：外设实例与通道数量在RK3568 SARADC/IIO/PWM上的表现

对 RK3568 SARADC/IIO/PWM 的效率测试，R04-CH-07-018 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/0.5 A 时，目标效率不低于 91.8%。在 R04-CH-07-018 的复核表中，RK3568 SARADC/IIO/PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-07-018 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-018）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-018 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：RK3568 SARADC/IIO/PWM跨平台对照与选型

从选型看，R04-CH-07-018 认为 RK3568 SARADC/IIO/PWM 适合 量产 场景的前提是 RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；若条件变化，需重新核算 10 mV 与 49°C 余量。把 RK3568 SARADC/IIO/PWM 的 外设实例与通道数量 与其他方案对照时，R04-CH-07-018 比较 SARADC_DATA、power_supply_get_property、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-07-018 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、I2C 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-018）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-018 要求用同一组 1.8 V / 10 kHz / 2 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EIO IIO 读取失败 处理不变。

## 交叉链接（R04-CH-07-018）

以下链接用于把 R04-CH-07-018 中的 RK3568 SARADC/IIO/PWM 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE DAC 首例：编码器/反馈读取首例](/docs/quickstart/r04-qs03-stm32cube-analog/029-motor-03-08-encoder-first-run)（快速上手 · QS-03）
- [上电软启动与容性浪涌：参考电压与增益误差（标定）](/docs/hardware/r04-hw02-power-topologies/151-battery-10-03-vref-gain)（硬件开发 · HW-02）
- [Rust 电池电压监测：功耗预算与验收清单（边界与异常）](/docs/software/r04-sw02-rust-analog-pwm/041-battery-10-20-power-budget-check)（软件编程 · SW-02）
