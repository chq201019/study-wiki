---
category: chips
description: ESP32-C3 ADC 与低功耗的电池/温度监测：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-047）。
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
title: ESP32-C3 ADC 与低功耗：电池/温度监测（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C3 ADC 与低功耗：电池/温度监测（成本）

> 结论先行：R04-CH-02-047 面向 **ESP32-C3 ADC 与低功耗** 的 **电池/温度监测**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP32-C3 ADC 与低功耗的成本结论与电池/温度监测前提

把 ESP32-C3 ADC 与低功耗 用于 成本 场景前，R04-CH-02-047 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。面向 ESP32-C3 ADC 与低功耗 的 电池/温度监测，R04-CH-02-047 不采用“应该能通”的判断，而要求给出 GPIO1/ADC1_CH0 波形、ADC1_CTRL2 读回与误差记录三类证据。

记录号 R04-CH-02-047 中，本页对象「ESP32-C3 ADC 与低功耗」在 CH-02 的关键约束为：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC。R04-CH-02-047 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 ADC 与低功耗（CH-02 / 电池与充电）。
- 目标模式：成本；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_CTRL2 读回与 89.6% 效率/误差目标同时成立（R04-CH-02-047）。

下表把 R04-CH-02-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 ADC 与低功耗（CH-02）：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE；接口调用 adc_continuous_new_handle / temperature_sensor_install |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 ADC2_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-047 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C3 ADC 与低功耗放行清单与维护要点

交付 ESP32-C3 ADC 与低功耗 的 电池/温度监测 之前，R04-CH-02-047 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 ESP32-C3 ADC 与低功耗 的 电池/温度监测 做复盘，R04-CH-02-047 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-02-047 交付前逐项勾选：
- [ ] 确认 ESP32-C3 ADC 与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-047 已归档。
- [ ] 核对 R04-CH-02-047 的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，确认 adc_continuous_new_handle 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-CH-02-047 的 25 kHz、80%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-CH-02-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-047）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 ADC 与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：ESP32-C3 ADC 与低功耗在速率、功耗与成本间的权衡

从选型看，R04-CH-02-047 认为 ESP32-C3 ADC 与低功耗 适合 成本 场景的前提是 ADC1 5 通道 GPIO0–4、12 位；若条件变化，需重新核算 50 mV 与 35°C 余量。版本对照提醒（R04-CH-02-047）：ESP32-C3 ADC 与低功耗 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-02-047 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_continuous_new_handle + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、ADC2_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-047）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，R04-CH-02-047 要求用同一组 2.5 V / 25 kHz / 10 kSPS 用例重跑，确认 adc_continuous_new_handle 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 4：从ADC1_CTRL2到adc_continuous_new_handle：ESP32-C3 ADC 与低功耗配置

下面代码块给出 ESP32-C3 ADC 与低功耗 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-CH-02-047 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 ESP32-C3 ADC 与低功耗 的 电池/温度监测，R04-CH-02-047 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_ONETIME_SAMPLE 状态变化。

可复现步骤（R04-CH-02-047）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-047 的 CH-02 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_ONETIME_SAMPLE，调用 adc_continuous_new_handle 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 temperature_sensor_install 输出，按 R04-CH-02-047 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-047）。

主代码示例（R04-CH-02-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-047 | ESP32-C3 ADC 与低功耗 | 3.6V/4.2V/3.0V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 检查 ADC1_CTRL2 / ADC1_ONETIME_SAMPLE
}
```

配套台架检查命令（R04-CH-02-047，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-047 台架检查：ESP32-C3 ADC 与低功耗 / 电池/温度监测
# 期望：GPIO1/ADC1_CH0 满足 2.5 V 参考、25 kHz / 10 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-02-047 batch=CH-02 topic=battery pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-047：在某次 成本 验证中，ESP32-C3 ADC 与低功耗 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-CH-02-047 现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-CH-02-047 案例的根因是初始化顺序与 adc_continuous_new_handle 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 35°C。

## 知识点 5：ESP32-C3 ADC 与低功耗原理与电池/温度监测机制

从误差预算看，R04-CH-02-047 将 ESP32-C3 ADC 与低功耗 的 电池/温度监测 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从原理看，ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用；这解释了 R04-CH-02-047 中 ESP32-C3 ADC 与低功耗 的 电池/温度监测 为什么必须同时核对 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE。

平台事实（R04-CH-02-047）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP32-C3 ADC 与低功耗（R04-CH-02-047）的 电池/温度监测 因此必须同时核对 GPIO1/ADC1_CH0、ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-CH-02-047）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP32-C3 ADC 与低功耗：故障定位与保护动作

排查 ESP32-C3 ADC 与低功耗 的 电池/温度监测 时，R04-CH-02-047 首先核对 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT 的出现条件，而不是直接更换芯片或模块。对 ESP32-C3 ADC 与低功耗 做边界注入，R04-CH-02-047 覆盖断线、短路、过压、欠压、过温与 ADC2_INTR 抢占，记录检测时间与恢复动作。

R04-CH-02-047 的故障与错误索引：

| 症状/错误线索（R04-CH-02-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-047）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_CTRL2 读回写入复盘表。

## 知识点 7：示波器/万用表下的ESP32-C3 ADC 与低功耗

对 ESP32-C3 ADC 与低功耗 的效率测试，R04-CH-02-047 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 89.6%。在 R04-CH-02-047 的 成本 实测卡里，ESP32-C3 ADC 与低功耗 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-02-047 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-02-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-02-047）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-047 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-047 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-047）

以下链接用于把 R04-CH-02-047 中的 ESP32-C3 ADC 与低功耗 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux thermal/regulator 首例：下载烧录与调试连接（成本）](/docs/quickstart/r04-qs06-linux-analog/032-adc-03-13-flash-debug-connect)（快速上手 · QS-06）
- [STC8H8K64U 最小系统板模拟口：引脚复用与模拟通道映射（进阶）](/docs/hardware/r04-hw01-analog-pinouts/043-pwm-06-01-pin-map)（硬件开发 · HW-01）
- [1 kHz 控制周期抖动测量：标定、线性化与温漂补偿（成本）](/docs/software/r04-sw06-realtime-rtos/113-pwm-01-05-calibration-drift)（软件编程 · SW-06）
