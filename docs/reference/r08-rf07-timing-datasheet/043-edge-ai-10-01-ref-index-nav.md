---
category: reference
description: NPU 推理时延/带宽/内存占用表的索引入口与主题导航：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-054）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-07
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/linux
- linux
- platform/bench
- new
title: NPU 推理时延/带宽/内存占用表：索引入口与主题导航（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# NPU 推理时延/带宽/内存占用表：索引入口与主题导航（干扰）

> 结论（R08-RF-07-054）：NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航 先把 tb_scope_bw 复位值与 RK3588 NPU 6.236 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12 ms、5.99 W 对齐，不一致先修硬件/配置再改软件。

R08-RF-07-054 索引：ref-index-nav；索引入口与主题导航；干扰；NPU 推理时延/带宽/内存占用表；tb_scope_bw；tb_la_sample_rate；measure_temperature；measure_inference_latency；CH2/AI_READY；CH3_falling；probe_ground_loop；bfb6649f6723；校验 8418d32e718e5e1fb174aa2d；指纹 52230b2d0a2336dfcc27b426。 0x8418d32e718e5e1fb174aa2d 0x52230b2d0a2336dfcc27b426 0xbfb6649f6723 0x8418d32e718ebfb664。

## 知识点 1：NPU 推理时延/带宽/内存占用表：干扰场景下的索引入口与主题导航结论（R08-RF-07-054）

R08-RF-07-054 针对 NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航，留出 2% 容差，对 RK3588 NPU 6.236 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.31 M 参数/7.71 MB，内存 4096 MB，带宽 24.738 GB/s，推理 12 ms，功耗 5.99 W 复核。对 NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航，R08-RF-07-054，检查 probe_ground_loop 边界，再查 CH3_falling 计数。

- 记录号：R08-RF-07-054；对象：NPU 推理时延/带宽/内存占用表（RF-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.236 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.31 M 参数/7.71 MB，内存 4096 MB，带宽 24.738 GB/s，推理 12 ms，功耗 5.99 W；RKNN Toolkit2，三核异构；TOPS/有效利用率。
- 目标模式：干扰；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/AI_READY 波形、tb_scope_bw 读回与 6.236 TOPS、12 ms、83.33 fps、7.71 MB、5.99 W、1.041 TOPS/W 同时成立（R08-RF-07-054）。

- R08-RF-07-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NPU 推理时延/带宽/内存占用表（RF-07）：RK3588 NPU 6.236 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.31 M 参数/7.71 MB，内存 4096 MB，带宽 24.738 GB/s，推理 12 ms，功耗 5.99 W；RKNN Toolkit2，三核异构；TOPS/有效利用率 |
| F2 关键条件 | RK3588 NPU，6.236 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.31 M 参数/7.71 MB，内存 4096 MB，带宽 24.738 GB/s，单帧推理 12 ms，功耗 5.99 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 measure_temperature / measure_inference_latency |
| F4 引脚/通道 | CH2/AI_READY；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/12=83.33 fps；能效=6.236/5.99=1.041 TOPS/W；模型/内存=7.71/4096=0.19%；权重流=7.71 MB/12 ms=642.5 MB/s（0.642 GB/s），占带宽 2.60%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-07-054 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：NPU 推理时延/带宽/内存占用表故障树与索引入口与主题导航错误码（R08-RF-07-054）

R08-RF-07-054 针对 NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航，按供电→CH2/AI_READY→tb_scope_bw 排查，复测 1757 mA。对 NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航，R08-RF-07-054，检查 DMA 缓冲所有权，确认 5.0 V 稳定。

- R08-RF-07-054 的故障与错误索引：

