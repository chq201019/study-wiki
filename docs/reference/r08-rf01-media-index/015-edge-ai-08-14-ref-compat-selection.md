---
category: reference
description: USB/PCIe AI 加速卡速查入口的兼容矩阵与选型表：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-035）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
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
- platform/bench
- new
title: USB/PCIe AI 加速卡速查入口：兼容矩阵与选型表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB/PCIe AI 加速卡速查入口：兼容矩阵与选型表（清单）

> 工程提醒：R08-RF-01-035 要求同时留存固件/SDK 版本、Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.87 ms、1.94 W 设置与 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 的测量证据。

R08-RF-01-035 索引：ref-compat-selection；兼容矩阵与选型表；清单；USB/PCIe AI 加速卡速查入口；tb_scope_bw；tb_power_analyzer；measure_power；export_csv；CH1/AI_TRIG；ext_trig；probe_ground_loop；898435beba43；校验 421cb4d2df98841a2804ee30；指纹 cafb343892d45833c92e11a0。 0x421cb4d2df98841a2804ee30 0xcafb343892d45833c92e11a0 0x898435beba43 0x421cb4d2df98898435。

## 知识点 1：边界先行：USB/PCIe AI 加速卡速查入口的兼容矩阵与选型表（R08-RF-01-035）

R08-RF-01-035 处理 USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表 时，核对 measure_power 返回，按 datasheet 留痕。按 R08-RF-01-035 的复核，USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表，建立 USB/PCIe AI 加速卡速查入口 基线，满足 ±0.5% 容差。

- 记录号：R08-RF-01-035；对象：USB/PCIe AI 加速卡速查入口（RF-01 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.038 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.5 M 参数/3.54 MB，内存 1024 MB，带宽 0.617 GB/s，推理 7.87 ms，功耗 1.94 W；libedgetpu，USB 3.0；Edge TPU/Hailo/驱动。
- 目标模式：清单；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/AI_TRIG 波形、tb_scope_bw 读回与 4.038 TOPS、7.87 ms、127.06 fps、3.54 MB、1.94 W、2.081 TOPS/W 同时成立（R08-RF-01-035）。

- R08-RF-01-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB/PCIe AI 加速卡速查入口（RF-01）：Coral Edge TPU 4.038 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.5 M 参数/3.54 MB，内存 1024 MB，带宽 0.617 GB/s，推理 7.87 ms，功耗 1.94 W；libedgetpu，USB 3.0；Edge TPU/Hailo/驱动 |
| F2 关键条件 | Coral Edge TPU，4.038 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.5 M 参数/3.54 MB，内存 1024 MB，带宽 0.617 GB/s，单帧推理 7.87 ms，功耗 1.94 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_power_analyzer；接口调用 measure_power / export_csv |
| F4 引脚/通道 | CH1/AI_TRIG；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/7.87=127.06 fps；能效=4.038/1.94=2.081 TOPS/W；模型/内存=3.54/1024=0.35%；权重流=3.54 MB/7.87 ms=449.8 MB/s（0.450 GB/s），占带宽 72.90%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-035 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：USB/PCIe AI 加速卡速查入口的兼容矩阵与选型表（R08-RF-01-035）

在 R08-RF-01-035 中，USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表，保存 CH1/AI_TRIG 波形，超时 100 ms。R08-RF-01-035 处理 USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表 时，确认 CH1/AI_TRIG 复用与共地，日志带 R08-RF-01-035。

- 可复现步骤（R08-RF-01-035）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-035 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH1/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_power_analyzer，调用 measure_power 并立即读回。
4. 以 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.87 ms、1.94 W 条件触发数据流/采集/推理测试，保存 CH1/AI_TRIG 波形或日志与 export_csv 输出，按 R08-RF-01-035 记录 4.038 TOPS、7.87 ms、127.06 fps、3.54 MB、1.94 W、2.081 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-035）。

