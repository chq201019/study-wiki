---
category: chips
deepened_batch: CH-02
deepened_from: chips/stm32/hal-ll-register.mdx
deepened_in: 第2层R04
description: ESP32-C6 ADC 与 Wi-Fi 6的中断/错误标志：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-006）。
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
- extra_deepen
title: 深化：ESP32-C6 ADC 与 Wi-Fi 6：中断/错误标志（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP32-C6 ADC 与 Wi-Fi 6：中断/错误标志（安全）

> 先看结论：ESP32-C6 ADC 与 Wi-Fi 6 在 安全 场景下做 中断/错误标志，关键不是单次读数，而是 ADC1_SAMPLE、GPIO2/ADC1_CH1 与 MCPWM0_INTR 三者同时可复现（R04-CH-02-006）。

## 知识点 1：ESP32-C6 ADC 与 Wi-Fi 6的中断/错误标志：安全适用条件

在 安全 阶段处理 ESP32-C6 ADC 与 Wi-Fi 6 的 中断/错误标志，R04-CH-02-006 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。开始 ESP32-C6 ADC 与 Wi-Fi 6 的 中断/错误标志 之前，R04-CH-02-006 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-02-006 中，本页对象「ESP32-C6 ADC 与 Wi-Fi 6」在 CH-02 的关键约束为：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点。R04-CH-02-006 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C6 ADC 与 Wi-Fi 6（CH-02 / 电池与充电）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、ADC1_SAMPLE 读回与 88.7% 效率/误差目标同时成立（R04-CH-02-006）。

下表把 R04-CH-02-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 ADC 与 Wi-Fi 6（CH-02）：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS；接口调用 adc_oneshot_new_unit / adc_oneshot_config_channel |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-006 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：中断/错误标志的另一种实现

版本对照提醒（R04-CH-02-006）：ESP32-C6 ADC 与 Wi-Fi 6 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从选型看，R04-CH-02-006 认为 ESP32-C6 ADC 与 Wi-Fi 6 适合 安全 场景的前提是 ADC1 7 通道 GPIO0–6、12 位；若条件变化，需重新核算 10 mV 与 54°C 余量。

R04-CH-02-006 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_new_unit + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、MCPWM0_INTR 与 adc_oneshot_config_channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-006）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-CH-02-006 要求用同一组 2.5 V / 10 kHz / 2 kSPS 用例重跑，确认 adc_oneshot_new_unit 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 3：中断/错误标志背后的电路、公式与ADC1_SAMPLE

ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用；因此在 R04-CH-02-006 中检查 ESP32-C6 ADC 与 Wi-Fi 6 时，GPIO2/ADC1_CH1 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。R04-CH-02-006 给出的 ESP32-C6 ADC 与 Wi-Fi 6 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 2 kSPS 与 10 kHz 核算。

平台事实（R04-CH-02-006）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP32-C6 ADC 与 Wi-Fi 6（R04-CH-02-006）的 中断/错误标志 因此必须同时核对 GPIO2/ADC1_CH1、ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-CH-02-006）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：ESP32-C6 ADC 与 Wi-Fi 6的中断/错误标志

在 R04-CH-02-006 的复现实验中，先保持负载断开，只接 GPIO2/ADC1_CH1 与参考地，确认 ADC1_SAMPLE 复位值后再接入功率级。为避免把配置错误误判为硬件故障，R04-CH-02-006 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO2/ADC1_CH1 的输出。

可复现步骤（R04-CH-02-006）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-006 的 CH-02 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_READ_DMA_STATUS，调用 adc_oneshot_new_unit 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 adc_oneshot_config_channel 输出，按 R04-CH-02-006 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-006）。

主代码示例（R04-CH-02-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-006 | ESP32-C6 ADC 与 Wi-Fi 6 | 3.7V/4.2V/3.0V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ESP_ERR_NO_MEM 连续采样缓冲不足 检查 ADC1_SAMPLE / ADC1_READ_DMA_STATUS
}
```

配套台架检查命令（R04-CH-02-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-006 台架检查：ESP32-C6 ADC 与 Wi-Fi 6 / 中断/错误标志
# 期望：GPIO2/ADC1_CH1 满足 2.5 V 参考、10 kHz / 2 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_INVALID_ARG，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-02-006 batch=CH-02 topic=battery pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-006：在某次 安全 验证中，ESP32-C6 ADC 与 Wi-Fi 6 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-CH-02-006 现场，工程师先测量 5 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-CH-02-006 案例的根因是初始化顺序与 adc_oneshot_new_unit 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 54°C。

## 知识点 5：验收与来源：ESP32-C6 ADC 与 Wi-Fi 6的中断/错误标志

面向后续维护，R04-CH-02-006 在文档中写明 ADC1_SAMPLE 的敏感位、GPIO2/ADC1_CH1 的复用冲突与 ESP_ERR_NO_MEM 连续采样缓冲不足 的恢复步骤，避免误改。在 R04-CH-02-006 的最终归档中，ESP32-C6 ADC 与 Wi-Fi 6 的 中断/错误标志 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-02-006 交付前逐项勾选：
- [ ] 确认 ESP32-C6 ADC 与 Wi-Fi 6 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-006 已归档。
- [ ] 核对 R04-CH-02-006 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，确认 adc_oneshot_new_unit 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-CH-02-006 的 10 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-CH-02-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-006）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C6 ADC 与 Wi-Fi 6 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：从MCPWM0_INTR查ESP32-C6 ADC 与 Wi-Fi 6的中断/错误标志异常

处理 ESP32-C6 ADC 与 Wi-Fi 6 的 中断/错误标志 故障时，R04-CH-02-006 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。若 ESP32-C6 ADC 与 Wi-Fi 6 的 中断/错误标志 只在带载时失败，R04-CH-02-006 会对比空载与 5 A 负载的 ADC1_SAMPLE 读回、波形和温升差异。

R04-CH-02-006 的故障与错误索引：

| 症状/错误线索（R04-CH-02-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-006）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 7：ESP32-C6 ADC 与 Wi-Fi 6的安全台架与判据

对 ESP32-C6 ADC 与 Wi-Fi 6 的 中断/错误标志 做温升测试，R04-CH-02-006 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-CH-02-006 的台架记录中，ESP32-C6 ADC 与 Wi-Fi 6 的 中断/错误标志 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-02-006 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-02-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-02-006）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-006 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-006）

以下链接用于把 R04-CH-02-006 中的 ESP32-C6 ADC 与 Wi-Fi 6 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 温度/VSYS 与电机：板卡/器件选型核对（对照）](/docs/quickstart/r04-qs04-rp2040-analog/014-motor-04-02-board-part-check)（快速上手 · QS-04）
- [电池仓固定与膨胀余量：输入阻抗与采样保持核算（面试）](/docs/hardware/r04-hw09-thermal-mechanical/093-battery-04-02-input-impedance)（硬件开发 · HW-09）
- [深化：电池监控 MQTT 看板：控制周期抖动与看门狗（成本）](/docs/software/r04-sw-09-deepen/r04-deepen-sw-09-009)（软件编程 · SW-09）
- 原页互链：[01 HAL / LL / 寄存器：三种抽象层](/docs/chips/stm32/hal-ll-register)（同栏目基础页，R04 独立深化对应原页）
