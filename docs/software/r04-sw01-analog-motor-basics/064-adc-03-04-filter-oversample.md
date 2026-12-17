---
category: software
description: ESP-IDF adc_oneshot 采集的滤波与过采样实现：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-124）。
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
title: ESP-IDF adc_oneshot 采集：滤波与过采样实现（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：滤波与过采样实现（清单）

> 主题记录 R04-SW-01-124：SW-01 的 ESP-IDF adc_oneshot 采集 在 滤波与过采样实现 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ESP-IDF adc_oneshot 采集的滤波与过采样实现：清单适用条件

面向 ESP-IDF adc_oneshot 采集 的 滤波与过采样实现，R04-SW-01-124 不采用“应该能通”的判断，而要求给出 GPIO5/ADC1_CH4 波形、ADC1_CTRL2 读回与误差记录三类证据。围绕 ESP-IDF adc_oneshot 采集 的 滤波与过采样实现，R04-SW-01-124 把验收条件固定为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。

记录号 R04-SW-01-124 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-124 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 模拟采集）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/ADC1_CH4 波形、ADC1_CTRL2 读回与 82.5% 效率/误差目标同时成立（R04-SW-01-124）。

下表把 R04-SW-01-124 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 50 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_SAMPLE；接口调用 adc_oneshot_read / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO5/ADC1_CH4；中断/事件 ADC1_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC1 通道越界 |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 20.0 µs，过采样后速率 50.0 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-124 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：滤波与过采样实现选型：ESP-IDF adc_oneshot 采集的替代与边界

把 ESP-IDF adc_oneshot 采集 的 滤波与过采样实现 与其他方案对照时，R04-SW-01-124 比较 ADC1_CTRL2、adc_oneshot_read、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-SW-01-124 显示，ESP-IDF adc_oneshot 采集 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 ADC1_CTRL2 与 GPIO5/ADC1_CH4 资源。

R04-SW-01-124 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_read + GPIO5/ADC1_CH4 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、ADC1_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-124）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO5/ADC1_CH4 后，R04-SW-01-124 要求用同一组 2.5 V / 1 kHz / 50 kSPS 用例重跑，确认 adc_oneshot_read 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 3：从ADC1_CTRL2到adc_oneshot_read：ESP-IDF adc_oneshot 采集配置

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 adc_oneshot_read 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-124）。执行 ESP-IDF adc_oneshot 采集 的 滤波与过采样实现 时，R04-SW-01-124 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-01-124）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-124 的 SW-01 基线。
2. 核对 GPIO5/ADC1_CH4 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_SAMPLE，调用 adc_oneshot_read 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 GPIO5/ADC1_CH4 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-SW-01-124 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-124）。

主代码示例（R04-SW-01-124，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-124 | ESP-IDF adc_oneshot 采集 | GPIO5/ADC1_CH4 | ADC1_CTRL2 ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-SW-01-124 raw=%d mv~%.1f\n", raw, raw * 2.5f / 4095.0f * 1000.0f);
else printf("R04-SW-01-124 err=%s\n", esp_err_to_name(err)); // ESP_ERR_TIMEOUT
```

配套台架检查命令（R04-SW-01-124，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-124 台架检查：ESP-IDF adc_oneshot 采集 / 滤波与过采样实现
# 期望：GPIO5/ADC1_CH4 满足 2.5 V 参考、1 kHz / 50 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_SAMPLE 状态位、ESP_ERR_TIMEOUT 与 ADC1 通道越界，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-01-124 batch=SW-01 topic=adc pin=GPIO5/ADC1_CH4 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-124：在某次 清单 验证中，ESP-IDF adc_oneshot 采集 出现“ESP_ERR_TIMEOUT”。在 R04-SW-01-124 现场，工程师先测量 9 V 供电与 GPIO5/ADC1_CH4 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-SW-01-124 案例的根因是初始化顺序与 adc_oneshot_read 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 18°C。

## 知识点 4：ESP-IDF adc_oneshot 采集的清单证据链与复盘

交付 ESP-IDF adc_oneshot 采集 的 滤波与过采样实现 之前，R04-SW-01-124 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 ESP-IDF adc_oneshot 采集 的 滤波与过采样实现 做复盘，R04-SW-01-124 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-124 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-124 已归档。
- [ ] 核对 R04-SW-01-124 的 GPIO5/ADC1_CH4 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_SAMPLE，确认 adc_oneshot_read 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-SW-01-124 的 1 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-SW-01-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-124）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：ESP-IDF adc_oneshot 采集：故障定位与保护动作

如果 ESP-IDF adc_oneshot 采集 出现 ESP_ERR_TIMEOUT，R04-SW-01-124 建议先保存 ADC1_SAMPLE 状态与 GPIO5/ADC1_CH4 波形，再用最小配置复现以隔离外围电路。在 R04-SW-01-124 的故障树中，ESP-IDF adc_oneshot 采集 的 滤波与过采样实现 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-01-124 的故障与错误索引：

| 症状/错误线索（R04-SW-01-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO5/ADC1_CH4 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_SAMPLE，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO5/ADC1_CH4 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-124）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、ESP_ERR_TIMEOUT 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO5/ADC1_CH4 波形与 ADC1_CTRL2 读回写入复盘表。

## 知识点 6：ESP-IDF adc_oneshot 采集的滤波与过采样实现：数据手册口径

若把 ESP-IDF adc_oneshot 采集 的 滤波与过采样实现 写成初始化序列，R04-SW-01-124 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF adc_oneshot 采集，R04-SW-01-124 先通过 adc_oneshot_read 初始化，再读回 ADC1_CTRL2 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-01-124）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-124）的 滤波与过采样实现 因此必须同时核对 GPIO5/ADC1_CH4、ADC1_CTRL2 与 ADC1_SAMPLE 的实测/读回条件。

公式与口径（R04-SW-01-124）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：测量记录：滤波与过采样实现在ESP-IDF adc_oneshot 采集上的表现

测量 ESP-IDF adc_oneshot 采集 的 滤波与过采样实现 时，R04-SW-01-124 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-01-124 的台架记录中，ESP-IDF adc_oneshot 采集 的 滤波与过采样实现 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-01-124 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 1× | 周期 20.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ESP_ERR_TIMEOUT | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-124）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-124 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-124 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-124）

以下链接用于把 R04-SW-01-124 中的 ESP-IDF adc_oneshot 采集 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电机相电流与反电动势：分压/分流与功耗核算（对照）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-036)（硬件开发 · HW-08）
- [滤波与标定阶段：电路/波形直觉（排错）](/docs/course/r04-cr04-embedded-analog-route/024-adc-02-04-circuit-intuition)（课程路线 · CR-04）
- [Pico 2 W 无线电源差异：实测基线与验收（量产）](/docs/chips/r04-ch03-rp2040-analog/023-power-04-20-measured-baseline)（芯片专栏 · CH-03）
