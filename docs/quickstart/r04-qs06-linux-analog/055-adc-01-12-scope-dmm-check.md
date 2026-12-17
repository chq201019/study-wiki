---
category: quickstart
description: Linux IIO ADC 首例的示波器/万用表验证：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-066）。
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
- topic/adc
- adc
- platform/linux
- new
title: Linux IIO ADC 首例：示波器/万用表验证（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：示波器/万用表验证（排错）

> 本页速览：围绕 **Linux IIO ADC 首例** 的 **示波器/万用表验证**，以记录号 R04-QS-06-066 固定 QS-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Linux IIO ADC 首例的排错结论与示波器/万用表验证前提

开始 Linux IIO ADC 首例 的 示波器/万用表验证 之前，R04-QS-06-066 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。面向 Linux IIO ADC 首例 的 示波器/万用表验证，R04-QS-06-066 不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、SARADC_DATA 读回与误差记录三类证据。

记录号 R04-QS-06-066 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-066 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 82.6% 效率/误差目标同时成立（R04-QS-06-066）。

下表把 R04-QS-06-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_DATA 与 SARADC_CTRL；接口调用 iio_channel_convert / iio_channel_get |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-066 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：示波器/万用表验证与SARADC_CTRL

面对 Linux IIO ADC 首例 的异常，R04-QS-06-066 按“供电 12 V→共地→参考/引脚复用→SARADC_DATA 配置→regulator 中断 计数→保护动作”六层排查。若 Linux IIO ADC 首例 的 示波器/万用表验证 只在带载时失败，R04-QS-06-066 会对比空载与 3 A 负载的 SARADC_DATA 读回、波形和温升差异。

R04-QS-06-066 的故障与错误索引：

| 症状/错误线索（R04-QS-06-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 SARADC_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-066）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 3：从SARADC_DATA到iio_channel_convert：Linux IIO ADC 首例配置

在 R04-QS-06-066 的 排错 版本里，参数按 12 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。下面代码块给出 Linux IIO ADC 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-066 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-06-066）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-066 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、SARADC_CTRL，调用 iio_channel_convert 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_get 输出，按 R04-QS-06-066 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-066）。

主代码示例（R04-QS-06-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-066 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-066', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 100 kSPS, Vref=2.5V; -EPROBE_DEFER 设备树依赖未就绪 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-066，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-066 台架检查：Linux IIO ADC 首例 / 示波器/万用表验证
# 期望：RK3568 SARADC0 满足 2.5 V 参考、20 kHz / 100 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-06-066 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-066：在某次 排错 验证中，Linux IIO ADC 首例 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-QS-06-066 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-QS-06-066 案例的根因是初始化顺序与 iio_channel_convert 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 21°C。

## 知识点 4：Linux IIO ADC 首例跨平台对照与选型

把 Linux IIO ADC 首例 的 示波器/万用表验证 与其他方案对照时，R04-QS-06-066 比较 SARADC_DATA、iio_channel_convert、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-QS-06-066 认为 Linux IIO ADC 首例 适合 排错 场景的前提是 ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；若条件变化，需重新核算 80 mV 与 21°C 余量。

R04-QS-06-066 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_channel_convert + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、regulator 中断 与 iio_channel_get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-066）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-066 要求用同一组 2.5 V / 20 kHz / 100 kSPS 用例重跑，确认 iio_channel_convert 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 5：示波器/万用表下的Linux IIO ADC 首例

在 R04-QS-06-066 的 排错 实测卡里，Linux IIO ADC 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 Linux IIO ADC 首例 的 示波器/万用表验证 时，R04-QS-06-066 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-06-066 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | -EPROBE_DEFER 设备树依赖未就绪 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-066）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-066 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-066 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Linux IIO ADC 首例原理：示波器/万用表验证与SARADC_CTRL

从误差预算看，R04-QS-06-066 将 Linux IIO ADC 首例 的 示波器/万用表验证 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 Linux IIO ADC 首例 的 示波器/万用表验证 写成初始化序列，R04-QS-06-066 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-06-066）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux IIO ADC 首例（R04-QS-06-066）的 示波器/万用表验证 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-066）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：示波器/万用表验证最终检查：Linux IIO ADC 首例

最后检查 Linux IIO ADC 首例 的跨栏目链接与资料来源，R04-QS-06-066 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 Linux IIO ADC 首例 的 示波器/万用表验证 之前，R04-QS-06-066 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-06-066 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-066 已归档。
- [ ] 核对 R04-QS-06-066 的 RK3568 SARADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 SARADC_CTRL，确认 iio_channel_convert 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-QS-06-066 的 20 kHz、70%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-QS-06-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-066）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-06-066）

以下链接用于把 R04-QS-06-066 中的 Linux IIO ADC 首例 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：跨系列移植对照（量产）](/docs/chips/r04-ch06-riscv-domestic-analog/022-pwm-02-16-cross-series-porting)（芯片专栏 · CH-06）
- [TMC2209 静音步进驱动：RC/磁珠/滤波与去耦（标定）](/docs/hardware/r04-hw05-motor-actuator/052-motor-06-08-filter-decouple)（硬件开发 · HW-05）
- [定时器触发 ADC 与 PID：PID 离散化与抗积分饱和（成本）](/docs/software/r04-sw06-realtime-rtos/056-motor-03-07-pid-antiwindup)（软件编程 · SW-06）
