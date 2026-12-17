---
category: quickstart
description: 首例排错：MIPI CSI 无图像/花屏的供电与电平检查：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-067）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/linux
- linux
- platform/bench
- new
title: 首例排错：MIPI CSI 无图像/花屏：供电与电平检查（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 首例排错：MIPI CSI 无图像/花屏：供电与电平检查（干扰）

> 适用边界：R08-QS-07-067 讨论 首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查，1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×939 Mbps，80% 有效带宽 187.8 MB/s，像素时钟 72.06 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s，超出边界须按新条件重算。

R08-QS-07-067 索引：qs-power-level-check；供电与电平检查；干扰；首例排错：MIPI CSI 无图像/花屏；tb_test_chart；tb_la_sample_rate；capture_mipi_lane；measure_latency；CH3/HREF；ext_trig；sample_rate_overflow；e186c0735186；校验 b26592939c42d3afc4aa3284；指纹 fdcbcb9672a3f494925a09d5。 0xb26592939c42d3afc4aa3284 0xfdcbcb9672a3f494925a09d5 0xe186c0735186 0xb26592939c42e186c0。

## 知识点 1：首例排错：MIPI CSI 无图像/花屏：干扰场景下的供电与电平检查结论（R08-QS-07-067）

R08-QS-07-067 关注 首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查 能否在 1920×1080@30 fps/CSI/72.06 MHz 下复现 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.8 MB/s、焦距 3 mm。检查 首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查：R08-QS-07-067，记录 ext_trig 计数，查 sample_rate_overflow/trigger_missed。

- 记录号：R08-QS-07-067；对象：首例排错：MIPI CSI 无图像/花屏（QS-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 939 Mbps/lane，像素时钟 72.06 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/设备树/带宽。
- 目标模式：干扰；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/HREF 波形、tb_test_chart 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.8 MB/s、焦距 3 mm 同时成立（R08-QS-07-067）。

- R08-QS-07-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 首例排错：MIPI CSI 无图像/花屏（QS-07）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 939 Mbps/lane，像素时钟 72.06 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/设备树/带宽 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×939 Mbps，80% 有效带宽 187.8 MB/s，像素时钟 72.06 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | tb_test_chart 与 tb_la_sample_rate；接口调用 capture_mipi_lane / measure_latency |
| F4 引脚/通道 | CH3/HREF；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×939×0.8/8=187.8 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-QS-07-067 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：首例排错：MIPI CSI 无图像/花屏的供电与电平检查（R08-QS-07-067）

R08-QS-07-067 把 1920×1080@30 fps/CSI/72.06 MHz 拉偏与 72 h 压测写入放行条件。记录 R08-QS-07-067 显示 首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查，写明 tb_test_chart 敏感位，保留 24 h 记录。

- R08-QS-07-067 交付前逐项勾选：
- [ ] 确认 首例排错：MIPI CSI 无图像/花屏 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-QS-07-067 已归档。
- [ ] 核对 R08-QS-07-067 的 CH3/HREF 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_test_chart 与 tb_la_sample_rate，确认 capture_mipi_lane 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-067 的 1920×1080、30 fps、CSI 2-lane/939 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.8 MB/s、焦距 3 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-QS-07-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-067 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-067）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 首例排错：MIPI CSI 无图像/花屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：首例排错：MIPI CSI 无图像/花屏的供电与电平检查：手册口径（R08-QS-07-067）

遇到 首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查 时，R08-QS-07-067，复核 1920×1080@30 fps/CSI/72.06 MHz 预算，读回 tb_la_sample_rate 确认。在 R08-QS-07-067 中，首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查，按 帧 33.33 ms、原始 77.76 MB/s、接口上限 187.8 MB/s 估算，追踪 capture_mipi_lane 路径。

- 平台事实（R08-QS-07-067）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-QS-07-067）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 对象与接口（R08-QS-07-067）：首例排错：MIPI CSI 无图像/花屏 须同时核对 CH3/HREF、tb_test_chart 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-QS-07-067）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×939×0.8/8=187.8 MB/s。

- R08-QS-07-067 的公式口径按 1920×1080、30 fps、CSI 2-lane/939 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-07-067 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-067） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/939 Mbps，PCLK 72.06 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 首例排错：MIPI CSI 无图像/花屏 数据手册为准 |

- R08-QS-07-067 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-QS-07-067） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/939 Mbps，PCLK 72.06 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：移植视角：供电与电平检查的另一种实现（R08-QS-07-067）

就 首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查 而言，R08-QS-07-067，评估替代料与供货，对照 measure_latency 能力。按 R08-QS-07-067 的复核，首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查，比较 多媒体测量台架 能力，复核 帧 33.33 ms、原始 77.76 MB/s、接口上限 187.8 MB/s。

