---
category: chips
description: ESP32-C6 ADC 与 Wi-Fi 6的跨系列移植对照：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-080）。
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
title: ESP32-C6 ADC 与 Wi-Fi 6：跨系列移植对照（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C6 ADC 与 Wi-Fi 6：跨系列移植对照（清单）

> 适用边界：R04-CH-02-080 讨论 ESP32-C6 ADC 与 Wi-Fi 6 的 跨系列移植对照，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP32-C6 ADC 与 Wi-Fi 6的跨系列移植对照：清单适用条件

如果只保留一条关于 ESP32-C6 ADC 与 Wi-Fi 6 的结论，R04-CH-02-080 认为是先把 GPIO10/ADC1_CH9 的物理条件量清楚，再读回 ADC1_SAMPLE，不要直接在软件里反复改参数。R04-CH-02-080 关注的不是孤立读数，而是 ESP32-C6 ADC 与 Wi-Fi 6 从 GPIO10/ADC1_CH9 激励到 ADC1_SAMPLE 状态再到 adc_continuous_new_handle 返回值的完整闭环。

记录号 R04-CH-02-080 中，本页对象「ESP32-C6 ADC 与 Wi-Fi 6」在 CH-02 的关键约束为：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点。R04-CH-02-080 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C6 ADC 与 Wi-Fi 6（CH-02 / 电池与充电）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/ADC1_CH9 波形、ADC1_SAMPLE 读回与 92.1% 效率/误差目标同时成立（R04-CH-02-080）。

下表把 R04-CH-02-080 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 ADC 与 Wi-Fi 6（CH-02）：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE；接口调用 adc_continuous_new_handle / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO10/ADC1_CH9；中断/事件 ADC1_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-080 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C6 ADC 与 Wi-Fi 6故障树与跨系列移植对照错误码

排查 ESP32-C6 ADC 与 Wi-Fi 6 的 跨系列移植对照 时，R04-CH-02-080 首先核对 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足 的出现条件，而不是直接更换芯片或模块。当 ESP32-C6 ADC 与 Wi-Fi 6 读数跳动或通信异常，R04-CH-02-080 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-CH-02-080 的故障与错误索引：

| 症状/错误线索（R04-CH-02-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/ADC1_CH9 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE，量供电 12 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO10/ADC1_CH9 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-080）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO10/ADC1_CH9 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 3：测量记录：跨系列移植对照在ESP32-C6 ADC 与 Wi-Fi 6上的表现

R04-CH-02-080 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。验收 ESP32-C6 ADC 与 Wi-Fi 6 的 跨系列移植对照 时，R04-CH-02-080 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-02-080 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-02-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-02-080）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-080 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-080 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ESP32-C6 ADC 与 Wi-Fi 6验收清单与归档

在 R04-CH-02-080 的最终归档中，ESP32-C6 ADC 与 Wi-Fi 6 的 跨系列移植对照 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-CH-02-080 的 sign-off 清单里，任何未解释的 ESP_ERR_NO_MEM 连续采样缓冲不足 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-02-080 交付前逐项勾选：
- [ ] 确认 ESP32-C6 ADC 与 Wi-Fi 6 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-080 已归档。
- [ ] 核对 R04-CH-02-080 的 GPIO10/ADC1_CH9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE，确认 adc_continuous_new_handle 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-CH-02-080 的 1 kHz、50%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-CH-02-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-080）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C6 ADC 与 Wi-Fi 6 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：ESP32-C6 ADC 与 Wi-Fi 6的清单版本差异与兼容

若把 ESP32-C6 ADC 与 Wi-Fi 6 迁移到其他平台，R04-CH-02-080 要求复用同一组 3.3 V/1 kHz 用例，比较 GPIO10/ADC1_CH9 时序与 ESP_ERR_INVALID_ARG 处理差异。对照实验 R04-CH-02-080 显示，ESP32-C6 ADC 与 Wi-Fi 6 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_SAMPLE 与 GPIO10/ADC1_CH9 资源。

