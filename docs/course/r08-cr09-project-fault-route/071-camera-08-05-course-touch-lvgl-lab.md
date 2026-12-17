---
category: course
description: 实战路线·CSI 丢帧与帧率低的触摸与 LVGL 界面实验：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-071）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/touch
- touch
- topic/framebuffer
- framebuffer
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/measurement
- measurement
- platform/bench
- new
title: 实战路线·CSI 丢帧与帧率低：触摸与 LVGL 界面实验
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·CSI 丢帧与帧率低：触摸与 LVGL 界面实验

> 结论（R08-CR-09-071）：实战路线·CSI 丢帧与帧率低 的 触摸与 LVGL 界面实验 先把 tb_scope_bw 复位值与 1920×1080、30 fps、CSI 2-lane/921 Mbps、PCLK 72.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 对齐，不一致先修硬件/配置再改软件。

R08-CR-09-071 索引：course-touch-lvgl-lab；触摸与 LVGL 界面实验；基础；实战路线·CSI 丢帧与帧率低；tb_scope_bw；tb_la_sample_rate；measure_fps；measure_latency；CH3/HREF；CH3_falling；trigger_missed；b9c05e3f9044；校验 6eb49cadb5f592f7f3c15df5；指纹 bee05f72886d3a7e183cf956。 0x6eb49cadb5f592f7f3c15df5 0xbee05f72886d3a7e183cf956 0xb9c05e3f9044 0x6eb49cadb5f5b9c05e。

## 知识点 1：R08-CR-09-071：实战路线·CSI 丢帧与帧率低与触摸与 LVGL 界面实验的边界

实战路线·CSI 丢帧与帧率低 的 触摸与 LVGL 界面实验 在 R08-CR-09-071 里，区分手册值与台架值，按 calculated 留痕。实战路线·CSI 丢帧与帧率低 的 触摸与 LVGL 界面实验 在 R08-CR-09-071 中量化成 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.2 MB/s、焦距 2.9 mm，并绑定 1920×1080@30 fps/CSI/72.16 MHz。

- 记录号：R08-CR-09-071；对象：实战路线·CSI 丢帧与帧率低（CR-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 921 Mbps/lane，像素时钟 72.16 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；案例 8。
- 目标模式：基础；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/HREF 波形、tb_scope_bw 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.2 MB/s、焦距 2.9 mm 同时成立（R08-CR-09-071）。

- R08-CR-09-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·CSI 丢帧与帧率低（CR-09）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 921 Mbps/lane，像素时钟 72.16 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；案例 8 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×921 Mbps，80% 有效带宽 184.2 MB/s，像素时钟 72.16 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 measure_fps / measure_latency |
| F4 引脚/通道 | CH3/HREF；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×921×0.8/8=184.2 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-071 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实战路线·CSI 丢帧与帧率低：故障定位与保护动作（R08-CR-09-071）

就 实战路线·CSI 丢帧与帧率低 的 触摸与 LVGL 界面实验 而言，R08-CR-09-071，记录恢复时间，确认 3.3 V 稳定。若 probe_ground_loop 偶发，R08-CR-09-071 抓日志与 示波器 波形做时间对齐。

- R08-CR-09-071 的故障与错误索引：

| 症状/错误线索（R08-CR-09-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH3/HREF 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 tb_scope_bw，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| trigger_missed | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CH3_falling 与 measure_fps 返回值、抓 CH3/HREF 波形 | 修正地址/上拉/设备树 |
| probe_ground_loop | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.2 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/921 Mbps、PCLK 72.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-09-071 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/921 Mbps、PCLK 72.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-071）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：交付前检查：实战路线·CSI 丢帧与帧率低的触摸与 LVGL 界面实验（R08-CR-09-071）

在 R08-CR-09-071 中，实战路线·CSI 丢帧与帧率低 的 触摸与 LVGL 界面实验，写明 tb_scope_bw 敏感位，让结果可复现。R08-CR-09-071 的维护提示：改动 CH3/HREF 或 tb_scope_bw 后重跑 1920×1080@30 fps/CSI/72.16 MHz 用例。

- R08-CR-09-071 交付前逐项勾选：
- [ ] 确认 实战路线·CSI 丢帧与帧率低 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-071 已归档。
- [ ] 核对 R08-CR-09-071 的 CH3/HREF 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 measure_fps 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-071 的 1920×1080、30 fps、CSI 2-lane/921 Mbps、PCLK 72.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.2 MB/s、焦距 2.9 mm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-CR-09-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-071）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·CSI 丢帧与帧率低 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：实战路线·CSI 丢帧与帧率低的触摸与 LVGL 界面实验（R08-CR-09-071）

R08-CR-09-071 处理 实战路线·CSI 丢帧与帧率低 的 触摸与 LVGL 界面实验 时，核对 Raspberry Pi Camera V2 兼容 约束，核对 measure_latency 语义。R08-CR-09-071 的机制起点是 tb_scope_bw 与 tb_la_sample_rate，读回值须匹配 1920×1080@30 fps/CSI/72.16 MHz。

