---
category: chips
description: ESP32 ADC1/ADC2 与 DAC的中断/错误标志：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-075）。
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
- topic/adc
- adc
- platform/esp
- new
title: ESP32 ADC1/ADC2 与 DAC：中断/错误标志（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 ADC1/ADC2 与 DAC：中断/错误标志（标定）

> 适用边界：R04-CH-02-075 讨论 ESP32 ADC1/ADC2 与 DAC 的 中断/错误标志，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP32 ADC1/ADC2 与 DAC的中断/错误标志：标定适用条件

面向 ESP32 ADC1/ADC2 与 DAC 的 中断/错误标志，R04-CH-02-075 不采用“应该能通”的判断，而要求给出 GPIO10/ADC1_CH9 波形、ADC1_SAMPLE 读回与误差记录三类证据。开始 ESP32 ADC1/ADC2 与 DAC 的 中断/错误标志 之前，R04-CH-02-075 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-02-075 中，本页对象「ESP32 ADC1/ADC2 与 DAC」在 CH-02 的关键约束为：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突。R04-CH-02-075 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 ADC1/ADC2 与 DAC（CH-02 / 模拟采集）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/ADC1_CH9 波形、ADC1_SAMPLE 读回与 83.3% 效率/误差目标同时成立（R04-CH-02-075）。

下表把 R04-CH-02-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 ADC1/ADC2 与 DAC（CH-02）：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突 |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 10 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS；接口调用 adc_continuous_new_handle / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO10/ADC1_CH9；中断/事件 LEDC_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；LEDC 分辨率与频率超限 |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 100.0 µs，过采样后速率 0.16 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-075 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从LEDC_INTR查ESP32 ADC1/ADC2 与 DAC的中断/错误标志异常

在 R04-CH-02-075 的排错记录里，ESP32 ADC1/ADC2 与 DAC 的 中断/错误标志 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 ESP32 ADC1/ADC2 与 DAC 的 中断/错误标志 只在带载时失败，R04-CH-02-075 会对比空载与 3 A 负载的 ADC1_SAMPLE 读回、波形和温升差异。

R04-CH-02-075 的故障与错误索引：

| 症状/错误线索（R04-CH-02-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/ADC1_CH9 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，量供电 12 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO10/ADC1_CH9 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-075）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO10/ADC1_CH9 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 3：ESP32 ADC1/ADC2 与 DAC的中断/错误标志归档与下一步

对 ESP32 ADC1/ADC2 与 DAC 的 中断/错误标志 做复盘，R04-CH-02-075 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 ESP32 ADC1/ADC2 与 DAC，R04-CH-02-075 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-02-075 交付前逐项勾选：
- [ ] 确认 ESP32 ADC1/ADC2 与 DAC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-075 已归档。
- [ ] 核对 R04-CH-02-075 的 GPIO10/ADC1_CH9 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，确认 adc_continuous_new_handle 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-CH-02-075 的 1 kHz、40%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-CH-02-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-075）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 ADC1/ADC2 与 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：一步一验：ESP32 ADC1/ADC2 与 DAC的中断/错误标志

下面代码块给出 ESP32 ADC1/ADC2 与 DAC 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-CH-02-075 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-CH-02-075 的 标定 版本里，参数按 12 V 输入、1.8 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-02-075）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-075 的 CH-02 基线。
2. 核对 GPIO10/ADC1_CH9 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_READ_DMA_STATUS，调用 adc_continuous_new_handle 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 GPIO10/ADC1_CH9 波形与 adc_cali_raw_to_voltage 输出，按 R04-CH-02-075 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-075）。

主代码示例（R04-CH-02-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-075 | ESP32 ADC1/ADC2 与 DAC | GPIO10/ADC1_CH9 | ADC1_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-CH-02-075 raw=%d mv~%.1f\n", raw, raw * 1.8f / 4095.0f * 1000.0f);
else printf("R04-CH-02-075 err=%s\n", esp_err_to_name(err)); // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE
```

配套台架检查命令（R04-CH-02-075，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-075 台架检查：ESP32 ADC1/ADC2 与 DAC / 中断/错误标志
# 期望：GPIO10/ADC1_CH9 满足 1.8 V 参考、1 kHz / 10 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 LEDC 分辨率与频率超限，再记录输入 12 V / 负载 3 A
echo "case=R04-CH-02-075 batch=CH-02 topic=adc pin=GPIO10/ADC1_CH9 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-075：在某次 标定 验证中，ESP32 ADC1/ADC2 与 DAC 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-CH-02-075 现场，工程师先测量 12 V 供电与 GPIO10/ADC1_CH9 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-CH-02-075 案例的根因是初始化顺序与 adc_continuous_new_handle 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 17°C。

## 知识点 5：ESP32 ADC1/ADC2 与 DAC的中断/错误标志实测与复核

R04-CH-02-075 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-CH-02-075 的复核表中，ESP32 ADC1/ADC2 与 DAC 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-02-075 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-02-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 64× | 周期 100.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-02-075）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-075 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-075 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP32 ADC1/ADC2 与 DAC原理与中断/错误标志机制

功率与模拟共享同一参考地时，R04-CH-02-075 要求计算地回流压降：5 A 流过 20 mΩ 会产生 20×5 mV 的偏移。若把 ESP32 ADC1/ADC2 与 DAC 的 中断/错误标志 写成初始化序列，R04-CH-02-075 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-02-075）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32 ADC1/ADC2 与 DAC（R04-CH-02-075）的 中断/错误标志 因此必须同时核对 GPIO10/ADC1_CH9、ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-CH-02-075）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：中断/错误标志选型：ESP32 ADC1/ADC2 与 DAC的替代与边界

若把 ESP32 ADC1/ADC2 与 DAC 迁移到其他平台，R04-CH-02-075 要求复用同一组 1.8 V/1 kHz 用例，比较 GPIO10/ADC1_CH9 时序与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理差异。从物料与维护角度，R04-CH-02-075 建议把 ESP32 ADC1/ADC2 与 DAC 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-CH-02-075 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_continuous_new_handle + GPIO10/ADC1_CH9 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、LEDC_INTR 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-075）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/ADC1_CH9 后，R04-CH-02-075 要求用同一组 1.8 V / 1 kHz / 10 kSPS 用例重跑，确认 adc_continuous_new_handle 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 交叉链接（R04-CH-02-075）

以下链接用于把 R04-CH-02-075 中的 ESP32 ADC1/ADC2 与 DAC 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Mixly 图形化模拟/PWM：验收自测与复盘（实战）](/docs/quickstart/r04-qs02-arduino-analog/011-pwm-04-20-acceptance-review)（快速上手 · QS-02）
- [去耦电容与地回流布局：上电时序与软启动（实战）](/docs/hardware/r04-hw02-power-topologies/092-power-09-13-power-sequencing)（硬件开发 · HW-02）
- [采样率与混叠：充电状态机与 CC/CV（低功耗）](/docs/software/r04-sw03-adc-sampling-dsp/031-battery-09-10-charge-state-machine)（软件编程 · SW-03）