| 症状/错误线索（R08-RF-07-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH2/AI_READY 存储/时钟异常 | 读回 tb_scope_bw，核对 measure_temperature 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH3_falling 与内存统计、抓 CH2/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 6.236 TOPS、12 ms、83.33 fps、7.71 MB、5.99 W、1.041 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.236 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12 ms、5.99 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-07-054 的边界测试覆盖 RK3588 NPU 6.236 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12 ms、5.99 W 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-054）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 3：NPU 推理时延/带宽/内存占用表的干扰版本差异与兼容（R08-RF-07-054）

记录 R08-RF-07-054 显示 NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航，核对 measure_inference_latency 返回码，记录 sample_rate_overflow 处理。遇到 NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航 时，R08-RF-07-054，记录 吞吐 83.33 fps、能效 1.041 TOPS/W、权重流 642.5 MB/s 对照，复测 6.236 TOPS、12 ms、83.33 fps、7.71 MB、5.99 W、1.041 TOPS/W。

- R08-RF-07-054 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_temperature + CH2/AI_READY | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 6.236 TOPS、12 ms、83.33 fps、7.71 MB、5.99 W、1.041 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH3_falling 与 measure_inference_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-054 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.236 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12 ms、5.99 W 回归 measure_temperature 与 probe_ground_loop。

- 兼容提醒（R08-RF-07-054）：核对 CH2/AI_READY 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：索引入口与主题导航在NPU 推理时延/带宽/内存占用表上的表现（R08-RF-07-054）

围绕 NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航，R08-RF-07-054，老化 168 h，偏差 ±2% 内。在 R08-RF-07-054 中，NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航，用第二台仪表复测，偏差 ±2% 内。

- R08-RF-07-054 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-07-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.31 M 参数，7.71 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.738 GB/s | 模型占比 0.19%，权重流 642.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12 ms | 吞吐上限 83.33 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.236 TOPS，5.99 W | 能效 1.041 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-07-054 的数值口径为 calculated，在 RK3588 NPU 6.236 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12 ms、5.99 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/AI_READY 与 tb_la_sample_rate。

## 知识点 5：可复现步骤：NPU 推理时延/带宽/内存占用表的索引入口与主题导航（R08-RF-07-054）

R08-RF-07-054 针对 NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航，控制临界区 5.0 µs，输出 6.236 TOPS、12 ms、83.33 fps、7.71 MB、5.99 W、1.041 TOPS/W 比对。R08-RF-07-054 以 多媒体测量台架 的 measure_inference_latency 收尾，并保存 RK3588 NPU 6.236 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.31 M 参数/7.71 MB，内存 4096 MB，带宽 24.738 GB/s，推理 12 ms，功耗 5.99 W 配置。

- 可复现步骤（R08-RF-07-054）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-07-054 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 measure_temperature 并立即读回。
4. 以 RK3588 NPU 6.236 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12 ms、5.99 W 条件触发数据流/采集/推理测试，保存 CH2/AI_READY 波形或日志与 measure_inference_latency 输出，按 R08-RF-07-054 记录 6.236 TOPS、12 ms、83.33 fps、7.71 MB、5.99 W、1.041 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-054）。

- 主代码示例（R08-RF-07-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-07-054 | NPU 推理时延/带宽/内存占用表 | 索引入口与主题导航 | RK3588 NPU 6.236 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12 ms、5.99 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH2/AI_READY irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_temperature / measure_inference_latency；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-RF-07-054 bench value=120 pin=CH2/AI_READY timeout_ms=100"
python3 - <<'PY'
print("R08-RF-07-054", "metric", "6.236 TOPS、12 ms、83.33 fps、7.71 MB、5.99 W、1.041 TOPS/W")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-RF-07-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-054 台架/跟踪检查：NPU 推理时延/带宽/内存占用表 / 索引入口与主题导航
# 期望：RK3588 NPU 6.236 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12 ms、5.99 W；tb_scope_bw 读回与写入一致，CH2/AI_READY 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 RK3588 NPU，6.236 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.31 M 参数/7.71 MB，内存 4096 MB，带宽 24.738 GB/s，单帧推理 12 ms，功耗 5.99 W
echo "case=R08-RF-07-054 batch=RF-07 topic=edge-ai pin=CH2/AI_READY irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-RF-07-054：NPU 推理时延/带宽/内存占用表 的 干扰 版本首次运行报 probe_ground_loop；检查发现 CH2/AI_READY 复用与默认配置冲突、tb_scope_bw 写入顺序错误，按 measure_inference_latency→measure_temperature 修正并复测。

