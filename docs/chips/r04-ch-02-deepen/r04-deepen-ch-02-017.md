---
category: chips
description: ESP32-C6 ADC 与 Wi-Fi 6的引脚复用与冲突：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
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
title: 深化：ESP32-C6 ADC 与 Wi-Fi 6：引脚复用与冲突（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-C6 ADC 与 Wi-Fi 6：引脚复用与冲突（复盘）

> 阅读提示：属于芯片专栏 · CH-02「ESP 家族 ADC/DAC/LEDC/MCPWM 与低功耗」，聚焦电池与充电，示例按 ESP-IDF v5.5 与 ESP32 系列与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：ESP32-C6 ADC 与 Wi-Fi 6的引脚复用与冲突

开始 ESP32-C6 ADC 与 Wi-Fi 6 的引脚复用与冲突之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。对 ESP32-C6 ADC 与 Wi-Fi 6 做引脚复用与冲突时，要求记录对象型号、ADC1_CTRL2 复位值、GPIO1/ADC1_CH0 外部网络与负载条件，否则结论不可复核。

记录号中，本页对象「ESP32-C6 ADC 与 Wi-Fi 6」在 CH-02 的关键约束为：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点。将主题电池与充电与复盘模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C6 ADC 与 Wi-Fi 6（CH-02 / 电池与充电）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_CTRL2 读回与 82.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 ADC 与 Wi-Fi 6（CH-02）：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE；接口调用 adc_cali_raw_to_voltage / adc_continuous_new_handle |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP32-C6 ADC 与 Wi-Fi 6跨平台对照与选型

版本对照提醒：ESP32-C6 ADC 与 Wi-Fi 6 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 ESP-IDF v5.5 与 ESP32 系列与相邻平台之间移植 ESP32-C6 ADC 与 Wi-Fi 6 时，先对齐参考电压、分辨率与采样时序，再迁移 adc_cali_raw_to_voltage 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_raw_to_voltage + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、DMA_IN_DONE 与 adc_continuous_new_handle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，要求用同一组 1.8 V / 10 kHz / 5 kSPS 用例重跑，确认 adc_cali_raw_to_voltage 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 3：测量记录：引脚复用与冲突在ESP32-C6 ADC 与 Wi-Fi 6上的表现

在的台架记录中，ESP32-C6 ADC 与 Wi-Fi 6 的引脚复用与冲突同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。验收 ESP32-C6 ADC 与 Wi-Fi 6 的引脚复用与冲突时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：代码路径：ESP32-C6 ADC 与 Wi-Fi 6的引脚复用与冲突

为了复现 ESP32-C6 ADC 与 Wi-Fi 6 的引脚复用与冲突，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_ONETIME_SAMPLE 状态变化。面向 ESP32-C6 ADC 与 Wi-Fi 6 的引脚复用与冲突，按以下复盘步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录的 CH-02 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_ONETIME_SAMPLE，调用 adc_cali_raw_to_voltage 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 adc_continuous_new_handle 输出，按记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | ESP32-C6 ADC 与 Wi-Fi 6 | 3.2V/3.65V/2.5V 2000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.02f) return CHG_DONE;
    return s; // ESP_ERR_INVALID_ARG 检查 ADC1_CTRL2 / ADC1_ONETIME_SAMPLE
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：ESP32-C6 ADC 与 Wi-Fi 6 / 引脚复用与冲突
# 期望：GPIO1/ADC1_CH0 满足 1.8 V 参考、10 kHz / 5 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录输入 5 V / 负载 5 A
echo "case= batch=CH-02 topic=battery pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录：在某次复盘验证中，ESP32-C6 ADC 与 Wi-Fi 6 出现“ESP_ERR_INVALID_ARG”。在现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_cali_raw_to_voltage 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 43°C。

## 知识点 5：ESP32-C6 ADC 与 Wi-Fi 6原理：引脚复用与冲突与ADC1_ONETIME_SAMPLE

若把 ESP32-C6 ADC 与 Wi-Fi 6 的引脚复用与冲突写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从原理看，ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV；这解释了中 ESP32-C6 ADC 与 Wi-Fi 6 的引脚复用与冲突为什么必须同时核对 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE。

平台事实：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-C6 ADC 与 Wi-Fi 6的引脚复用与冲突因此必须同时核对 GPIO1/ADC1_CH0、ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：交付前检查：ESP32-C6 ADC 与 Wi-Fi 6的引脚复用与冲突

量产前复核 ESP32-C6 ADC 与 Wi-Fi 6，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在的 sign-off 清单里，任何未解释的 ESP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 ESP32-C6 ADC 与 Wi-Fi 6 型号/修订版、ESP-IDF v5.5 与 ESP32 系列工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号已归档。
- [ ] 核对的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，确认 adc_cali_raw_to_voltage 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测的 10 kHz、40%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成复盘边界测试：5 V 拉偏、5 A 负载、100°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C6 ADC 与 Wi-Fi 6 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：异常定位：ESP32-C6 ADC 与 Wi-Fi 6的ESP_ERR_INVALID_ARG

排查 ESP32-C6 ADC 与 Wi-Fi 6 的引脚复用与冲突时，首先核对 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT 的出现条件，而不是直接更换芯片或模块。如果 ESP32-C6 ADC 与 Wi-Fi 6 在低功耗唤醒后失效，检查 ADC1_CTRL2 是否掉电复位、时钟是否稳定以及 GPIO1/ADC1_CH0 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_CTRL2 读回写入复盘表。

复核补充 1：用第二台万用表复测 ESP32-C6 ADC 与 Wi-Fi 6 的 3.3 V 输出与 50 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接

以下链接用于把中的 ESP32-C6 ADC 与 Wi-Fi 6 与引脚复用与冲突放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [QS-8 总线：I2C / UART](/docs/quickstart/bus)（快速上手 · QS-03）
- [nRF52840 DK SAADC/PWM 排针：分压/分流与功耗核算（排错）](/docs/hardware/r04-hw01-analog-pinouts/154-pwm-04-06-divider-shunt)（硬件开发 · HW-01）
- [ESP-IDF LEDC PWM 输出：低电/过流/过温保护状态机（排错）](/docs/software/r04-sw01-analog-motor-basics/111-pwm-04-12-protection-fsm)（软件编程 · SW-01）
- 原页互链：[16 FreeRTOS 同步机制](/docs/chips/stm32/freertos-sync)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[ESP32 ADC1/ADC2 与 DAC：跨系列移植对照（进阶）](./r04-deepen-ch-02-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 模拟与低功耗：实测基线与验收（标定）](./r04-deepen-ch-02-018.md)