- R08-QS-07-067 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_mipi_lane + CH3/HREF | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.8 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_test_chart、ext_trig 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-067 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/939 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 capture_mipi_lane 与 sample_rate_overflow。

- 兼容提醒（R08-QS-07-067）：核对 CH3/HREF 复用、tb_test_chart/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：首例排错：MIPI CSI 无图像/花屏的供电与电平检查实测与复核（R08-QS-07-067）

检查 首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查：R08-QS-07-067，用 示波器 采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.8 MB/s、焦距 3 mm，与 帧 33.33 ms、原始 77.76 MB/s、接口上限 187.8 MB/s 并列。检查 首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查：R08-QS-07-067，记录 25±2°C 环境，记录 示波器 设置。

- R08-QS-07-067 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-07-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/HREF 与 ext_trig |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | sample_rate_overflow | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-07-067 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/939 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/HREF 与 tb_la_sample_rate。

## 知识点 6：从ext_trig查首例排错：MIPI CSI 无图像/花屏的供电与电平检查异常（R08-QS-07-067）

R08-QS-07-067 怀疑 DMA 缓冲所有权或 ext_trig 抢占导致 trigger_missed。在 R08-QS-07-067 中，首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查，设 1 s 重试退避，避免盲换模块。

- R08-QS-07-067 的故障与错误索引：

| 症状/错误线索（R08-QS-07-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH3/HREF 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 tb_test_chart，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| sample_rate_overflow | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ext_trig 与 capture_mipi_lane 返回值、抓 CH3/HREF 波形 | 修正地址/上拉/设备树 |
| trigger_missed | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.8 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/939 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-07-067 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/939 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-067）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：可复现步骤：首例排错：MIPI CSI 无图像/花屏的供电与电平检查（R08-QS-07-067）

按 R08-QS-07-067 的复核，首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查，保存 CH3/HREF 波形，保留 trigger_missed 现场。遇到 首例排错：MIPI CSI 无图像/花屏 的 供电与电平检查 时，R08-QS-07-067，按 干扰 模式配置，保留 trigger_missed 现场。

- 可复现步骤（R08-QS-07-067）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-QS-07-067 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/HREF 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_test_chart、tb_la_sample_rate，调用 capture_mipi_lane 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/939 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CH3/HREF 波形或日志与 measure_latency 输出，按 R08-QS-07-067 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.8 MB/s、焦距 3 mm。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-067）。

- 主代码示例（R08-QS-07-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-07-067 | 首例排错：MIPI CSI 无图像/花屏 | 供电与电平检查 | 1920×1080、30 fps、CSI 2-lane/939 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_test_chart reg2=tb_la_sample_rate pin=CH3/HREF irq=ext_trig
set -uo pipefail
# 触发/采集：capture_mipi_lane / measure_latency；错误：sample_rate_overflow / trigger_missed
echo "case=R08-QS-07-067 bench value=7776 pin=CH3/HREF timeout_ms=100"
python3 - <<'PY'
print("R08-QS-07-067", "metric", "1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.8 MB/s、焦距 3 mm")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-QS-07-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-067 台架/跟踪检查：首例排错：MIPI CSI 无图像/花屏 / 供电与电平检查
# 期望：1920×1080、30 fps、CSI 2-lane/939 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；tb_test_chart 读回与写入一致，CH3/HREF 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×939 Mbps，80% 有效带宽 187.8 MB/s，像素时钟 72.06 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-QS-07-067 batch=QS-07 topic=camera pin=CH3/HREF irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-QS-07-067：干扰 验证中 首例排错：MIPI CSI 无图像/花屏 触发“sample_rate_overflow”；现场先量 3.3 V 与 CH3/HREF，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 ext_trig 与日志，读回 tb_test_chart 发现配置位未生效，修正后恢复 1920×1080、30 fps、CSI 2-lane/939 Mbps、PCLK 72.06 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无。

## 交叉链接（R08-QS-07-067）

> 以下链接把 R08-QS-07-067 中的 首例排错：MIPI CSI 无图像/花屏 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 + IMX219 CSI 摄像头：选型替代与供货（压测）](/docs/chips/r08-ch07-linux-soc-media/012-camera-06-20-chip-selection-alternate)（芯片专栏 · CH-07）
- [RGB 5.0 英寸 800×480 并口屏：RGB 并口与 MIPI DSI/LVDS/eDP（量产）](/docs/hardware/r08-hw05-power-backlight-thermal/012-display-01-03-hw-parallel-mipi-lvds)（硬件开发 · HW-05）
- [深化：cargo run 与参数：内存模型与资源管理（对照）：安全/鲁棒性与异常恢复（验收）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-029)（软件编程 · SW-02）
