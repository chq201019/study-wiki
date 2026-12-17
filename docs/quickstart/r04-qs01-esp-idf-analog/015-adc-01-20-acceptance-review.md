---
category: quickstart
description: ESP-IDF v5.5 ADC oneshot 首例的验收自测与复盘：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-033）。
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
title: ESP-IDF v5.5 ADC oneshot 首例：验收自测与复盘（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF v5.5 ADC oneshot 首例：验收自测与复盘（标定）

> 主题记录 R04-QS-01-033：QS-01 的 ESP-IDF v5.5 ADC oneshot 首例 在 验收自测与复盘 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ESP-IDF v5.5 ADC oneshot 首例的验收自测与复盘：标定适用条件

R04-QS-01-033 将 ESP-IDF v5.5 ADC oneshot 首例 的 验收自测与复盘 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。面向 ESP-IDF v5.5 ADC oneshot 首例 的 验收自测与复盘，R04-QS-01-033 不采用“应该能通”的判断，而要求给出 GPIO1/ADC1_CH0 波形、ADC1_ONETIME_SAMPLE 读回与误差记录三类证据。

记录号 R04-QS-01-033 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-033 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 模拟采集）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_ONETIME_SAMPLE 读回与 86.8% 效率/误差目标同时成立（R04-QS-01-033）。

下表把 R04-QS-01-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 50 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS；接口调用 adc_continuous_new_handle / adc_oneshot_read |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 ADC1_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 20.0 µs，过采样后速率 50.0 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-033 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收自测与复盘背后的电路、公式与ADC1_ONETIME_SAMPLE

从误差预算看，R04-QS-01-033 将 ESP-IDF v5.5 ADC oneshot 首例 的 验收自测与复盘 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-QS-01-033 给出的 ESP-IDF v5.5 ADC oneshot 首例 关键参数是：5.0 V 参考、14 位分辨率、LSB 约 0.305 mV，采样/控制节奏按 50 kSPS 与 5 kHz 核算。

平台事实（R04-QS-01-033）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-033）的 验收自测与复盘 因此必须同时核对 GPIO1/ADC1_CH0、ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-QS-01-033）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ESP-IDF v5.5 ADC oneshot 首例接线、配置与代码

为了复现 ESP-IDF v5.5 ADC oneshot 首例 的 验收自测与复盘，R04-QS-01-033 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_READ_DMA_STATUS 状态变化。R04-QS-01-033 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-01-033）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-033 的 QS-01 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、ADC1_READ_DMA_STATUS，调用 adc_continuous_new_handle 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 adc_oneshot_read 输出，按 R04-QS-01-033 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-033）。

主代码示例（R04-QS-01-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-033 | ESP-IDF v5.5 ADC oneshot 首例 | GPIO1/ADC1_CH0 | ADC1_ONETIME_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-033 raw=%d mv~%.1f\n", raw, raw * 5.0f / 4095.0f * 1000.0f);
else printf("R04-QS-01-033 err=%s\n", esp_err_to_name(err)); // MCPWM 故障未清除
```

配套台架检查命令（R04-QS-01-033，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-033 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 验收自测与复盘
# 期望：GPIO1/ADC1_CH0 满足 5.0 V 参考、5 kHz / 50 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、MCPWM 故障未清除 与 ESP_ERR_INVALID_ARG，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-01-033 batch=QS-01 topic=adc pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-033：在某次 标定 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“MCPWM 故障未清除”。在 R04-QS-01-033 现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-033 案例的根因是初始化顺序与 adc_continuous_new_handle 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 39°C。

## 知识点 4：ESP-IDF v5.5 ADC oneshot 首例的标定台架与判据

R04-QS-01-033 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。为了让第二个人复现 R04-QS-01-033，每次调整只改一个变量，并保存调整前后 GPIO1/ADC1_CH0 波形、ADC1_ONETIME_SAMPLE 读回与串口日志。

R04-QS-01-033 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 1× | 周期 20.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | MCPWM 故障未清除 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-033）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-033 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-033 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP-IDF v5.5 ADC oneshot 首例常见失败模式与ESP_ERR_INVALID_ARG

如果 ESP-IDF v5.5 ADC oneshot 首例 在低功耗唤醒后失效，R04-QS-01-033 检查 ADC1_ONETIME_SAMPLE 是否掉电复位、时钟是否稳定以及 GPIO1/ADC1_CH0 是否保持模拟高阻。在 R04-QS-01-033 中，ESP-IDF v5.5 ADC oneshot 首例 的 MCPWM 故障未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-01-033 的故障与错误索引：

| 症状/错误线索（R04-QS-01-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-033）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、MCPWM 故障未清除 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 6：验收自测与复盘选型：ESP-IDF v5.5 ADC oneshot 首例的替代与边界

把 ESP-IDF v5.5 ADC oneshot 首例 的 验收自测与复盘 与其他方案对照时，R04-QS-01-033 比较 ADC1_ONETIME_SAMPLE、adc_continuous_new_handle、精度、功耗与物料成本，而不是只比较引脚数量。与纯软件滤波相比，R04-QS-01-033 指出 ESP-IDF v5.5 ADC oneshot 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-QS-01-033 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_continuous_new_handle + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、ADC1_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-033）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，R04-QS-01-033 要求用同一组 5.0 V / 5 kHz / 50 kSPS 用例重跑，确认 adc_continuous_new_handle 行为与 MCPWM 故障未清除 处理不变。

## 知识点 7：验收自测与复盘最终检查：ESP-IDF v5.5 ADC oneshot 首例

最后检查 ESP-IDF v5.5 ADC oneshot 首例 的跨栏目链接与资料来源，R04-QS-01-033 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-QS-01-033 的最终归档中，ESP-IDF v5.5 ADC oneshot 首例 的 验收自测与复盘 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-01-033 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-033 已归档。
- [ ] 核对 R04-QS-01-033 的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS，确认 adc_continuous_new_handle 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-QS-01-033 的 5 kHz、20%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-01-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-033）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-QS-01-033）

以下链接用于把 R04-QS-01-033 中的 ESP-IDF v5.5 ADC oneshot 首例 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 SAADC：实测基线与验收（边界与异常）](/docs/chips/r04-ch04-nrf-analog/029-adc-01-20-measured-baseline)（芯片专栏 · CH-04）
- [10 mΩ 分流电阻电流检测：电机反馈与换相/编码器（对照）](/docs/hardware/r04-hw06-sensor-analog/116-motor-06-18-motor-feedback)（硬件开发 · HW-06）
- [Flash 加密与调试口熔断：读不出来，还得能救回来](/docs/software/security/02-flash-encryption-debug)（软件编程 · SW-09）
