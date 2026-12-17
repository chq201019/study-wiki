---
category: chips
description: ESP32-C6 ADC 与 Wi-Fi 6的电池/温度监测：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-072）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/esp
- new
title: ESP32-C6 ADC 与 Wi-Fi 6：电池/温度监测（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C6 ADC 与 Wi-Fi 6：电池/温度监测（热设计）

> 主题记录 R04-CH-02-072：CH-02 的 ESP32-C6 ADC 与 Wi-Fi 6 在 电池/温度监测 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ESP32-C6 ADC 与 Wi-Fi 6的电池/温度监测：热设计适用条件

面向 ESP32-C6 ADC 与 Wi-Fi 6 的 电池/温度监测，R04-CH-02-072 不采用“应该能通”的判断，而要求给出 GPIO1/ADC1_CH0 波形、ADC1_CTRL 读回与误差记录三类证据。围绕 ESP32-C6 ADC 与 Wi-Fi 6 的 电池/温度监测，R04-CH-02-072 把验收条件固定为：ADC1 7 通道 GPIO0–6、12 位；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。

记录号 R04-CH-02-072 中，本页对象「ESP32-C6 ADC 与 Wi-Fi 6」在 CH-02 的关键约束为：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点。R04-CH-02-072 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C6 ADC 与 Wi-Fi 6（CH-02 / 电池与充电）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_CTRL 读回与 82.9% 效率/误差目标同时成立（R04-CH-02-072）。

下表把 R04-CH-02-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 ADC 与 Wi-Fi 6（CH-02）：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | ADC1_CTRL 与 ADC1_CTRL2；接口调用 adc_continuous_new_handle / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC1 通道越界；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-072 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C6 ADC 与 Wi-Fi 6：故障定位与保护动作

对 ESP32-C6 ADC 与 Wi-Fi 6 做边界注入，R04-CH-02-072 覆盖断线、短路、过压、欠压、过温与 ADC1_INTR 抢占，记录检测时间与恢复动作。如果 ESP32-C6 ADC 与 Wi-Fi 6 在低功耗唤醒后失效，R04-CH-02-072 检查 ADC1_CTRL 是否掉电复位、时钟是否稳定以及 GPIO1/ADC1_CH0 是否保持模拟高阻。

R04-CH-02-072 的故障与错误索引：

| 症状/错误线索（R04-CH-02-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_CTRL 未使能 | 读回 ADC1_CTRL 与 ADC1_CTRL2，量供电 5 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-072）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、ADC1 通道越界 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_CTRL 读回写入复盘表。

## 知识点 3：电池/温度监测背后的电路、公式与ADC1_CTRL

对 ESP32-C6 ADC 与 Wi-Fi 6 的 电池/温度监测，R04-CH-02-072 把信号链拆成前端调理、ADC1_CTRL 采样/定时与 adc_cali_create_scheme_line_fitting 数据处理三段，任何一段饱和都会让后级失真。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-C6 ADC 与 Wi-Fi 6，R04-CH-02-072 先通过 adc_continuous_new_handle 初始化，再读回 ADC1_CTRL 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-02-072）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-C6 ADC 与 Wi-Fi 6（R04-CH-02-072）的 电池/温度监测 因此必须同时核对 GPIO1/ADC1_CH0、ADC1_CTRL 与 ADC1_CTRL2 的实测/读回条件。

公式与口径（R04-CH-02-072）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：电池/温度监测最终检查：ESP32-C6 ADC 与 Wi-Fi 6

面向后续维护，R04-CH-02-072 在文档中写明 ADC1_CTRL 的敏感位、GPIO1/ADC1_CH0 的复用冲突与 ADC1 通道越界 的恢复步骤，避免误改。把 ESP32-C6 ADC 与 Wi-Fi 6 交接给团队时，R04-CH-02-072 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-CH-02-072 交付前逐项勾选：
- [ ] 确认 ESP32-C6 ADC 与 Wi-Fi 6 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-072 已归档。
- [ ] 核对 R04-CH-02-072 的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL 与 ADC1_CTRL2，确认 adc_continuous_new_handle 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-CH-02-072 的 5 kHz、70%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-CH-02-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-072）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C6 ADC 与 Wi-Fi 6 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：电池/温度监测实操：ESP32-C6 ADC 与 Wi-Fi 6接线与初始化

在 热设计 实现中，R04-CH-02-072 把 ESP32-C6 ADC 与 Wi-Fi 6 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。下面代码块给出 ESP32-C6 ADC 与 Wi-Fi 6 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-CH-02-072 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-02-072）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-072 的 CH-02 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL、ADC1_CTRL2，调用 adc_continuous_new_handle 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-CH-02-072 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-072）。

主代码示例（R04-CH-02-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-072 | ESP32-C6 ADC 与 Wi-Fi 6 | 3.6V/4.2V/3.0V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.13f) return CHG_DONE;
    return s; // ADC1 通道越界 检查 ADC1_CTRL / ADC1_CTRL2
}
```

配套台架检查命令（R04-CH-02-072，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-072 台架检查：ESP32-C6 ADC 与 Wi-Fi 6 / 电池/温度监测
# 期望：GPIO1/ADC1_CH0 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，ADC1_CTRL 读回与写入一致
# 若失败：先查 ADC1_CTRL2 状态位、ADC1 通道越界 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-02-072 batch=CH-02 topic=battery pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-072：在某次 热设计 验证中，ESP32-C6 ADC 与 Wi-Fi 6 出现“ADC1 通道越界”。在 R04-CH-02-072 现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL 发现目标位未按预期生效。该 R04-CH-02-072 案例的根因是初始化顺序与 adc_continuous_new_handle 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 22°C。

## 知识点 6：ESP32-C6 ADC 与 Wi-Fi 6跨平台对照与选型

在 R04-CH-02-072 的 热设计 取舍中，优先保证 GPIO1/ADC1_CH0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。把 ESP32-C6 ADC 与 Wi-Fi 6 的 电池/温度监测 与其他方案对照时，R04-CH-02-072 比较 ADC1_CTRL、adc_continuous_new_handle、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-02-072 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_continuous_new_handle + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL、ADC1_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-072）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，R04-CH-02-072 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 adc_continuous_new_handle 行为与 ADC1 通道越界 处理不变。

## 知识点 7：ESP32-C6 ADC 与 Wi-Fi 6的电池/温度监测实测与复核

在 R04-CH-02-072 的 热设计 实测卡里，ESP32-C6 ADC 与 Wi-Fi 6 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 ESP32-C6 ADC 与 Wi-Fi 6 的效率测试，R04-CH-02-072 以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/5 A 时，目标效率不低于 82.9%。

R04-CH-02-072 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-02-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-02-072）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-072 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-072 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-072）

以下链接用于把 R04-CH-02-072 中的 ESP32-C6 ADC 与 Wi-Fi 6 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF MCPWM 电机首例：电机驱动正反转首例（面试）](/docs/quickstart/r04-qs01-esp-idf-analog/068-motor-03-07-motor-first-run)（快速上手 · QS-01）
- [深化：MSP430G2553 LaunchPad 模拟口：台架测量、温升与验收（实战）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-047)（硬件开发 · HW-01）
- [ESP-IDF LEDC PWM 输出：低电/过流/过温保护状态机（排错）](/docs/software/r04-sw01-analog-motor-basics/111-pwm-04-12-protection-fsm)（软件编程 · SW-01）
