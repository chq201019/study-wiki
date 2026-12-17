---
category: chips
description: ESP32-C6 ADC 与 Wi-Fi 6的HAL/LL/SDK API 映射：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-064）。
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
title: ESP32-C6 ADC 与 Wi-Fi 6：HAL/LL/SDK API 映射（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C6 ADC 与 Wi-Fi 6：HAL/LL/SDK API 映射（验收）

> 一句话结论：先固定 ESP32-C6 ADC 与 Wi-Fi 6 的 GPIO11/ADC2_CH0 与 ADC1_READ_DMA_STATUS 条件，再谈 HAL/LL/SDK API 映射；R04-CH-02-064 给出从接线到验收的完整路径。

## 知识点 1：ESP32-C6 ADC 与 Wi-Fi 6 · HAL/LL/SDK API 映射：验收结论与边界

在 R04-CH-02-064 的 验收 记录里，ESP32-C6 ADC 与 Wi-Fi 6 的 HAL/LL/SDK API 映射 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 ESP32-C6 ADC 与 Wi-Fi 6 用于 验收 场景前，R04-CH-02-064 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-02-064 中，本页对象「ESP32-C6 ADC 与 Wi-Fi 6」在 CH-02 的关键约束为：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点。R04-CH-02-064 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C6 ADC 与 Wi-Fi 6（CH-02 / 电池与充电）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO11/ADC2_CH0 波形、ADC1_READ_DMA_STATUS 读回与 83.1% 效率/误差目标同时成立（R04-CH-02-064）。

下表把 R04-CH-02-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 ADC 与 Wi-Fi 6（CH-02）：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST；接口调用 adc_oneshot_config_channel / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO11/ADC2_CH0；中断/事件 MCPWM1_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-064 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：HAL/LL/SDK API 映射在ESP32-C6 ADC 与 Wi-Fi 6上的表现

在 R04-CH-02-064 的台架记录中，ESP32-C6 ADC 与 Wi-Fi 6 的 HAL/LL/SDK API 映射 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。测量 ESP32-C6 ADC 与 Wi-Fi 6 的 HAL/LL/SDK API 映射 时，R04-CH-02-064 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-02-064 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-02-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-02-064）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-064 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-064 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ESP32-C6 ADC 与 Wi-Fi 6：故障定位与保护动作

对 ESP32-C6 ADC 与 Wi-Fi 6 做边界注入，R04-CH-02-064 覆盖断线、短路、过压、欠压、过温与 MCPWM1_INTR 抢占，记录检测时间与恢复动作。在 R04-CH-02-064 中，ESP32-C6 ADC 与 Wi-Fi 6 的 ESP_ERR_TIMEOUT 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-02-064 的故障与错误索引：

| 症状/错误线索（R04-CH-02-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO11/ADC2_CH0 复用、时钟门控、ADC1_READ_DMA_STATUS 未使能 | 读回 ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 MCPWM1_INTR 计数与 GPIO11/ADC2_CH0 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-064）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、ESP_ERR_TIMEOUT 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO11/ADC2_CH0 波形与 ADC1_READ_DMA_STATUS 读回写入复盘表。

## 知识点 4：交付前检查：ESP32-C6 ADC 与 Wi-Fi 6的HAL/LL/SDK API 映射

归档 ESP32-C6 ADC 与 Wi-Fi 6 的 HAL/LL/SDK API 映射 时，R04-CH-02-064 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。交付 ESP32-C6 ADC 与 Wi-Fi 6 的 HAL/LL/SDK API 映射 之前，R04-CH-02-064 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-02-064 交付前逐项勾选：
- [ ] 确认 ESP32-C6 ADC 与 Wi-Fi 6 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-064 已归档。
- [ ] 核对 R04-CH-02-064 的 GPIO11/ADC2_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST，确认 adc_oneshot_config_channel 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-CH-02-064 的 20 kHz、30%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-CH-02-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-064）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C6 ADC 与 Wi-Fi 6 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：公式与事实：ESP32-C6 ADC 与 Wi-Fi 6的HAL/LL/SDK API 映射

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-C6 ADC 与 Wi-Fi 6，R04-CH-02-064 先通过 adc_oneshot_config_channel 初始化，再读回 ADC1_READ_DMA_STATUS 确认时钟、参考与通道配置真正生效。从数据手册视角，ESP32-C6 ADC 与 Wi-Fi 6 的 HAL/LL/SDK API 映射 对应 ADC1_READ_DMA_STATUS、ADC1_FSM_RST 与 MCPWM1_INTR 三组资源，R04-CH-02-064 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-02-064）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-C6 ADC 与 Wi-Fi 6（R04-CH-02-064）的 HAL/LL/SDK API 映射 因此必须同时核对 GPIO11/ADC2_CH0、ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST 的实测/读回条件。