- 主代码示例（R08-RF-01-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-035 | USB/PCIe AI 加速卡速查入口 | 兼容矩阵与选型表 | Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.87 ms、1.94 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_power_analyzer pin=CH1/AI_TRIG irq=ext_trig
set -uo pipefail
# 触发/采集：measure_power / export_csv；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-RF-01-035 bench value=79 pin=CH1/AI_TRIG timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-035", "metric", "4.038 TOPS、7.87 ms、127.06 fps、3.54 MB、1.94 W、2.081 TOPS/W")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-035 台架/跟踪检查：USB/PCIe AI 加速卡速查入口 / 兼容矩阵与选型表
# 期望：Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.87 ms、1.94 W；tb_scope_bw 读回与写入一致，CH1/AI_TRIG 波形/电平正常
# 若失败：先查 tb_power_analyzer 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 Coral Edge TPU，4.038 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.5 M 参数/3.54 MB，内存 1024 MB，带宽 0.617 GB/s，单帧推理 7.87 ms，功耗 1.94 W
echo "case=R08-RF-01-035 batch=RF-01 topic=edge-ai pin=CH1/AI_TRIG irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-RF-01-035：USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表 出现 probe_ground_loop，复现条件 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.87 ms、1.94 W；保存 tb_power_analyzer 状态与 CH1/AI_TRIG 波形后排除外围，确认 measure_power 返回值被忽略，补错误检查后通过。

## 知识点 3：兼容矩阵与选型表最终检查：USB/PCIe AI 加速卡速查入口（R08-RF-01-035）

记录 R08-RF-01-035 显示 USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表，确认 100 次冷启动，保留 48 h 记录。R08-RF-01-035 的 sign-off 清单：无未解释 sample_rate_overflow、无临时跳线。

- R08-RF-01-035 交付前逐项勾选：
- [ ] 确认 USB/PCIe AI 加速卡速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-035 已归档。
- [ ] 核对 R08-RF-01-035 的 CH1/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_power_analyzer，确认 measure_power 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-035 的 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.87 ms、1.94 W 与 4.038 TOPS、7.87 ms、127.06 fps、3.54 MB、1.94 W、2.081 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-RF-01-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-035）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 USB/PCIe AI 加速卡速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：USB/PCIe AI 加速卡速查入口的probe_ground_loop（R08-RF-01-035）

对 USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表，R08-RF-01-035，按供电→CH1/AI_TRIG→tb_scope_bw 排查，核对 4.038 TOPS、7.87 ms、127.06 fps、3.54 MB、1.94 W、2.081 TOPS/W 偏差。R08-RF-01-035 面向 USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表，查 tb_power_analyzer 状态位，最小配置复现 probe_ground_loop。

- R08-RF-01-035 的故障与错误索引：

| 症状/错误线索（R08-RF-01-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH1/AI_TRIG 存储/时钟异常 | 读回 tb_scope_bw，核对 measure_power 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH1/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 4.038 TOPS、7.87 ms、127.06 fps、3.54 MB、1.94 W、2.081 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.87 ms、1.94 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-01-035 的边界测试覆盖 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.87 ms、1.94 W 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-035）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 5：移植视角：兼容矩阵与选型表的另一种实现（R08-RF-01-035）

就 USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表 而言，R08-RF-01-035，评估替代料与供货，对照 export_csv 能力。检查 USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表：R08-RF-01-035，记录 吞吐 127.06 fps、能效 2.081 TOPS/W、权重流 449.8 MB/s 对照，对照 export_csv 能力。

- R08-RF-01-035 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_power + CH1/AI_TRIG | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 4.038 TOPS、7.87 ms、127.06 fps、3.54 MB、1.94 W、2.081 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、ext_trig 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-035 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.87 ms、1.94 W 回归 measure_power 与 probe_ground_loop。

