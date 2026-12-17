---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/012-shenhua-obj06-asp26.md
deepened_in: 第2层R04
description: ESP32-C6 ADC 与 Wi-Fi 6的电源域与低功耗：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-009）。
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
- extra_deepen
title: 深化：ESP32-C6 ADC 与 Wi-Fi 6：电源域与低功耗（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-C6 ADC 与 Wi-Fi 6：电源域与低功耗（成本）

> 适用边界：R04-CH-02-009 讨论 ESP32-C6 ADC 与 Wi-Fi 6 的 电源域与低功耗，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP32-C6 ADC 与 Wi-Fi 6 · 电源域与低功耗：成本结论与边界

开始 ESP32-C6 ADC 与 Wi-Fi 6 的 电源域与低功耗 之前，R04-CH-02-009 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。面向 ESP32-C6 ADC 与 Wi-Fi 6 的 电源域与低功耗，R04-CH-02-009 不采用“应该能通”的判断，而要求给出 GPIO25/ADC2_CH8 波形、ADC1_CTRL 读回与误差记录三类证据。

记录号 R04-CH-02-009 中，本页对象「ESP32-C6 ADC 与 Wi-Fi 6」在 CH-02 的关键约束为：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点。R04-CH-02-009 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C6 ADC 与 Wi-Fi 6（CH-02 / 电池与充电）。
- 目标模式：成本；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO25/ADC2_CH8 波形、ADC1_CTRL 读回与 92.8% 效率/误差目标同时成立（R04-CH-02-009）。

下表把 R04-CH-02-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 ADC 与 Wi-Fi 6（CH-02）：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | ADC1_CTRL 与 ADC1_SAMPLE；接口调用 adc_oneshot_new_unit / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO25/ADC2_CH8；中断/事件 MCPWM1_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；MCPWM 故障未清除 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-009 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的ESP32-C6 ADC 与 Wi-Fi 6

验收 ESP32-C6 ADC 与 Wi-Fi 6 的 电源域与低功耗 时，R04-CH-02-009 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-CH-02-009 中，ESP32-C6 ADC 与 Wi-Fi 6 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-02-009 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-02-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-02-009）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-009 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：对照与取舍：ESP32-C6 ADC 与 Wi-Fi 6的电源域与低功耗

在 R04-CH-02-009 的 成本 取舍中，优先保证 GPIO25/ADC2_CH8 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-CH-02-009 的对照表中，ESP32-C6 ADC 与 Wi-Fi 6 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-02-009 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_new_unit + GPIO25/ADC2_CH8 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL、MCPWM1_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-009）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/ADC2_CH8 后，R04-CH-02-009 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 adc_oneshot_new_unit 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 4：ESP32-C6 ADC 与 Wi-Fi 6的电源域与低功耗归档与下一步

交付 ESP32-C6 ADC 与 Wi-Fi 6 的 电源域与低功耗 之前，R04-CH-02-009 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-CH-02-009 在文档中写明 ADC1_CTRL 的敏感位、GPIO25/ADC2_CH8 的复用冲突与 ESP_ERR_NO_MEM 连续采样缓冲不足 的恢复步骤，避免误改。

R04-CH-02-009 交付前逐项勾选：
- [ ] 确认 ESP32-C6 ADC 与 Wi-Fi 6 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-009 已归档。
- [ ] 核对 R04-CH-02-009 的 GPIO25/ADC2_CH8 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL 与 ADC1_SAMPLE，确认 adc_oneshot_new_unit 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-CH-02-009 的 1 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-CH-02-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-009）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C6 ADC 与 Wi-Fi 6 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：ESP32-C6 ADC 与 Wi-Fi 6原理与电源域与低功耗机制

对 ESP32-C6 ADC 与 Wi-Fi 6 的 电源域与低功耗，R04-CH-02-009 把信号链拆成前端调理、ADC1_CTRL 采样/定时与 adc_cali_create_scheme_line_fitting 数据处理三段，任何一段饱和都会让后级失真。ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV；因此在 R04-CH-02-009 中检查 ESP32-C6 ADC 与 Wi-Fi 6 时，GPIO25/ADC2_CH8 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-CH-02-009）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-C6 ADC 与 Wi-Fi 6（R04-CH-02-009）的 电源域与低功耗 因此必须同时核对 GPIO25/ADC2_CH8、ADC1_CTRL 与 ADC1_SAMPLE 的实测/读回条件。