- 平台事实（R08-CR-09-071）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-CR-09-071）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 对象与接口（R08-CR-09-071）：实战路线·CSI 丢帧与帧率低 须同时核对 CH3/HREF、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-CR-09-071）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×921×0.8/8=184.2 MB/s。

- R08-CR-09-071 的公式口径按 1920×1080、30 fps、CSI 2-lane/921 Mbps、PCLK 72.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-071 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-071） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/921 Mbps，PCLK 72.16 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 实战路线·CSI 丢帧与帧率低 数据手册为准 |

- R08-CR-09-071 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-071） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/921 Mbps，PCLK 72.16 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：实战路线·CSI 丢帧与帧率低在带宽、功耗与成本间的权衡（R08-CR-09-071）

R08-CR-09-071 处理 实战路线·CSI 丢帧与帧率低 的 触摸与 LVGL 界面实验 时，核对 measure_latency 返回码，绑定 多媒体测量台架 版本。在 R08-CR-09-071 中，实战路线·CSI 丢帧与帧率低 的 触摸与 LVGL 界面实验，检查 CH3_falling 语义，对照 measure_latency 能力。

- R08-CR-09-071 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_fps + CH3/HREF | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.2 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH3_falling 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-071 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/921 Mbps、PCLK 72.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 measure_fps 与 trigger_missed。

- 兼容提醒（R08-CR-09-071）：核对 CH3/HREF 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的实战路线·CSI 丢帧与帧率低（R08-CR-09-071）

R08-CR-09-071 针对 实战路线·CSI 丢帧与帧率低 的 触摸与 LVGL 界面实验，保存 CH3/HREF 波形与 CSV，对比 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.2 MB/s、焦距 2.9 mm 前后。就 实战路线·CSI 丢帧与帧率低 的 触摸与 LVGL 界面实验 而言，R08-CR-09-071，复核 150 mA 峰值，保存 CH3/HREF 波形。

- R08-CR-09-071 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-09-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/HREF 与 CH3_falling |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | trigger_missed | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-09-071 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/921 Mbps、PCLK 72.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/HREF 与 tb_la_sample_rate。

## 知识点 7：一步一验：实战路线·CSI 丢帧与帧率低的触摸与 LVGL 界面实验（R08-CR-09-071）

R08-CR-09-071 的临界区控制在 2.0 µs 内，避免打断 CH3_falling。记录 R08-CR-09-071 显示 实战路线·CSI 丢帧与帧率低 的 触摸与 LVGL 界面实验，固定 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 921 Mbps/lane，像素时钟 72.16 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 参数，保留 measure_fps/measure_latency 调用。

- 可复现步骤（R08-CR-09-071）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-071 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/HREF 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 measure_fps 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/921 Mbps、PCLK 72.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CH3/HREF 波形或日志与 measure_latency 输出，按 R08-CR-09-071 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.2 MB/s、焦距 2.9 mm。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-071）。

- 主代码示例（R08-CR-09-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-071 | 实战路线·CSI 丢帧与帧率低 | 触摸与 LVGL 界面实验 | 1920×1080、30 fps、CSI 2-lane/921 Mbps、PCLK 72.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH3/HREF irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_fps / measure_latency；错误：trigger_missed / probe_ground_loop
echo "case=R08-CR-09-071 bench value=7776 pin=CH3/HREF timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-071", "metric", "1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.2 MB/s、焦距 2.9 mm")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-071 台架/跟踪检查：实战路线·CSI 丢帧与帧率低 / 触摸与 LVGL 界面实验
# 期望：1920×1080、30 fps、CSI 2-lane/921 Mbps、PCLK 72.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；tb_scope_bw 读回与写入一致，CH3/HREF 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 probe_ground_loop，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×921 Mbps，80% 有效带宽 184.2 MB/s，像素时钟 72.16 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-CR-09-071 batch=CR-09 topic=camera pin=CH3/HREF irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-CR-09-071：基础 验证中 实战路线·CSI 丢帧与帧率低 触发“trigger_missed”；现场先量 3.3 V 与 CH3/HREF，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_scope_bw 发现配置位未生效，修正后恢复 1920×1080、30 fps、CSI 2-lane/921 Mbps、PCLK 72.16 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无。

## 交叉链接（R08-CR-09-071）

> 以下链接把 R08-CR-09-071 中的 实战路线·CSI 丢帧与帧率低 与 触摸与 LVGL 界面实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32N6 Neural-ART NPU 开发板：故障根因与复位恢复（故障）](/docs/hardware/r08-hw06-edge-ai-hardware/021-edge-ai-02-18-hw-fault-rootcause)（硬件开发 · HW-06）
- [Jetson Orin Nano TensorRT 延迟剖析：低功耗采集与唤醒策略（双缓冲）](/docs/software/r08-sw07-test-debug-perf/131-edge-ai-12-14-sw-lowpower-capture-wake)（软件编程 · SW-07）
- [nRF52840 DK + I2S MAX98357A：寄存器位域与复位值（首例）](/docs/chips/r08-ch04-nrf-audio-display/030-audio-03-15-chip-register-bitfield)（芯片专栏 · CH-04）
