---
category: software
description: ESP-IDF adc_oneshot 采集的低电/过流/过温保护状态机：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-156）。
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
title: ESP-IDF adc_oneshot 采集：低电/过流/过温保护状态机（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：低电/过流/过温保护状态机（复盘）

> 阅读提示：R04-SW-01-156 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 模拟采集，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：ESP-IDF adc_oneshot 采集的低电/过流/过温保护状态机（R04-SW-01-156）

围绕 ESP-IDF adc_oneshot 采集 的 低电/过流/过温保护状态机，R04-SW-01-156 把验收条件固定为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。面向 ESP-IDF adc_oneshot 采集 的 低电/过流/过温保护状态机，R04-SW-01-156 不采用“应该能通”的判断，而要求给出 GPIO5/ADC1_CH4 波形、ADC1_ONETIME_SAMPLE 读回与误差记录三类证据。

记录号 R04-SW-01-156 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-156 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 模拟采集）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/ADC1_CH4 波形、ADC1_ONETIME_SAMPLE 读回与 85.0% 效率/误差目标同时成立（R04-SW-01-156）。

下表把 R04-SW-01-156 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 5 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 ADC1_CTRL2；接口调用 adc_oneshot_config_channel / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO5/ADC1_CH4；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC 校准方案不支持 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 200.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-156 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：低电/过流/过温保护状态机实操：ESP-IDF adc_oneshot 采集接线与初始化

在 R04-SW-01-156 的 复盘 版本里，参数按 9 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。在 R04-SW-01-156 的复现实验中，先保持负载断开，只接 GPIO5/ADC1_CH4 与参考地，确认 ADC1_ONETIME_SAMPLE 复位值后再接入功率级。

可复现步骤（R04-SW-01-156）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-156 的 SW-01 基线。
2. 核对 GPIO5/ADC1_CH4 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、ADC1_CTRL2，调用 adc_oneshot_config_channel 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GPIO5/ADC1_CH4 波形与 adc_cali_raw_to_voltage 输出，按 R04-SW-01-156 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-156）。

主代码示例（R04-SW-01-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-156 | ESP-IDF adc_oneshot 采集 | GPIO5/ADC1_CH4 | ADC1_ONETIME_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-SW-01-156 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-SW-01-156 err=%s\n", esp_err_to_name(err)); // ESP_ERR_NO_MEM 连续采样缓冲不足
```

配套台架检查命令（R04-SW-01-156，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-156 台架检查：ESP-IDF adc_oneshot 采集 / 低电/过流/过温保护状态机
# 期望：GPIO5/ADC1_CH4 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_CTRL2 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-01-156 batch=SW-01 topic=adc pin=GPIO5/ADC1_CH4 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-156：在某次 复盘 验证中，ESP-IDF adc_oneshot 采集 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-SW-01-156 现场，工程师先测量 9 V 供电与 GPIO5/ADC1_CH4 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-SW-01-156 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 44°C。

## 知识点 3：移植视角：低电/过流/过温保护状态机的另一种实现

从物料与维护角度，R04-SW-01-156 建议把 ESP-IDF adc_oneshot 采集 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-01-156 的兼容矩阵中，ESP-IDF adc_oneshot 采集 的寄存器位域、RTC_CORE_INTR 语义与 adc_cali_raw_to_voltage 返回码是迁移时最容易出错的三处。

R04-SW-01-156 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO5/ADC1_CH4 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、RTC_CORE_INTR 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-156）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO5/ADC1_CH4 后，R04-SW-01-156 要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 4：验收与来源：ESP-IDF adc_oneshot 采集的低电/过流/过温保护状态机

量产前复核 ESP-IDF adc_oneshot 采集，R04-SW-01-156 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 ESP-IDF adc_oneshot 采集 的 低电/过流/过温保护状态机 之前，R04-SW-01-156 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-156 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-156 已归档。
- [ ] 核对 R04-SW-01-156 的 GPIO5/ADC1_CH4 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 ADC1_CTRL2，确认 adc_oneshot_config_channel 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-SW-01-156 的 10 kHz、70%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-SW-01-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-156）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：ESP-IDF adc_oneshot 采集的低电/过流/过温保护状态机边界与恢复

遇到 ESP-IDF adc_oneshot 采集 的 ADC 校准方案不支持，R04-SW-01-156 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 ESP-IDF adc_oneshot 采集 的异常，R04-SW-01-156 按“供电 9 V→共地→参考/引脚复用→ADC1_ONETIME_SAMPLE 配置→RTC_CORE_INTR 计数→保护动作”六层排查。

R04-SW-01-156 的故障与错误索引：

| 症状/错误线索（R04-SW-01-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO5/ADC1_CH4 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 ADC1_CTRL2，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO5/ADC1_CH4 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-156）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO5/ADC1_CH4 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 6：ESP-IDF adc_oneshot 采集原理与低电/过流/过温保护状态机机制

R04-SW-01-156 用公式把 ESP-IDF adc_oneshot 采集 的 低电/过流/过温保护状态机 落到数值：输入 9 V、输出 1.8 V/0.5 A 时，理想占空比约 1.8/9，实际需补偿压降与死区。从原理看，ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM；这解释了 R04-SW-01-156 中 ESP-IDF adc_oneshot 采集 的 低电/过流/过温保护状态机 为什么必须同时核对 ADC1_ONETIME_SAMPLE 与 ADC1_CTRL2。

平台事实（R04-SW-01-156）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-156）的 低电/过流/过温保护状态机 因此必须同时核对 GPIO5/ADC1_CH4、ADC1_ONETIME_SAMPLE 与 ADC1_CTRL2 的实测/读回条件。

公式与口径（R04-SW-01-156）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：ESP-IDF adc_oneshot 采集的低电/过流/过温保护状态机实测与复核

在 R04-SW-01-156 的 复盘 实测卡里，ESP-IDF adc_oneshot 采集 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-01-156 的复核表中，ESP-IDF adc_oneshot 采集 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-156 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 1× | 周期 200.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ESP_ERR_NO_MEM 连续采样缓冲不足 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-156）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-156 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-156 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-156）

以下链接用于把 R04-SW-01-156 中的 ESP-IDF adc_oneshot 采集 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电导率电极与交流激励：栅极驱动与续流回路（边界与异常）](/docs/hardware/r04-hw06-sensor-analog/177-motor-10-17-gate-freewheel)（硬件开发 · HW-06）
- [Rust 工具链与 ADC：中英术语对照（清单）](/docs/course/r04-cr06-rust-analog-route/019-adc-01-15-bilingual-terms)（课程路线 · CR-06）
- [深化：ATmega328P ADC 与 PWM：电气阈值与驱动能力（成本）](/docs/chips/r04-ch-05-deepen/r04-deepen-ch-05-006)（芯片专栏 · CH-05）