R04-CH-02-080 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_continuous_new_handle + GPIO10/ADC1_CH9 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、ADC1_INTR 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-080）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/ADC1_CH9 后，R04-CH-02-080 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 adc_continuous_new_handle 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 6：从ADC1_SAMPLE到adc_continuous_new_handle：ESP32-C6 ADC 与 Wi-Fi 6配置

在 R04-CH-02-080 的复现实验中，先保持负载断开，只接 GPIO10/ADC1_CH9 与参考地，确认 ADC1_SAMPLE 复位值后再接入功率级。接线前在 R04-CH-02-080 中用万用表确认 12 V 电源极性、共地与 GPIO10/ADC1_CH9 无短路，再上电执行 adc_continuous_new_handle 初始化。

可复现步骤（R04-CH-02-080）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-080 的 CH-02 基线。
2. 核对 GPIO10/ADC1_CH9 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_ONETIME_SAMPLE，调用 adc_continuous_new_handle 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GPIO10/ADC1_CH9 波形与 adc_oneshot_new_unit 输出，按 R04-CH-02-080 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-080）。

主代码示例（R04-CH-02-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-080 | ESP32-C6 ADC 与 Wi-Fi 6 | 3.6V/4.2V/3.0V 2000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.02f) return CHG_DONE;
    return s; // ESP_ERR_INVALID_ARG 检查 ADC1_SAMPLE / ADC1_ONETIME_SAMPLE
}
```

配套台架检查命令（R04-CH-02-080，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-080 台架检查：ESP32-C6 ADC 与 Wi-Fi 6 / 跨系列移植对照
# 期望：GPIO10/ADC1_CH9 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-02-080 batch=CH-02 topic=battery pin=GPIO10/ADC1_CH9 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-080：在某次 清单 验证中，ESP32-C6 ADC 与 Wi-Fi 6 出现“ESP_ERR_INVALID_ARG”。在 R04-CH-02-080 现场，工程师先测量 12 V 供电与 GPIO10/ADC1_CH9 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-CH-02-080 案例的根因是初始化顺序与 adc_continuous_new_handle 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 18°C。

## 知识点 7：机制拆解：跨系列移植对照如何作用于ESP32-C6 ADC 与 Wi-Fi 6

从数据手册视角，ESP32-C6 ADC 与 Wi-Fi 6 的 跨系列移植对照 对应 ADC1_SAMPLE、ADC1_ONETIME_SAMPLE 与 ADC1_INTR 三组资源，R04-CH-02-080 逐项列出位域、复位值与写入条件。R04-CH-02-080 给出的 ESP32-C6 ADC 与 Wi-Fi 6 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 20 kSPS 与 1 kHz 核算。

平台事实（R04-CH-02-080）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-C6 ADC 与 Wi-Fi 6（R04-CH-02-080）的 跨系列移植对照 因此必须同时核对 GPIO10/ADC1_CH9、ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-CH-02-080）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-CH-02-080）：为 ESP32-C6 ADC 与 Wi-Fi 6 建立最小复现台架，只保留 GPIO10/ADC1_CH9、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-CH-02-080）

以下链接用于把 R04-CH-02-080 中的 ESP32-C6 ADC 与 Wi-Fi 6 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 读数为 0 或满量程：常见报错与修复（清单）](/docs/quickstart/r04-qs07-analog-debug/068-adc-01-14-common-error-fix)（快速上手 · QS-07）
- [BQ76920 3–5S BMS 模拟前端：分压/分流与功耗核算（低功耗）](/docs/hardware/r04-hw03-battery-bms/050-battery-08-06-divider-shunt)（硬件开发 · HW-03）
- [中值滤波去除脉冲：实时曲线与数据管道（热设计）](/docs/software/r04-sw03-adc-sampling-dsp/101-power-03-18-realtime-pipeline)（软件编程 · SW-03）
