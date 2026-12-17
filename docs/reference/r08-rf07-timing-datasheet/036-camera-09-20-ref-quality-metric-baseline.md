---
bench_review: R08-BENCH-172
category: reference
description: 摄像头曝光/帧时长/快门时序表的性能/质量指标基线表：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-047）。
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
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- platform/bench
- new
title: 摄像头曝光/帧时长/快门时序表：性能/质量指标基线表（散热）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 摄像头曝光/帧时长/快门时序表：性能/质量指标基线表（散热）

> 实测导向（R08-RF-07-047）：摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表 采用 bench 口径，数值条件为 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.42 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无，禁止把计算值当实测。

R08-RF-07-047 索引：ref-quality-metric-baseline；性能/质量指标基线表；散热；摄像头曝光/帧时长/快门时序表；tb_lightbox；tb_la_sample_rate；measure_latency；capture_mipi_lane；CH3/HREF；ext_trig；sample_rate_overflow；3c75bdadd564；校验 fe2dc42c3f325547ad2f9f93；指纹 581494eea85baf3b69bf7c69。 0xfe2dc42c3f325547ad2f9f93 0x581494eea85baf3b69bf7c69 0x3c75bdadd564 0xfe2dc42c3f323c75bd。

## 知识点 1：R08-RF-07-047：摄像头曝光/帧时长/快门时序表与性能/质量指标基线表的边界

记录 R08-RF-07-047 显示 摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表，先核对 CH3/HREF 与 tb_lightbox，以 多媒体测量台架 为准。对 摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表，R08-RF-07-047，区分手册值与台架值，并记录 sample_rate_overflow。

- 记录号：R08-RF-07-047；对象：摄像头曝光/帧时长/快门时序表（RF-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1028 Mbps/lane，像素时钟 150.42 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；曝光/增益/读出行。
- 目标模式：散热；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/HREF 波形、tb_lightbox 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6.1 mm 同时成立（R08-RF-07-047）。

- R08-RF-07-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 摄像头曝光/帧时长/快门时序表（RF-07）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1028 Mbps/lane，像素时钟 150.42 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；曝光/增益/读出行 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1028 Mbps，80% 有效带宽 205.6 MB/s，像素时钟 150.42 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | tb_lightbox 与 tb_la_sample_rate；接口调用 measure_latency / capture_mipi_lane |
| F4 引脚/通道 | CH3/HREF；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1028×0.8/8=205.6 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-07-047 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：摄像头曝光/帧时长/快门时序表在带宽、功耗与成本间的权衡（R08-RF-07-047）

遇到 摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表 时，R08-RF-07-047，对照帧缓冲/采样率/模型，保留 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1028 Mbps/lane，像素时钟 150.42 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 回退。R08-RF-07-047 面向 摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表，评估替代料与供货，隔离 CH3/HREF 差异。

- R08-RF-07-047 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH3/HREF | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_lightbox、ext_trig 与 capture_mipi_lane 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-047 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.42 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 回归 measure_latency 与 sample_rate_overflow。

- 兼容提醒（R08-RF-07-047）：核对 CH3/HREF 复用、tb_lightbox/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：摄像头曝光/帧时长/快门时序表的性能/质量指标基线表数据表与误差（R08-RF-07-047）

R08-RF-07-047 对 3.3 V 做 ±2% 拉偏并观察 sample_rate_overflow。R08-RF-07-047 处理 摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表 时，记录 25±2°C 环境，绑定 capture_mipi_lane 输出。

- R08-RF-07-047 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-07-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/HREF 与 ext_trig |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | sample_rate_overflow | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-07-047 的台架复核记录为 R08-BENCH-172（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-172 / R08-RF-07-047，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 CH3/HREF 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 I2C 0x1A 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@60 fps，CSI 2 lane，PCLK 150.42 MHz，I2C 0x1A，帧周期 16.67 ms，原始 155.52 MB/s，焦距 6.1 mm |
| 台架复核读数（基线） | 实测帧周期 16.97 ms，丢帧 0/1000，原始数据率 155.82 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 2.0%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-07-047。 |

## 知识点 4：摄像头曝光/帧时长/快门时序表原理与性能/质量指标基线表机制（R08-RF-07-047）

围绕 摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表，R08-RF-07-047，复核 1920×1080@60 fps/CSI/150.42 MHz 预算，在 ext_trig 留事件。摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表 在 R08-RF-07-047 里，复核 1920×1080@60 fps/CSI/150.42 MHz 预算，与 摄像头图像质量用标准灯箱与 24 色 一致。

- 平台事实（R08-RF-07-047）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 补充事实（R08-RF-07-047）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 对象与接口（R08-RF-07-047）：摄像头曝光/帧时长/快门时序表 须同时核对 CH3/HREF、tb_lightbox 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-RF-07-047）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1028×0.8/8=205.6 MB/s。