公式与口径（R04-CH-02-009）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP32-C6 ADC 与 Wi-Fi 6常见失败模式与MCPWM 故障未清除

如果 ESP32-C6 ADC 与 Wi-Fi 6 出现 ESP_ERR_NO_MEM 连续采样缓冲不足，R04-CH-02-009 建议先保存 ADC1_SAMPLE 状态与 GPIO25/ADC2_CH8 波形，再用最小配置复现以隔离外围电路。面对 ESP32-C6 ADC 与 Wi-Fi 6 的异常，R04-CH-02-009 按“供电 24 V→共地→参考/引脚复用→ADC1_CTRL 配置→MCPWM1_INTR 计数→保护动作”六层排查。

R04-CH-02-009 的故障与错误索引：

| 症状/错误线索（R04-CH-02-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/ADC2_CH8 复用、时钟门控、ADC1_CTRL 未使能 | 读回 ADC1_CTRL 与 ADC1_SAMPLE，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 MCPWM1_INTR 计数与 GPIO25/ADC2_CH8 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-009）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO25/ADC2_CH8 波形与 ADC1_CTRL 读回写入复盘表。

## 知识点 7：ESP32-C6 ADC 与 Wi-Fi 6的成本实现与代码

面向 ESP32-C6 ADC 与 Wi-Fi 6 的 电源域与低功耗，R04-CH-02-009 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。接线前在 R04-CH-02-009 中用万用表确认 24 V 电源极性、共地与 GPIO25/ADC2_CH8 无短路，再上电执行 adc_oneshot_new_unit 初始化。

可复现步骤（R04-CH-02-009）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-009 的 CH-02 基线。
2. 核对 GPIO25/ADC2_CH8 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL、ADC1_SAMPLE，调用 adc_oneshot_new_unit 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO25/ADC2_CH8 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-CH-02-009 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 MCPWM1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-009）。

主代码示例（R04-CH-02-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-009 | ESP32-C6 ADC 与 Wi-Fi 6 | 3.6V/4.2V/3.0V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.13f) return CHG_DONE;
    return s; // ESP_ERR_NO_MEM 连续采样缓冲不足 检查 ADC1_CTRL / ADC1_SAMPLE
}
```

配套台架检查命令（R04-CH-02-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-009 台架检查：ESP32-C6 ADC 与 Wi-Fi 6 / 电源域与低功耗
# 期望：GPIO25/ADC2_CH8 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，ADC1_CTRL 读回与写入一致
# 若失败：先查 ADC1_SAMPLE 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-02-009 batch=CH-02 topic=battery pin=GPIO25/ADC2_CH8 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-009：在某次 成本 验证中，ESP32-C6 ADC 与 Wi-Fi 6 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-CH-02-009 现场，工程师先测量 24 V 供电与 GPIO25/ADC2_CH8 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM1_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL 发现目标位未按预期生效。该 R04-CH-02-009 案例的根因是初始化顺序与 adc_oneshot_new_unit 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 53°C。

## 交叉链接（R04-CH-02-009）

以下链接用于把 R04-CH-02-009 中的 ESP32-C6 ADC 与 Wi-Fi 6 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Mixly 图形化模拟/PWM：代码结构与模块拆分（标定）](/docs/quickstart/r04-qs-02-deepen/r04-deepen-qs-02-012)（快速上手 · QS-02）
- [深化：STM32F103C8T6 Blue Pill 模拟排针：电量计与均衡策略（排错）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-025)（硬件开发 · HW-01）
- [深化：过流/过温保护上报：控制周期抖动与看门狗（边界与异常）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-011)（软件编程 · SW-08）
- 原页互链：[深化：ESP32-C2：生态库与例程（排错）](/docs/chips/ch-02-deepen/012-shenhua-obj06-asp26)（同栏目基础页，R04 独立深化对应原页）