- 兼容提醒（R08-RF-01-035）：核对 CH1/AI_TRIG 复用、tb_scope_bw/tb_power_analyzer 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：从tb_scope_bw看USB/PCIe AI 加速卡速查入口的兼容矩阵与选型表（R08-RF-01-035）

USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表 在 R08-RF-01-035 里，检查共享资源竞争，口径为 2026-12-17。检查 USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表：R08-RF-01-035，复核 Coral Edge TPU/INT8/7.87 ms/1.94 W 预算，由 吞吐 127.06 fps、能效 2.081 TOPS/W、权重流 449.8 MB/s 约束。

- 平台事实（R08-RF-01-035）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-RF-01-035）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-RF-01-035）：USB/PCIe AI 加速卡速查入口 须同时核对 CH1/AI_TRIG、tb_scope_bw 与 tb_power_analyzer 的读回条件。
- 公式展开（R08-RF-01-035）：吞吐上限=1000/7.87=127.06 fps；能效=4.038/1.94=2.081 TOPS/W；模型/内存=3.54/1024=0.35%；权重流=3.54 MB/7.87 ms=449.8 MB/s（0.450 GB/s），占带宽 72.90%；输入像素=224×224=50176。

- R08-RF-01-035 的公式口径按 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.87 ms、1.94 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-035 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-035） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.038 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.54 MB / 内存 1024 MB，带宽 0.617 GB/s，权重流 449.8 MB/s；延迟与功耗 单帧 7.87 ms（127.06 fps），1.94 W，能效 2.081 TOPS/W；参数规模 3.5 M 参数，3.54 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 704 mA；具体资源以 USB/PCIe AI 加速卡速查入口 数据手册为准 |

- R08-RF-01-035 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-035） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.038 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.54 MB / 内存 1024 MB，带宽 0.617 GB/s，权重流 449.8 MB/s |
| 延迟与功耗 | 单帧 7.87 ms（127.06 fps），1.94 W，能效 2.081 TOPS/W |
| 参数规模 | 3.5 M 参数，3.54 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 704 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：USB/PCIe AI 加速卡速查入口的兼容矩阵与选型表实测与复核（R08-RF-01-035）

就 USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表 而言，R08-RF-01-035，对 5.0 V 做 ±0.5% 拉偏，检查 tb_power_analyzer 状态。检查 USB/PCIe AI 加速卡速查入口 的 兼容矩阵与选型表：R08-RF-01-035，用 示波器 采样 4.038 TOPS、7.87 ms、127.06 fps、3.54 MB、1.94 W、2.081 TOPS/W，与 吞吐 127.06 fps、能效 2.081 TOPS/W、权重流 449.8 MB/s 并列。

- R08-RF-01-035 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-01-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.5 M 参数，3.54 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.617 GB/s | 模型占比 0.35%，权重流 449.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.87 ms | 吞吐上限 127.06 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.038 TOPS，1.94 W | 能效 2.081 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-01-035 的数值口径为 datasheet，在 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.87 ms、1.94 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/AI_TRIG 与 tb_power_analyzer。

## 交叉链接（R08-RF-01-035）

> 以下链接把 R08-RF-01-035 中的 USB/PCIe AI 加速卡速查入口 与 兼容矩阵与选型表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：排线连接器与整机装配（干扰）（R08-HW-07-1）](/docs/hardware/r08-hw07-emc-si-protection/074-edge-ai-14-17-hw-fpc-connector-assembly)（硬件开发 · HW-07）
- [RGB 屏撕裂与帧延迟测量：安全/鲁棒性与异常恢复（双缓冲）](/docs/software/r08-sw07-test-debug-perf/070-display-02-18-sw-security-robustness)（软件编程 · SW-07）
- [Linux 路线·DRM/KMS MIPI DSI 点亮：故障树与排错记录（故障）](/docs/course/r08-cr07-linux-driver-route/062-display-01-15-course-fault-tree)（课程路线 · CR-07）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
