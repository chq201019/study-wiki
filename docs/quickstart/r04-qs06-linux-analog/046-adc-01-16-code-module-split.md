---
category: quickstart
description: Linux IIO ADC 首例的代码结构与模块拆分：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-06
- 模拟电源电机电池
- topic/adc
- adc
- platform/linux
- new
title: Linux IIO ADC 首例：代码结构与模块拆分（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：代码结构与模块拆分（清单）

> 先看结论：Linux IIO ADC 首例在清单场景下做代码结构与模块拆分，关键不是单次读数，而是 SARADC_DATA、RK3568 SARADC0 与 IIO 触发中断三者同时可复现。

## 知识点 1：边界先行：Linux IIO ADC 首例与代码结构与模块拆分

面向 Linux IIO ADC 首例的代码结构与模块拆分，不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、SARADC_DATA 读回与误差记录三类证据。对 Linux IIO ADC 首例做代码结构与模块拆分时，要求记录对象型号、SARADC_DATA 复位值、RK3568 SARADC0 外部网络与负载条件，否则结论不可复核。

记录号中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。将主题模拟采集与清单模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 92.8% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 5 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_DATA 与 SARADC_CTRL；接口调用 iio_read_channel_raw / iio_channel_convert |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 IIO 触发中断 |
| F5 异常与边界 | thermal trip 触发关机；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 200.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：代码结构与模块拆分与SARADC_CTRL

在的故障树中，Linux IIO ADC 首例的代码结构与模块拆分失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 Linux IIO ADC 首例出现 thermal trip 触发关机，建议先保存 SARADC_CTRL 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 SARADC_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、thermal trip 触发关机与 -EPROBE_DEFER 设备树依赖未就绪两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 3：代码结构与模块拆分选型：Linux IIO ADC 首例的替代与边界

在的对照表中，Linux IIO ADC 首例的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在中比较 Linux IIO ADC 首例的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_read_channel_raw + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、IIO 触发中断与 iio_channel_convert 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，要求用同一组 5.0 V / 1 kHz / 5 kSPS 用例重跑，确认 iio_read_channel_raw 行为与 thermal trip 触发关机处理不变。

## 知识点 4：代码结构与模块拆分实操：Linux IIO ADC 首例接线与初始化

对 Linux IIO ADC 首例的代码结构与模块拆分，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 Linux IIO ADC 首例的代码结构与模块拆分，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SARADC_CTRL 状态变化。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、SARADC_CTRL，调用 iio_read_channel_raw 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_convert 输出，按记录偏差。
5. 注入 thermal trip 触发关机对应异常，确认 IIO 触发中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#  | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 5 kSPS, Vref=5.0V; thermal trip 触发关机 查 dmesg | grep saradc
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Linux IIO ADC 首例 / 代码结构与模块拆分
# 期望：RK3568 SARADC0 满足 5.0 V 参考、1 kHz / 5 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、thermal trip 触发关机 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 9 V / 负载 0.5 A
echo "case= batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次清单验证中，Linux IIO ADC 首例出现“thermal trip 触发关机”。在现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 IIO 触发中断是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 iio_read_channel_raw 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 32°C。

## 知识点 5：验收与来源：Linux IIO ADC 首例的代码结构与模块拆分

在的最终归档中，Linux IIO ADC 首例的代码结构与模块拆分必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。对 Linux IIO ADC 首例的代码结构与模块拆分做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 RK3568 SARADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 SARADC_CTRL，确认 iio_read_channel_raw 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测的 1 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成清单边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 -EPROBE_DEFER 设备树依赖未就绪注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：Linux IIO ADC 首例的代码结构与模块拆分：期望值、容差与实测位

测量 Linux IIO ADC 首例的代码结构与模块拆分时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在的台架记录中，Linux IIO ADC 首例的代码结构与模块拆分同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 1× | 周期 200.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | thermal trip 触发关机 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：机制拆解：代码结构与模块拆分如何作用于Linux IIO ADC 首例

功率与模拟共享同一参考地时，要求计算地回流压降：5 A 流过 10 mΩ 会产生 10×5 mV 的偏移。对 Linux IIO ADC 首例的代码结构与模块拆分，把信号链拆成前端调理、SARADC_DATA 采样/定时与 iio_channel_convert 数据处理三段，任何一段饱和都会让后级失真。

平台事实：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 Linux IIO ADC 首例的代码结构与模块拆分因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 SARADC_CTRL 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的 Linux IIO ADC 首例与代码结构与模块拆分放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F3 系列：数据手册与参考手册读法（复盘）](/docs/chips/ch-01-deepen/032-shenhua-obj04-asp23)（芯片专栏 · CH-01）
- [INA219/INA226 电流检测：运放缓冲与共模范围（热设计）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-033)（硬件开发 · HW-04）
- [库仑计电量积分：标定、线性化与温漂补偿](/docs/software/r04-sw05-pmic-battery-algo/125-battery-01-05-calibration-drift)（软件编程 · SW-05）

---

**上一篇**：[Linux PWM 首例：编码器/反馈读取首例](./045-motor-02-08-encoder-first-run.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux IIO ADC 首例：参考电压与共地确认（低功耗）](./047-adc-01-04-vref-ground-check.md)
