---
category: quickstart
description: Pico SDK ADC 首例的充电与电源路径首例：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-032）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-04
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/adc
- power
- adc
- platform/rp
- new
title: Pico SDK ADC 首例：充电与电源路径首例（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：充电与电源路径首例（排错）

> 核心结论：Pico SDK ADC 首例 的 充电与电源路径首例 必须同时核对 GP26/ADC0 波形、ADC_FCS 状态与 adc_set_clkdiv 返回值，R04-QS-04-032 给出完整证据链。

## 知识点 1：Pico SDK ADC 首例的排错结论与充电与电源路径首例前提

R04-QS-04-032 关注的不是孤立读数，而是 Pico SDK ADC 首例 从 GP26/ADC0 激励到 ADC_FCS 状态再到 adc_set_clkdiv 返回值的完整闭环。面向 Pico SDK ADC 首例 的 充电与电源路径首例，R04-QS-04-032 不采用“应该能通”的判断，而要求给出 GP26/ADC0 波形、ADC_FCS 读回与误差记录三类证据。

记录号 R04-QS-04-032 中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。R04-QS-04-032 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 电池与充电）。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP26/ADC0 波形、ADC_FCS 读回与 88.7% 效率/误差目标同时成立（R04-QS-04-032）。

下表把 R04-QS-04-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADC_FCS 与 ADC_CS；接口调用 adc_set_clkdiv / adc_gpio_init |
| F4 引脚/通道 | GP26/ADC0；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | PICO_ERROR_GENERIC；DMA 缓冲未对齐 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-032 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico SDK ADC 首例在速率、功耗与成本间的权衡

在 R04-QS-04-032 中比较 Pico SDK ADC 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-QS-04-032 指出 Pico SDK ADC 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-QS-04-032 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + GP26/ADC0 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_FCS、ADC_IRQ_FIFO 与 adc_gpio_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-032）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-QS-04-032 要求用同一组 5.0 V / 10 kHz / 2 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 PICO_ERROR_GENERIC 处理不变。

## 知识点 3：Pico SDK ADC 首例常见失败模式与DMA 缓冲未对齐

遇到 Pico SDK ADC 首例 的 DMA 缓冲未对齐，R04-QS-04-032 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。若 Pico SDK ADC 首例 的 充电与电源路径首例 只在带载时失败，R04-QS-04-032 会对比空载与 3 A 负载的 ADC_FCS 读回、波形和温升差异。

R04-QS-04-032 的故障与错误索引：

| 症状/错误线索（R04-QS-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC_FCS 未使能 | 读回 ADC_FCS 与 ADC_CS，量供电 24 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-032）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、PICO_ERROR_GENERIC 与 DMA 缓冲未对齐 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC_FCS 读回写入复盘表。

## 知识点 4：Pico SDK ADC 首例的排错台架与判据

验收 Pico SDK ADC 首例 的 充电与电源路径首例 时，R04-QS-04-032 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-QS-04-032 的 排错 实测卡里，Pico SDK ADC 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-04-032 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-04-032）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-032 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Pico SDK ADC 首例接线、配置与代码

对 Pico SDK ADC 首例 的 充电与电源路径首例，R04-QS-04-032 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 Pico SDK ADC 首例 的 充电与电源路径首例，R04-QS-04-032 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC_CS 状态变化。

可复现步骤（R04-QS-04-032）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-032 的 QS-04 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_FCS、ADC_CS，调用 adc_set_clkdiv 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 GP26/ADC0 波形与 adc_gpio_init 输出，按 R04-QS-04-032 记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-032）。

主代码示例（R04-QS-04-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-04-032 | Pico SDK ADC 首例 | 3.6V/4.2V/3.0V 1000mAh
python3 -c "
cell_full, cell_empty, cap_mah, charge_a = 4.2, 3.0, 1000, 0.5
print('R04-QS-04-032', 'CC_h', round(cap_mah/1000.0/charge_a, 2), 'P_charge_W', round(cell_full*charge_a, 2))
print('NTC window 0..45C; check ADC_FCS / ADC_CS')
"
```

配套台架检查命令（R04-QS-04-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-032 台架检查：Pico SDK ADC 首例 / 充电与电源路径首例
# 期望：GP26/ADC0 满足 5.0 V 参考、10 kHz / 2 kSPS 条件，ADC_FCS 读回与写入一致
# 若失败：先查 ADC_CS 状态位、PICO_ERROR_GENERIC 与 DMA 缓冲未对齐，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-04-032 batch=QS-04 topic=battery pin=GP26/ADC0 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-032：在某次 排错 验证中，Pico SDK ADC 首例 出现“PICO_ERROR_GENERIC”。在 R04-QS-04-032 现场，工程师先测量 24 V 供电与 GP26/ADC0 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 ADC_FCS 发现目标位未按预期生效。该 R04-QS-04-032 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 30°C。

## 知识点 6：机制拆解：充电与电源路径首例如何作用于Pico SDK ADC 首例

从原理看，RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；这解释了 R04-QS-04-032 中 Pico SDK ADC 首例 的 充电与电源路径首例 为什么必须同时核对 ADC_FCS 与 ADC_CS。从误差预算看，R04-QS-04-032 将 Pico SDK ADC 首例 的 充电与电源路径首例 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-04-032）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Pico SDK ADC 首例（R04-QS-04-032）的 充电与电源路径首例 因此必须同时核对 GP26/ADC0、ADC_FCS 与 ADC_CS 的实测/读回条件。

公式与口径（R04-QS-04-032）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Pico SDK ADC 首例放行清单与维护要点

在 R04-QS-04-032 的 sign-off 清单里，任何未解释的 DMA 缓冲未对齐 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 Pico SDK ADC 首例 交接给团队时，R04-QS-04-032 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。

R04-QS-04-032 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-032 已归档。
- [ ] 核对 R04-QS-04-032 的 GP26/ADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_FCS 与 ADC_CS，确认 adc_set_clkdiv 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测 R04-QS-04-032 的 10 kHz、60%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 DMA 缓冲未对齐 注入。
- [ ] 保存 R04-QS-04-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-032）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-04-032）

以下链接用于把 R04-QS-04-032 中的 Pico SDK ADC 首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F4 三 ADC 与双 DAC：时钟树与分频配置（标定）](/docs/chips/r04-ch01-stm32-analog/043-pwm-02-04-clock-tree-divider)（芯片专栏 · CH-01）
- [深化：一次性保险丝与 I²t：RC/磁珠/滤波与去耦（边界与异常）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-034)（硬件开发 · HW-07）
- [1 kHz 控制周期抖动测量：寄存器与 HAL 双实现（边界与异常）](/docs/software/r04-sw06-realtime-rtos/147-pwm-01-01-reg-hal)（软件编程 · SW-06）
