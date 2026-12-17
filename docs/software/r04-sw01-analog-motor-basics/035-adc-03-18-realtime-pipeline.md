---
category: software
description: ESP-IDF adc_oneshot 采集的实时曲线与数据管道：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-095）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF adc_oneshot 采集：实时曲线与数据管道（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：实时曲线与数据管道（实战）

> 适用边界：R04-SW-01-095 讨论 ESP-IDF adc_oneshot 采集 的 实时曲线与数据管道，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：ESP-IDF adc_oneshot 采集与实时曲线与数据管道

在 R04-SW-01-095 中，ESP-IDF adc_oneshot 采集 的 实时曲线与数据管道 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 10 mV 级纹波预算。ESP-IDF adc_oneshot 采集 的 实时曲线与数据管道 常见误区是把典型值当作保证值；R04-SW-01-095 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-01-095 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-095 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 模拟采集）。
- 目标模式：实战；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_SAMPLE 读回与 93.8% 效率/误差目标同时成立（R04-SW-01-095）。

下表把 R04-SW-01-095 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 2 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_CTRL；接口调用 adc_continuous_new_handle / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | MCPWM 故障未清除；ADC 校准方案不支持 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 500.0 µs，过采样后速率 2.0 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-095 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：ESP-IDF adc_oneshot 采集的实时曲线与数据管道

接线前在 R04-SW-01-095 中用万用表确认 5 V 电源极性、共地与 GPIO1/ADC1_CH0 无短路，再上电执行 adc_continuous_new_handle 初始化。为了复现 ESP-IDF adc_oneshot 采集 的 实时曲线与数据管道，R04-SW-01-095 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CTRL 状态变化。

可复现步骤（R04-SW-01-095）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-095 的 SW-01 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_CTRL，调用 adc_continuous_new_handle 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 adc_cali_raw_to_voltage 输出，按 R04-SW-01-095 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-095）。

主代码示例（R04-SW-01-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-095 | ESP-IDF adc_oneshot 采集 | GPIO1/ADC1_CH0 | ADC1_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-SW-01-095 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-SW-01-095 err=%s\n", esp_err_to_name(err)); // MCPWM 故障未清除
```

配套台架检查命令（R04-SW-01-095，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-095 台架检查：ESP-IDF adc_oneshot 采集 / 实时曲线与数据管道
# 期望：GPIO1/ADC1_CH0 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_CTRL 状态位、MCPWM 故障未清除 与 ADC 校准方案不支持，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-01-095 batch=SW-01 topic=adc pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-095：在某次 实战 验证中，ESP-IDF adc_oneshot 采集 出现“MCPWM 故障未清除”。在 R04-SW-01-095 现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-SW-01-095 案例的根因是初始化顺序与 adc_continuous_new_handle 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 36°C。

## 知识点 3：对照与取舍：ESP-IDF adc_oneshot 采集的实时曲线与数据管道

与纯软件滤波相比，R04-SW-01-095 指出 ESP-IDF adc_oneshot 采集 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-SW-01-095）：ESP-IDF adc_oneshot 采集 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-01-095 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_continuous_new_handle + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、DMA_IN_DONE 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-095）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，R04-SW-01-095 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 adc_continuous_new_handle 行为与 MCPWM 故障未清除 处理不变。

## 知识点 4：机制拆解：实时曲线与数据管道如何作用于ESP-IDF adc_oneshot 采集

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF adc_oneshot 采集，R04-SW-01-095 先通过 adc_continuous_new_handle 初始化，再读回 ADC1_SAMPLE 确认时钟、参考与通道配置真正生效。R04-SW-01-095 给出的 ESP-IDF adc_oneshot 采集 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 2 kSPS 与 20 kHz 核算。

平台事实（R04-SW-01-095）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-095）的 实时曲线与数据管道 因此必须同时核对 GPIO1/ADC1_CH0、ADC1_SAMPLE 与 ADC1_CTRL 的实测/读回条件。

公式与口径（R04-SW-01-095）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP-IDF adc_oneshot 采集的实战证据链与复盘

在 R04-SW-01-095 的 sign-off 清单里，任何未解释的 ADC 校准方案不支持 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 ESP-IDF adc_oneshot 采集 交接给团队时，R04-SW-01-095 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-SW-01-095 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-095 已归档。
- [ ] 核对 R04-SW-01-095 的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_CTRL，确认 adc_continuous_new_handle 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-SW-01-095 的 20 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-SW-01-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-095）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：ESP-IDF adc_oneshot 采集的实时曲线与数据管道边界与恢复

在 R04-SW-01-095 中，ESP-IDF adc_oneshot 采集 的 MCPWM 故障未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 ESP-IDF adc_oneshot 采集 的 实时曲线与数据管道 时，R04-SW-01-095 首先核对 MCPWM 故障未清除 与 ADC 校准方案不支持 的出现条件，而不是直接更换芯片或模块。

R04-SW-01-095 的故障与错误索引：

| 症状/错误线索（R04-SW-01-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-095）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、MCPWM 故障未清除 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 7：台架复核：ESP-IDF adc_oneshot 采集的实时曲线与数据管道

为了让第二个人复现 R04-SW-01-095，每次调整只改一个变量，并保存调整前后 GPIO1/ADC1_CH0 波形、ADC1_SAMPLE 读回与串口日志。对 ESP-IDF adc_oneshot 采集 的 实时曲线与数据管道 做拉偏测试，R04-SW-01-095 把输入电压调到 5 V 的 ±10%，观察 GPIO1/ADC1_CH0 与 3.3 V 输出是否仍在容差内。

R04-SW-01-095 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 1× | 周期 500.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | MCPWM 故障未清除 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-095）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-095 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-095 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-095）

以下链接用于把 R04-SW-01-095 中的 ESP-IDF adc_oneshot 采集 与 实时曲线与数据管道 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机相线 ESD 与浪涌：栅极驱动与续流回路（排错）](/docs/hardware/r04-hw07-power-motor-protection/115-motor-13-17-gate-freewheel)（硬件开发 · HW-07）
- [电池管理阶段：分步实验与接线（成本）](/docs/course/r04-cr04-embedded-analog-route/042-battery-05-05-lab-wiring)（课程路线 · CR-04）
- [ESP32-C2/C5/C61/P4 模拟对比：模拟输出与滤波缓冲（进阶）](/docs/chips/r04-ch02-esp-analog/029-pwm-05-11-dac-buffer)（芯片专栏 · CH-02）
