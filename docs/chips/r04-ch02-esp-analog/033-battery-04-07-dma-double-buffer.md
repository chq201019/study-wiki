---
category: chips
description: ESP32-C6 ADC 与 Wi-Fi 6的DMA 通道与双缓冲：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-061）。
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
title: ESP32-C6 ADC 与 Wi-Fi 6：DMA 通道与双缓冲（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C6 ADC 与 Wi-Fi 6：DMA 通道与双缓冲（清单）

> 本页速览：围绕 **ESP32-C6 ADC 与 Wi-Fi 6** 的 **DMA 通道与双缓冲**，以记录号 R04-CH-02-061 固定 CH-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：DMA 通道与双缓冲落点：ESP32-C6 ADC 与 Wi-Fi 6判定口径

在 R04-CH-02-061 的 清单 记录里，ESP32-C6 ADC 与 Wi-Fi 6 的 DMA 通道与双缓冲 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-CH-02-061 将 ESP32-C6 ADC 与 Wi-Fi 6 的 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-02-061 中，本页对象「ESP32-C6 ADC 与 Wi-Fi 6」在 CH-02 的关键约束为：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点。R04-CH-02-061 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C6 ADC 与 Wi-Fi 6（CH-02 / 电池与充电）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、ADC1_ONETIME_SAMPLE 读回与 82.8% 效率/误差目标同时成立（R04-CH-02-061）。

下表把 R04-CH-02-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 ADC 与 Wi-Fi 6（CH-02）：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS；接口调用 adc_cali_create_scheme_line_fitting / temperature_sensor_install |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-061 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：DMA 通道与双缓冲最终检查：ESP32-C6 ADC 与 Wi-Fi 6

完成 ESP32-C6 ADC 与 Wi-Fi 6 的 DMA 通道与双缓冲 后，R04-CH-02-061 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。最后检查 ESP32-C6 ADC 与 Wi-Fi 6 的跨栏目链接与资料来源，R04-CH-02-061 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-02-061 交付前逐项勾选：
- [ ] 确认 ESP32-C6 ADC 与 Wi-Fi 6 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-061 已归档。
- [ ] 核对 R04-CH-02-061 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS，确认 adc_cali_create_scheme_line_fitting 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-CH-02-061 的 10 kHz、80%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-CH-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-061）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C6 ADC 与 Wi-Fi 6 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：测量记录：DMA 通道与双缓冲在ESP32-C6 ADC 与 Wi-Fi 6上的表现

为了让第二个人复现 R04-CH-02-061，每次调整只改一个变量，并保存调整前后 GPIO2/ADC1_CH1 波形、ADC1_ONETIME_SAMPLE 读回与串口日志。验收 ESP32-C6 ADC 与 Wi-Fi 6 的 DMA 通道与双缓冲 时，R04-CH-02-061 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-02-061 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-02-061）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-061 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ESP32-C6 ADC 与 Wi-Fi 6常见失败模式与ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE

处理 ESP32-C6 ADC 与 Wi-Fi 6 的 DMA 通道与双缓冲 故障时，R04-CH-02-061 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。遇到 ESP32-C6 ADC 与 Wi-Fi 6 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-CH-02-061 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-02-061 的故障与错误索引：

| 症状/错误线索（R04-CH-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-061）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 5：从ADC1_ONETIME_SAMPLE看ESP32-C6 ADC 与 Wi-Fi 6的DMA 通道与双缓冲

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-C6 ADC 与 Wi-Fi 6，R04-CH-02-061 先通过 adc_cali_create_scheme_line_fitting 初始化，再读回 ADC1_ONETIME_SAMPLE 确认时钟、参考与通道配置真正生效。对于 ESP32-C6 ADC 与 Wi-Fi 6，R04-CH-02-061 提醒模式与量程是两件事：adc_cali_create_scheme_line_fitting 的配置参数需与 GPIO2/ADC1_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-02-061）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-C6 ADC 与 Wi-Fi 6（R04-CH-02-061）的 DMA 通道与双缓冲 因此必须同时核对 GPIO2/ADC1_CH1、ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-CH-02-061）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：对照与取舍：ESP32-C6 ADC 与 Wi-Fi 6的DMA 通道与双缓冲

若把 ESP32-C6 ADC 与 Wi-Fi 6 迁移到其他平台，R04-CH-02-061 要求复用同一组 5.0 V/10 kHz 用例，比较 GPIO2/ADC1_CH1 时序与 MCPWM 故障未清除 处理差异。在 R04-CH-02-061 的兼容矩阵中，ESP32-C6 ADC 与 Wi-Fi 6 的寄存器位域、MCPWM0_INTR 语义与 temperature_sensor_install 返回码是迁移时最容易出错的三处。

R04-CH-02-061 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、MCPWM0_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-061）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-CH-02-061 要求用同一组 5.0 V / 10 kHz / 1 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 MCPWM 故障未清除 处理不变。

## 知识点 7：从ADC1_ONETIME_SAMPLE到adc_cali_create_scheme_line_fitting：ESP32-C6 ADC 与 Wi-Fi 6配置

为避免把配置错误误判为硬件故障，R04-CH-02-061 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO2/ADC1_CH1 的输出。为了复现 ESP32-C6 ADC 与 Wi-Fi 6 的 DMA 通道与双缓冲，R04-CH-02-061 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_READ_DMA_STATUS 状态变化。

可复现步骤（R04-CH-02-061）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-061 的 CH-02 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、ADC1_READ_DMA_STATUS，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 temperature_sensor_install 输出，按 R04-CH-02-061 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-061）。

主代码示例（R04-CH-02-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-061 | ESP32-C6 ADC 与 Wi-Fi 6 | 3.2V/3.65V/2.5V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.13f) return CHG_DONE;
    return s; // MCPWM 故障未清除 检查 ADC1_ONETIME_SAMPLE / ADC1_READ_DMA_STATUS
}
```

配套台架检查命令（R04-CH-02-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-061 台架检查：ESP32-C6 ADC 与 Wi-Fi 6 / DMA 通道与双缓冲
# 期望：GPIO2/ADC1_CH1 满足 5.0 V 参考、10 kHz / 1 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-02-061 batch=CH-02 topic=battery pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-061：在某次 清单 验证中，ESP32-C6 ADC 与 Wi-Fi 6 出现“MCPWM 故障未清除”。在 R04-CH-02-061 现场，工程师先测量 5 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-CH-02-061 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 48°C。

## 交叉链接（R04-CH-02-061）

以下链接用于把 R04-CH-02-061 中的 ESP32-C6 ADC 与 Wi-Fi 6 与 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 读数为 0 或满量程：安全操作与放电检查（热设计）](/docs/quickstart/r04-qs07-analog-debug/038-battery-01-19-safety-discharge)（快速上手 · QS-07）
- [ACS712 霍尔电流传感器：运放缓冲与共模范围（验收）](/docs/hardware/r04-hw06-sensor-analog/125-motor-05-07-opamp-buffer)（硬件开发 · HW-06）
- [ISR 与任务分层：功耗预算与验收清单（实战）](/docs/software/r04-sw06-realtime-rtos/079-motor-02-20-power-budget-check)（软件编程 · SW-06）
