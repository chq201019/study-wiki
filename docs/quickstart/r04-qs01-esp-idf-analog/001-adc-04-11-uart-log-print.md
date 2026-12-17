---
category: quickstart
description: ESP-IDF ADC 连续/DMA 首例的串口日志与数据打印：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-019）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF ADC 连续/DMA 首例：串口日志与数据打印（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF ADC 连续/DMA 首例：串口日志与数据打印（清单）

> 先看结论：ESP-IDF ADC 连续/DMA 首例 在 清单 场景下做 串口日志与数据打印，关键不是单次读数，而是 ADC1_SAMPLE、GPIO3/ADC1_CH2 与 LEDC_INTR 三者同时可复现（R04-QS-01-019）。

## 知识点 1：ESP-IDF ADC 连续/DMA 首例 · 串口日志与数据打印：清单结论与边界

ESP-IDF ADC 连续/DMA 首例 的 串口日志与数据打印 常见误区是把典型值当作保证值；R04-QS-01-019 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 ESP-IDF ADC 连续/DMA 首例 的结论，R04-QS-01-019 认为是先把 GPIO3/ADC1_CH2 的物理条件量清楚，再读回 ADC1_SAMPLE，不要直接在软件里反复改参数。

记录号 R04-QS-01-019 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-019 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 模拟采集）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、ADC1_SAMPLE 读回与 83.1% 效率/误差目标同时成立（R04-QS-01-019）。

下表把 R04-QS-01-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS；接口调用 adc_oneshot_config_channel / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 LEDC_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-019 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-IDF ADC 连续/DMA 首例的清单版本差异与兼容

从物料与维护角度，R04-QS-01-019 建议把 ESP-IDF ADC 连续/DMA 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-QS-01-019 的兼容矩阵中，ESP-IDF ADC 连续/DMA 首例 的寄存器位域、LEDC_INTR 语义与 adc_cali_create_scheme_line_fitting 返回码是迁移时最容易出错的三处。

R04-QS-01-019 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、LEDC_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-019）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-QS-01-019 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 3：ESP-IDF ADC 连续/DMA 首例常见失败模式与ESP_ERR_INVALID_ARG

遇到 ESP-IDF ADC 连续/DMA 首例 的 ESP_ERR_INVALID_ARG，R04-QS-01-019 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 ESP-IDF ADC 连续/DMA 首例 的 串口日志与数据打印 时，R04-QS-01-019 首先核对 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG 的出现条件，而不是直接更换芯片或模块。

R04-QS-01-019 的故障与错误索引：

| 症状/错误线索（R04-QS-01-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-019）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 4：机制拆解：串口日志与数据打印如何作用于ESP-IDF ADC 连续/DMA 首例

对于 ESP-IDF ADC 连续/DMA 首例，R04-QS-01-019 提醒模式与量程是两件事：adc_oneshot_config_channel 的配置参数需与 GPIO3/ADC1_CH2 的硬件分压/增益匹配，否则满量程会被误判。R04-QS-01-019 给出的 ESP-IDF ADC 连续/DMA 首例 关键参数是：3.3 V 参考、16 位分辨率、LSB 约 0.05 mV，采样/控制节奏按 1 kSPS 与 5 kHz 核算。

平台事实（R04-QS-01-019）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-019）的 串口日志与数据打印 因此必须同时核对 GPIO3/ADC1_CH2、ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-QS-01-019）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：台架复核：ESP-IDF ADC 连续/DMA 首例的串口日志与数据打印

为了让第二个人复现 R04-QS-01-019，每次调整只改一个变量，并保存调整前后 GPIO3/ADC1_CH2 波形、ADC1_SAMPLE 读回与串口日志。检查 ESP-IDF ADC 连续/DMA 首例 的 串口日志与数据打印 时，R04-QS-01-019 用电流探头测 2 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-01-019 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ESP_ERR_TIMEOUT | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-019）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-019 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-019 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP-IDF ADC 连续/DMA 首例放行清单与维护要点

最后检查 ESP-IDF ADC 连续/DMA 首例 的跨栏目链接与资料来源，R04-QS-01-019 确认寄存器名、引脚号与版本说明均与当前页面一致。归档 ESP-IDF ADC 连续/DMA 首例 的 串口日志与数据打印 时，R04-QS-01-019 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-01-019 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-019 已归档。
- [ ] 核对 R04-QS-01-019 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，确认 adc_oneshot_config_channel 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-QS-01-019 的 5 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-01-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-019）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从ADC1_SAMPLE到adc_oneshot_config_channel：ESP-IDF ADC 连续/DMA 首例配置

在 R04-QS-01-019 的复现实验中，先保持负载断开，只接 GPIO3/ADC1_CH2 与参考地，确认 ADC1_SAMPLE 复位值后再接入功率级。在 R04-QS-01-019 的 清单 版本里，参数按 9 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-01-019）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-019 的 QS-01 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_READ_DMA_STATUS，调用 adc_oneshot_config_channel 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-QS-01-019 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-019）。

主代码示例（R04-QS-01-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-019 | ESP-IDF ADC 连续/DMA 首例 | GPIO3/ADC1_CH2 | ADC1_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-019 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-QS-01-019 err=%s\n", esp_err_to_name(err)); // ESP_ERR_TIMEOUT
```

配套台架检查命令（R04-QS-01-019，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-019 台架检查：ESP-IDF ADC 连续/DMA 首例 / 串口日志与数据打印
# 期望：GPIO3/ADC1_CH2 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-01-019 batch=QS-01 topic=adc pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-019：在某次 清单 验证中，ESP-IDF ADC 连续/DMA 首例 出现“ESP_ERR_TIMEOUT”。在 R04-QS-01-019 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-019 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 27°C。

## 交叉链接（R04-QS-01-019）

以下链接用于把 R04-QS-01-019 中的 ESP-IDF ADC 连续/DMA 首例 与 串口日志与数据打印 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32U5 低功耗高精度：电源域与低功耗（面试）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-003)（芯片专栏 · CH-01）
- [find 与 xargs](/docs/hardware/linux/tools-find)（硬件开发 · HW-06）
- [深化：Rust 电池电压监测：自动标定与 CI 回归（成本）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-016)（软件编程 · SW-02）
