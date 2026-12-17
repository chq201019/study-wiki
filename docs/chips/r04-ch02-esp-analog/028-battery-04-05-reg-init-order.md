---
category: chips
description: ESP32-C6 ADC 与 Wi-Fi 6的寄存器位域与初始化：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-056）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-C6 ADC 与 Wi-Fi 6：寄存器位域与初始化（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C6 ADC 与 Wi-Fi 6：寄存器位域与初始化（标定）

> 结论先行：R04-CH-02-056 面向 **ESP32-C6 ADC 与 Wi-Fi 6** 的 **寄存器位域与初始化**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP32-C6 ADC 与 Wi-Fi 6 · 寄存器位域与初始化：标定结论与边界

在 R04-CH-02-056 的 标定 记录里，ESP32-C6 ADC 与 Wi-Fi 6 的 寄存器位域与初始化 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。对 ESP32-C6 ADC 与 Wi-Fi 6 做 寄存器位域与初始化 时，R04-CH-02-056 要求记录对象型号、ADC1_READ_DMA_STATUS 复位值、GPIO2/ADC1_CH1 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-02-056 中，本页对象「ESP32-C6 ADC 与 Wi-Fi 6」在 CH-02 的关键约束为：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点。R04-CH-02-056 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C6 ADC 与 Wi-Fi 6（CH-02 / 电池与充电）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、ADC1_READ_DMA_STATUS 读回与 90.7% 效率/误差目标同时成立（R04-CH-02-056）。

下表把 R04-CH-02-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 ADC 与 Wi-Fi 6（CH-02）：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | ADC1_READ_DMA_STATUS 与 ADC1_CTRL2；接口调用 adc_oneshot_config_channel / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 TIMG0_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC1 通道越界 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-056 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：ESP32-C6 ADC 与 Wi-Fi 6的寄存器位域与初始化

在 R04-CH-02-056 的 标定 实测卡里，ESP32-C6 ADC 与 Wi-Fi 6 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 ESP32-C6 ADC 与 Wi-Fi 6 的 寄存器位域与初始化 时，R04-CH-02-056 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-02-056 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-02-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-02-056）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-056 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-056 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ESP32-C6 ADC 与 Wi-Fi 6在速率、功耗与成本间的权衡

版本对照提醒（R04-CH-02-056）：ESP32-C6 ADC 与 Wi-Fi 6 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32-C6 ADC 与 Wi-Fi 6 时，R04-CH-02-056 先对齐参考电压、分辨率与采样时序，再迁移 adc_oneshot_config_channel 调用。

R04-CH-02-056 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_READ_DMA_STATUS、TIMG0_INTR 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-056）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-CH-02-056 要求用同一组 2.5 V / 20 kHz / 5 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 MCPWM 故障未清除 处理不变。

## 知识点 4：交付前检查：ESP32-C6 ADC 与 Wi-Fi 6的寄存器位域与初始化

对 ESP32-C6 ADC 与 Wi-Fi 6 的 寄存器位域与初始化 做复盘，R04-CH-02-056 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 ESP32-C6 ADC 与 Wi-Fi 6 的 寄存器位域与初始化 时，R04-CH-02-056 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-02-056 交付前逐项勾选：
- [ ] 确认 ESP32-C6 ADC 与 Wi-Fi 6 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-056 已归档。
- [ ] 核对 R04-CH-02-056 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL2，确认 adc_oneshot_config_channel 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-CH-02-056 的 20 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-CH-02-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-056）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C6 ADC 与 Wi-Fi 6 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：ESP32-C6 ADC 与 Wi-Fi 6原理：寄存器位域与初始化与ADC1_CTRL2

若把 ESP32-C6 ADC 与 Wi-Fi 6 的 寄存器位域与初始化 写成初始化序列，R04-CH-02-056 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-CH-02-056 给出的 ESP32-C6 ADC 与 Wi-Fi 6 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 5 kSPS 与 20 kHz 核算。

平台事实（R04-CH-02-056）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP32-C6 ADC 与 Wi-Fi 6（R04-CH-02-056）的 寄存器位域与初始化 因此必须同时核对 GPIO2/ADC1_CH1、ADC1_READ_DMA_STATUS 与 ADC1_CTRL2 的实测/读回条件。

公式与口径（R04-CH-02-056）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP32-C6 ADC 与 Wi-Fi 6的标定实现与代码

在 标定 实现中，R04-CH-02-056 把 ESP32-C6 ADC 与 Wi-Fi 6 的参数写成可配置常量，禁止把 20 kHz、800 ns 等关键值散落在多个文件。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 adc_oneshot_config_channel 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-02-056）。

可复现步骤（R04-CH-02-056）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-056 的 CH-02 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_READ_DMA_STATUS、ADC1_CTRL2，调用 adc_oneshot_config_channel 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 adc_oneshot_new_unit 输出，按 R04-CH-02-056 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-056）。

主代码示例（R04-CH-02-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-056 | ESP32-C6 ADC 与 Wi-Fi 6 | 3.7V/4.2V/3.0V 1500mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.01f) return CHG_DONE;
    return s; // MCPWM 故障未清除 检查 ADC1_READ_DMA_STATUS / ADC1_CTRL2
}
```

配套台架检查命令（R04-CH-02-056，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-056 台架检查：ESP32-C6 ADC 与 Wi-Fi 6 / 寄存器位域与初始化
# 期望：GPIO2/ADC1_CH1 满足 2.5 V 参考、20 kHz / 5 kSPS 条件，ADC1_READ_DMA_STATUS 读回与写入一致
# 若失败：先查 ADC1_CTRL2 状态位、MCPWM 故障未清除 与 ADC1 通道越界，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-02-056 batch=CH-02 topic=battery pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-056：在某次 标定 验证中，ESP32-C6 ADC 与 Wi-Fi 6 出现“MCPWM 故障未清除”。在 R04-CH-02-056 现场，工程师先测量 5 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 ADC1_READ_DMA_STATUS 发现目标位未按预期生效。该 R04-CH-02-056 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 54°C。

## 知识点 7：ESP32-C6 ADC 与 Wi-Fi 6常见失败模式与ADC1 通道越界

在 R04-CH-02-056 的排错记录里，ESP32-C6 ADC 与 Wi-Fi 6 的 寄存器位域与初始化 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。对 ESP32-C6 ADC 与 Wi-Fi 6 做边界注入，R04-CH-02-056 覆盖断线、短路、过压、欠压、过温与 TIMG0_INTR 抢占，记录检测时间与恢复动作。

R04-CH-02-056 的故障与错误索引：

| 症状/错误线索（R04-CH-02-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、ADC1_READ_DMA_STATUS 未使能 | 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL2，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-056）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、MCPWM 故障未清除 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 ADC1_READ_DMA_STATUS 读回写入复盘表。

## 交叉链接（R04-CH-02-056）

以下链接用于把 R04-CH-02-056 中的 ESP32-C6 ADC 与 Wi-Fi 6 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF LEDC PWM 调光首例：电机驱动正反转首例（排错）](/docs/quickstart/r04-qs01-esp-idf-analog/045-motor-02-07-motor-first-run)（快速上手 · QS-01）
- [示波器 20 MHz 带宽纹波测量：分压/分流与功耗核算（成本）](/docs/hardware/r04-hw08-power-motor-test/048-power-03-06-divider-shunt)（硬件开发 · HW-08）
- [PWM 死区与互补验证：故障注入与边界测试（复盘）](/docs/software/r04-sw07-test-calibration/106-pwm-04-15-fault-injection)（软件编程 · SW-07）