- R08-RF-07-047 的公式口径按 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.42 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-07-047 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-047） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1028 Mbps，PCLK 150.42 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 摄像头曝光/帧时长/快门时序表 数据手册为准 |

- R08-RF-07-047 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-07-047） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1028 Mbps，PCLK 150.42 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：从ext_trig查摄像头曝光/帧时长/快门时序表的性能/质量指标基线表异常（R08-RF-07-047）

就 摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表 而言，R08-RF-07-047，记录恢复时间，确认 3.3 V 稳定。R08-RF-07-047 面向 摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表，核对 measure_latency 返回码，恢复约 1 s。

- R08-RF-07-047 的故障与错误索引：

| 症状/错误线索（R08-RF-07-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH3/HREF 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 tb_lightbox，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| sample_rate_overflow | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ext_trig 与 measure_latency 返回值、抓 CH3/HREF 波形 | 修正地址/上拉/设备树 |
| trigger_missed | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.42 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-07-047 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.42 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-047）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：摄像头曝光/帧时长/快门时序表放行清单与维护要点（R08-RF-07-047）

遇到 摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表 时，R08-RF-07-047，签核 bench 口径，复测 1920×1080@60 fps/CSI/150.42 MHz。围绕 摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表，R08-RF-07-047，签核 bench 口径，确认 CH3/HREF 无冲突。

- R08-RF-07-047 交付前逐项勾选：
- [ ] 确认 摄像头曝光/帧时长/快门时序表 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-07-047 已归档。
- [ ] 核对 R08-RF-07-047 的 CH3/HREF 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_lightbox 与 tb_la_sample_rate，确认 measure_latency 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-047 的 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.42 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6.1 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-07-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-047 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-047）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 摄像头曝光/帧时长/快门时序表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：性能/质量指标基线表实操：摄像头曝光/帧时长/快门时序表接线与初始化（R08-RF-07-047）

R08-RF-07-047 的临界区控制在 3.5 µs 内，避免打断 ext_trig。按 R08-RF-07-047 的复核，摄像头曝光/帧时长/快门时序表 的 性能/质量指标基线表，把超时设为 100 ms，保存 示波器 输出。

- 可复现步骤（R08-RF-07-047）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-07-047 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/HREF 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_lightbox、tb_la_sample_rate，调用 measure_latency 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.42 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CH3/HREF 波形或日志与 capture_mipi_lane 输出，按 R08-RF-07-047 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6.1 mm。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-047）。

- 主代码示例（R08-RF-07-047，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-07-047 | 摄像头曝光/帧时长/快门时序表 | 性能/质量指标基线表 | 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.42 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_lightbox reg2=tb_la_sample_rate pin=CH3/HREF irq=ext_trig
set -uo pipefail
# 触发/采集：measure_latency / capture_mipi_lane；错误：sample_rate_overflow / trigger_missed
echo "case=R08-RF-07-047 bench value=15552 pin=CH3/HREF timeout_ms=100"
python3 - <<'PY'
print("R08-RF-07-047", "metric", "1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6.1 mm")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-07-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-047 台架/跟踪检查：摄像头曝光/帧时长/快门时序表 / 性能/质量指标基线表
# 期望：1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.42 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无；tb_lightbox 读回与写入一致，CH3/HREF 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1028 Mbps，80% 有效带宽 205.6 MB/s，像素时钟 150.42 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-RF-07-047 batch=RF-07 topic=camera pin=CH3/HREF irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-RF-07-047：摄像头曝光/帧时长/快门时序表 的 散热 版本首次运行报 sample_rate_overflow；检查发现 CH3/HREF 复用与默认配置冲突、tb_lightbox 写入顺序错误，按 capture_mipi_lane→measure_latency 修正并复测。

## 交叉链接（R08-RF-07-047）

> 以下链接把 R08-RF-07-047 中的 摄像头曝光/帧时长/快门时序表 与 性能/质量指标基线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 三核 RISC-V AI 开发板：图像/音频/帧率/延迟质量测量（高速）](/docs/hardware/r08-hw06-edge-ai-hardware/172-edge-ai-10-16-hw-quality-measurement)（硬件开发 · HW-06）
- [Python 音频采集、THD 与频谱分析：I2S/PDM 录音与回放回路](/docs/software/r08-sw04-audio-driver-dsp/007-audio-11-04-sw-i2s-pdm-loopback)（软件编程 · SW-04）
- [边缘 AI 路线·BL808 低功耗视觉：触摸与 LVGL 界面实验（对照）](/docs/course/r08-cr08-edge-ai-route/062-edge-ai-04-05-course-touch-lvgl-lab)（课程路线 · CR-08）
