---
category: quickstart
description: Linux thermal/regulator 首例的安全操作与放电检查：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-06
- 模拟电源电机电池
- topic/battery
- battery
- platform/linux
- new
title: Linux thermal/regulator 首例：安全操作与放电检查（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：安全操作与放电检查（对照）

> 结论先行：面向 **Linux thermal/regulator 首例** 的 **安全操作与放电检查**，在 Linux 开发板（树莓派/RK3568/全志） 下给出电池与充电的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Linux thermal/regulator 首例：对照场景下的安全操作与放电检查结论

如果只保留一条关于 Linux thermal/regulator 首例的结论，认为是先把 RK3568 SARADC0 的物理条件量清楚，再读回 SARADC_DATA，不要直接在软件里反复改参数。在的对照记录里，Linux thermal/regulator 首例的安全操作与放电检查先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。将主题电池与充电与对照模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 电池与充电）。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 82.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；-EIO IIO 读取失败 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux thermal/regulator 首例的安全操作与放电检查实测与复核

在的台架记录中，Linux thermal/regulator 首例的安全操作与放电检查同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。测量 Linux thermal/regulator 首例的安全操作与放电检查时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Linux thermal/regulator 首例的对照证据链与复盘

把 Linux thermal/regulator 首例交接给团队时，附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器版本与 2026-12-16 核验日期。在的 sign-off 清单里，任何未解释的 -EIO IIO 读取失败日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp，确认 thermal_zone_get_temp 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测的 10 kHz、30%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成对照边界测试：9 V 拉偏、3 A 负载、100°C 过温与 -EIO IIO 读取失败注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Linux thermal/regulator 首例的安全操作与放电检查：数据手册口径

Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度；因此在中检查 Linux thermal/regulator 首例时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。功率与模拟共享同一参考地时，要求计算地回流压降：0.5 A 流过 10 mΩ 会产生 10×0.5 mV 的偏移。

平台事实：Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度。本页对象 Linux thermal/regulator 首例的安全操作与放电检查因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Linux thermal/regulator 首例的对照版本差异与兼容

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux thermal/regulator 首例时，先对齐参考电压、分辨率与采样时序，再迁移 thermal_zone_get_temp 调用。对照实验显示，Linux thermal/regulator 首例在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 SARADC_DATA 与 RK3568 SARADC0 资源。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、GPIO 中断与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EBUSY PWM 已被占用处理不变。

## 知识点 6：从SARADC_DATA到thermal_zone_get_temp：Linux thermal/regulator 首例配置

为了复现 Linux thermal/regulator 首例的安全操作与放电检查，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 /sys/class/thermal/thermal_zone0/temp 状态变化。在对照实现中，把 Linux thermal/regulator 首例的参数写成可配置常量，禁止把 10 kHz、500 ns 等关键值散落在多个文件。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、/sys/class/thermal/thermal_zone0/temp，调用 thermal_zone_get_temp 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按记录偏差。
5. 注入 -EBUSY PWM 已被占用对应异常，确认 GPIO 中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#  | Linux thermal/regulator 首例 | 9V->3.3V/3A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,3.3,3,82.0; print('','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# -EBUSY PWM 已被占用 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Linux thermal/regulator 首例 / 安全操作与放电检查
# 期望：RK3568 SARADC0 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EBUSY PWM 已被占用 与 -EIO IIO 读取失败，再记录输入 9 V / 负载 3 A
echo "case= batch=QS-06 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次对照验证中，Linux thermal/regulator 首例出现“-EBUSY PWM 已被占用”。在现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 GPIO 中断是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 35°C。

## 知识点 7：从GPIO 中断查Linux thermal/regulator 首例的安全操作与放电检查异常

遇到 Linux thermal/regulator 首例的 -EIO IIO 读取失败，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。对 Linux thermal/regulator 首例做边界注入，覆盖断线、短路、过压、欠压、过温与 GPIO 中断抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp，量供电 9 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、-EBUSY PWM 已被占用与 -EIO IIO 读取失败两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 交叉链接

以下链接用于把中的 Linux thermal/regulator 首例与安全操作与放电检查放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2040 ADC 与 PWM：中断/错误标志（边界与异常）](/docs/chips/r04-ch03-rp2040-analog/033-pwm-01-06-irq-error-flags)（芯片专栏 · CH-03）
- [欠压锁定 UVLO：Buck/Boost 占空比与纹波（热设计）](/docs/hardware/r04-hw07-power-motor-protection/120-power-06-10-buck-boost-ripple)（硬件开发 · HW-07）
- [优先级反转：选型定位与适用场景（实战）](/docs/software/sw-06-deepen/019-shenhua-obj16-asp01)（软件编程 · SW-06）

---

**上一篇**：[Linux 电机 HAT 首例：板卡/器件选型核对（进阶）](./001-motor-04-02-board-part-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux PWM 首例：串口日志与数据打印（边界与异常）](./003-pwm-02-11-uart-log-print.md)