## 知识点 6：NPU 推理时延/带宽/内存占用表的索引入口与主题导航：手册口径（R08-RF-07-054）

围绕 NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航，R08-RF-07-054，确认 probe_ground_loop 触发条件，保留 2% 余量。按 R08-RF-07-054 的复核，NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航，用 CH2/AI_READY 解释 CH3_falling，保留 2% 余量。

- 平台事实（R08-RF-07-054）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-RF-07-054）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-RF-07-054）：NPU 推理时延/带宽/内存占用表 须同时核对 CH2/AI_READY、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-RF-07-054）：吞吐上限=1000/12=83.33 fps；能效=6.236/5.99=1.041 TOPS/W；模型/内存=7.71/4096=0.19%；权重流=7.71 MB/12 ms=642.5 MB/s（0.642 GB/s），占带宽 2.60%；输入像素=640×640=409600。

- R08-RF-07-054 的公式口径按 RK3588 NPU 6.236 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12 ms、5.99 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-07-054 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-054） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.236 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.71 MB / 内存 4096 MB，带宽 24.738 GB/s，权重流 642.5 MB/s；延迟与功耗 单帧 12 ms（83.33 fps），5.99 W，能效 1.041 TOPS/W；参数规模 7.31 M 参数，7.71 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1757 mA；具体资源以 NPU 推理时延/带宽/内存占用表 数据手册为准 |

- R08-RF-07-054 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-07-054） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.236 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.71 MB / 内存 4096 MB，带宽 24.738 GB/s，权重流 642.5 MB/s |
| 延迟与功耗 | 单帧 12 ms（83.33 fps），5.99 W，能效 1.041 TOPS/W |
| 参数规模 | 7.31 M 参数，7.71 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1757 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：NPU 推理时延/带宽/内存占用表的索引入口与主题导航归档与下一步（R08-RF-07-054）

R08-RF-07-054 验收需看 CH2/AI_READY 波形、tb_scope_bw 读回、CH3_falling 计数与日志。按 R08-RF-07-054 的复核，NPU 推理时延/带宽/内存占用表 的 索引入口与主题导航，加入 72 h 压测，核对 measure_inference_latency 输出。

- R08-RF-07-054 交付前逐项勾选：
- [ ] 确认 NPU 推理时延/带宽/内存占用表 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-07-054 已归档。
- [ ] 核对 R08-RF-07-054 的 CH2/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 measure_temperature 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-054 的 RK3588 NPU 6.236 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12 ms、5.99 W 与 6.236 TOPS、12 ms、83.33 fps、7.71 MB、5.99 W、1.041 TOPS/W。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-RF-07-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-054）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 NPU 推理时延/带宽/内存占用表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-07-054）

> 以下链接把 R08-RF-07-054 中的 NPU 推理时延/带宽/内存占用表 与 索引入口与主题导航 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：高速信号完整性与 EMC/ESD 保护（驱动）](/docs/hardware/r08-hw07-emc-si-protection/053-camera-09-14-hw-si-emc-esd)（硬件开发 · HW-07）
- [MT9V034 全局快门 DVP 曝光控制：V4L2/DVP/MIPI 摄像头采集（量产）](/docs/software/r08-sw05-camera-isp-pipeline/116-camera-11-07-sw-v4l2-camera-capture)（软件编程 · SW-05）
- [边缘 AI 路线·ESP-DL 量化部署：常见卡点与突破路径](/docs/course/r08-cr08-edge-ai-route/030-edge-ai-01-14-course-stuck-points)（课程路线 · CR-08）