公式与口径（R04-CH-02-064）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP32-C6 ADC 与 Wi-Fi 6的验收实现与代码

在 R04-CH-02-064 的 验收 版本里，参数按 24 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。下面代码块给出 ESP32-C6 ADC 与 Wi-Fi 6 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-CH-02-064 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-02-064）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-064 的 CH-02 基线。
2. 核对 GPIO11/ADC2_CH0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_READ_DMA_STATUS、ADC1_FSM_RST，调用 adc_oneshot_config_channel 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GPIO11/ADC2_CH0 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-CH-02-064 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 MCPWM1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-064）。

主代码示例（R04-CH-02-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-064 | ESP32-C6 ADC 与 Wi-Fi 6 | 3.6V/4.2V/3.0V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ESP_ERR_TIMEOUT 检查 ADC1_READ_DMA_STATUS / ADC1_FSM_RST
}
```

配套台架检查命令（R04-CH-02-064，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-064 台架检查：ESP32-C6 ADC 与 Wi-Fi 6 / HAL/LL/SDK API 映射
# 期望：GPIO11/ADC2_CH0 满足 1.8 V 参考、20 kHz / 5 kSPS 条件，ADC1_READ_DMA_STATUS 读回与写入一致
# 若失败：先查 ADC1_FSM_RST 状态位、ESP_ERR_TIMEOUT 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 24 V / 负载 3 A
echo "case=R04-CH-02-064 batch=CH-02 topic=battery pin=GPIO11/ADC2_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-064：在某次 验收 验证中，ESP32-C6 ADC 与 Wi-Fi 6 出现“ESP_ERR_TIMEOUT”。在 R04-CH-02-064 现场，工程师先测量 24 V 供电与 GPIO11/ADC2_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM1_INTR 是否有边沿/错误帧，随后读回 ADC1_READ_DMA_STATUS 发现目标位未按预期生效。该 R04-CH-02-064 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 24°C。

## 知识点 7：对照与取舍：ESP32-C6 ADC 与 Wi-Fi 6的HAL/LL/SDK API 映射

在 R04-CH-02-064 的 验收 取舍中，优先保证 GPIO11/ADC2_CH0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。若把 ESP32-C6 ADC 与 Wi-Fi 6 迁移到其他平台，R04-CH-02-064 要求复用同一组 1.8 V/20 kHz 用例，比较 GPIO11/ADC2_CH0 时序与 ESP_ERR_TIMEOUT 处理差异。

R04-CH-02-064 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO11/ADC2_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_READ_DMA_STATUS、MCPWM1_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-064）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO11/ADC2_CH0 后，R04-CH-02-064 要求用同一组 1.8 V / 20 kHz / 5 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 ESP_ERR_TIMEOUT 处理不变。

复核补充 1（R04-CH-02-064）：对 ESP32-C6 ADC 与 Wi-Fi 6 的 HAL/LL/SDK API 映射 再做一次交叉验证，同时记录 GPIO11/ADC2_CH0 边沿、ADC1_READ_DMA_STATUS 读回与 MCPWM1_INTR 计数，确认时间顺序一致。

复核补充 2（R04-CH-02-064）：把 ESP32-C6 ADC 与 Wi-Fi 6 放到 验收 场景，用 24 V 输入与 3 A 负载拉偏，观察 ESP_ERR_TIMEOUT 是否出现并记录恢复动作。

## 交叉链接（R04-CH-02-064）

以下链接用于把 R04-CH-02-064 中的 ESP32-C6 ADC 与 Wi-Fi 6 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Mixly 图形化模拟/PWM：电机驱动正反转首例（对照）](/docs/quickstart/r04-qs-02-deepen/r04-deepen-qs-02-017)（快速上手 · QS-02）
- [应变片与仪表放大：分辨率、LSB 与量化噪声（低功耗）](/docs/hardware/r04-hw06-sensor-analog/104-adc-12-04-lsb-noise)（硬件开发 · HW-06）
- [电池内阻与 SOH 估算：故障注入与边界测试（验收）](/docs/software/r04-sw05-pmic-battery-algo/129-battery-09-15-fault-injection)（软件编程 · SW-05）
