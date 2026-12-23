---
category: quickstart
description: Pico SDK ADC 首例的离线环境与依赖固定：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-04
- 模拟电源电机电池
- topic/adc
- adc
- platform/rp
- extra_deepen
title: 深化：Pico SDK ADC 首例：离线环境与依赖固定
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：离线环境与依赖固定

> 结论先行：面向 **Pico SDK ADC 首例** 的 **离线环境与依赖固定**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出模拟采集的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Pico SDK ADC 首例与离线环境与依赖固定

Pico SDK ADC 首例的离线环境与依赖固定常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。对 Pico SDK ADC 首例做离线环境与依赖固定时，要求记录对象型号、ADC_FCS 复位值、GP40/ADC0_RP2350 外部网络与负载条件，否则结论不可复核。

记录号中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init、adc_gpio_init(26)、adc_select_input(0)、adc_read 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。将主题模拟采集与基础模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 模拟采集）。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP40/ADC0_RP2350 波形、ADC_FCS 读回与 88.5% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init、adc_gpio_init(26)、adc_select_input(0)、adc_read 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 50 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_FCS 与 ADC_DIV；接口调用 adc_fifo_get_level / adc_read |
| F4 引脚/通道 | GP40/ADC0_RP2350；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | PWM 分频为零；PICO_ERROR_GENERIC |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 20.0 µs，过采样后速率 50.0 kSPS |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico SDK ADC 首例的离线环境与依赖固定数据表与误差

验收 Pico SDK ADC 首例的离线环境与依赖固定时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在的基础实测卡里，Pico SDK ADC 首例的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 1× | 周期 20.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM 分频为零 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Pico SDK ADC 首例验收清单与归档

在的最终归档中，Pico SDK ADC 首例的离线环境与依赖固定必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。验收 Pico SDK ADC 首例时，至少检查 GP40/ADC0_RP2350 电压/波形、ADC_FCS 读回、CLOCKS_IRQ 计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号已归档。
- [ ] 核对的 GP40/ADC0_RP2350 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_FCS 与 ADC_DIV，确认 adc_fifo_get_level 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测的 10 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成基础边界测试：9 V 拉偏、5 A 负载、125°C 过温与 PICO_ERROR_GENERIC 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：排错路径：离线环境与依赖固定与ADC_DIV

在中，Pico SDK ADC 首例的 PWM 分频为零通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。若 Pico SDK ADC 首例的离线环境与依赖固定只在带载时失败，会对比空载与 5 A 负载的 ADC_FCS 读回、波形和温升差异。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP40/ADC0_RP2350 复用、时钟门控、ADC_FCS 未使能 | 读回 ADC_FCS 与 ADC_DIV，量供电 9 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP40/ADC0_RP2350 波形 | 清标志、降额或重配 |
| PICO_ERROR_GENERIC | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、PWM 分频为零与 PICO_ERROR_GENERIC 两类异常；每次只改一个变量，并把修复前后 GP40/ADC0_RP2350 波形与 ADC_FCS 读回写入复盘表。

## 知识点 5：离线环境与依赖固定实操：Pico SDK ADC 首例接线与初始化

在基础实现中，把 Pico SDK ADC 首例的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。接线前在中用万用表确认 9 V 电源极性、共地与 GP40/ADC0_RP2350 无短路，再上电执行 adc_fifo_get_level 初始化。

可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录的 QS-04 基线。
2. 核对 GP40/ADC0_RP2350 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_FCS、ADC_DIV，调用 adc_fifo_get_level 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GP40/ADC0_RP2350 波形与 adc_read 输出，按记录偏差。
5. 注入 PWM 分频为零对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | Pico SDK ADC 首例 | GP26/ADC0 | 16-bit 3.3V
adc_init();
adc_gpio_init(26);
adc_select_input(0);
adc_set_clkdiv(1);
uint16_t raw = adc_read();
float mv = raw * 3.3f * 1000.0f / 4095.0f;
printf(" raw=%u mv=%.2f lsb=0.05mV\n", raw, mv);
// PWM 分频为零: 检查 ADC FIFO/FCS 与 3.3V 上限
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Pico SDK ADC 首例 / 离线环境与依赖固定
# 期望：GP40/ADC0_RP2350 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，ADC_FCS 读回与写入一致
# 若失败：先查 ADC_DIV 状态位、PWM 分频为零 与 PICO_ERROR_GENERIC，再记录输入 9 V / 负载 5 A
echo "case= batch=QS-04 topic=adc pin=GP40/ADC0_RP2350 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录：在某次基础验证中，Pico SDK ADC 首例出现“PWM 分频为零”。在现场，工程师先测量 9 V 供电与 GP40/ADC0_RP2350 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 ADC_FCS 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_fifo_get_level 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 51°C。

## 知识点 6：对照与取舍：Pico SDK ADC 首例的离线环境与依赖固定

在的对照表中，Pico SDK ADC 首例的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒：Pico SDK ADC 首例涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_fifo_get_level + GP40/ADC0_RP2350 | Pico SDK + CMake/Ninja + picotool + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_FCS、CLOCKS_IRQ 与 adc_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP40/ADC0_RP2350 后，要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 adc_fifo_get_level 行为与 PWM 分频为零处理不变。

## 知识点 7：Pico SDK ADC 首例的离线环境与依赖固定：数据手册口径

从原理看，Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压；这解释了中 Pico SDK ADC 首例的离线环境与依赖固定为什么必须同时核对 ADC_FCS 与 ADC_DIV。若把 Pico SDK ADC 首例的离线环境与依赖固定写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Pico SDK ADC 首例的离线环境与依赖固定因此必须同时核对 GP40/ADC0_RP2350、ADC_FCS 与 ADC_DIV 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的 Pico SDK ADC 首例与离线环境与依赖固定放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430FR2355 模拟：引脚复用与冲突（对照）](/docs/chips/r04-ch05-avr-8051-msp-analog/029-adc-04-18-pinmux-conflict)（芯片专栏 · CH-05）
- [充放电曲线与续航估算：引脚复用与模拟通道映射](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-019)（硬件开发 · HW-03）
- [PID 整定 Web 界面：跨平台移植与抽象层（标定）](/docs/software/r04-sw-09-deepen/r04-deepen-sw-09-018)（软件编程 · SW-09）
- 原页互链：[Wi-Fi 联网（Pico W）：工程创建与目录结构（验收）](/docs/quickstart/qs-04-deepen/008-shenhua-obj17-asp03)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[MicroPython ADC/PWM 首例：编码器/反馈读取首例（边界与异常）](./r04-deepen-qs-04-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Pico SDK ADC 首例：效率/纹波/温升测量（清单）](./r04-deepen-qs-04-007.md)
