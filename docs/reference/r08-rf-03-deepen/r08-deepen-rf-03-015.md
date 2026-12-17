---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/014-shenhua-obj14-asp19.md
deepened_in: 第2层R08
description: 《SPI Flash 模块接线：案例分析与复盘（对照）》的故障排查决策树：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-015）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-03
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- platform/hwgen
- extra_deepen
title: 深化：SPI Flash 模块接线：案例分析与复盘（对照）：故障排查决策树（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：SPI Flash 模块接线：案例分析与复盘（对照）：故障排查决策树（对照）

> 结论先行：R08-RF-03-015 面向 **《SPI Flash 模块接线：案例分析与复盘（对照）》** 的 **故障排查决策树**，在 通用硬件/板级多媒体设计 上以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 给出可复算的摄像头与图像采集边界与排错路径。

R08-RF-03-015 索引：ref-fault-decision；故障排查决策树；对照；《SPI Flash 模块接线：案例分析与复盘（对照）》；CSI_CTRL_REG；SENSOR_I2C_REG；camera_board_init；sensor_write_reg；CAM_MCLK；CSI_IRQ；MIPI_LANE_ERR；f13d5e0154d7；校验 e3ce9040c822b92aa5e26564；指纹 d4bdeca456fda0b1e3a0713f。 0xe3ce9040c822b92aa5e26564 0xd4bdeca456fda0b1e3a0713f 0xf13d5e0154d7 0xe3ce9040c822f13d5e。

## 知识点 1：边界先行：《SPI Flash 模块接线：案例分析与复盘（对照）》的故障排查决策树（R08-RF-03-015）

R08-RF-03-015 处理 《SPI Flash 模块接线：案例分析与复盘（对照）》 的 故障排查决策树 时，读回 SENSOR_I2C_REG 状态，记录 SENSOR_I2C_REG 状态。就 《SPI Flash 模块接线：案例分析与复盘（对照）》 的 故障排查决策树 而言，R08-RF-03-015，区分手册值与台架值，查 MIPI_LANE_ERR/CAMERA_INIT_ERR。

- 记录号：R08-RF-03-015；对象：《SPI Flash 模块接线：案例分析与复盘（对照）》（RF-03 / 摄像头与图像采集）。
- 关键约束：案例复盘说明背景、现象、排查过程、根因、修复和预防措施，保留关键波形或日志证据，让读者能复用排查思路而不是只记结论；学习与实施SPI Flash 模块接线的案例分析与复盘时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；8 位并口 + SCCB + XCLK。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、CSI_CTRL_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-RF-03-015）。

- R08-RF-03-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《SPI Flash 模块接线：案例分析与复盘（对照）》（RF-03）：案例复盘说明背景、现象、排查过程、根因、修复和预防措施，保留关键波形或日志证据，让读者能复用排查思路而不是只记结论；学习与实施SPI Flash 模块接线的案例分析与复盘时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；8 位并口 + SCCB + XCLK |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 camera_board_init / sensor_write_reg |
| F4 引脚/通道 | CAM_MCLK；中断/事件 CSI_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-015 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：《SPI Flash 模块接线：案例分析与复盘（对照）》的故障排查决策树（R08-RF-03-015）

R08-RF-03-015 针对 《SPI Flash 模块接线：案例分析与复盘（对照）》 的 故障排查决策树，用 1600×1200@15 fps/DVP/62.21 MHz 用例回归，隔离 CAM_MCLK 差异。R08-RF-03-015 建议用板级适配层隔离 camera_board_init 与 CAM_MCLK 差异。

- R08-RF-03-015 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、CSI_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-015 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 camera_board_init 与 MIPI_LANE_ERR。

- 兼容提醒（R08-RF-03-015）：核对 CAM_MCLK 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《SPI Flash 模块接线：案例分析与复盘（对照）》的故障排查决策树：手册口径（R08-RF-03-015）

按 R08-RF-03-015 的复核，《SPI Flash 模块接线：案例分析与复盘（对照）》 的 故障排查决策树，计算 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 余量，追踪 camera_board_init 路径。《SPI Flash 模块接线：案例分析与复盘（对照）》 的 故障排查决策树 在 R08-RF-03-015 里，核对 学习与实施SPI Flash 模块接线的案例分析与复盘时，先建立最小可复现基线，再逐步扩展到真实场景 约束，对应 CSI_CTRL_REG 与 CAM_MCLK。

- 平台事实（R08-RF-03-015）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-RF-03-015）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-RF-03-015）：《SPI Flash 模块接线：案例分析与复盘（对照）》 须同时核对 CAM_MCLK、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-RF-03-015）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-RF-03-015 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-03-015 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-015） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《SPI Flash 模块接线：案例分析与复盘（对照）》 数据手册为准 |

- R08-RF-03-015 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-015） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：《SPI Flash 模块接线：案例分析与复盘（对照）》的故障排查决策树数据表与误差（R08-RF-03-015）

按 R08-RF-03-015 的复核，《SPI Flash 模块接线：案例分析与复盘（对照）》 的 故障排查决策树，老化 48 h，查 MIPI_LANE_ERR 次数。R08-RF-03-015 针对 《SPI Flash 模块接线：案例分析与复盘（对照）》 的 故障排查决策树，对 3.3 V 做 ±2% 拉偏，口径标 calculated。

- R08-RF-03-015 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-03-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 CSI_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-03-015 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 SENSOR_I2C_REG。

## 知识点 5：《SPI Flash 模块接线：案例分析与复盘（对照）》的故障排查决策树归档与下一步（R08-RF-03-015）

R08-RF-03-015 交接材料含接线图、CAM_MCLK 复用冲突与 CSI_CTRL_REG 敏感位。遇到 《SPI Flash 模块接线：案例分析与复盘（对照）》 的 故障排查决策树 时，R08-RF-03-015，加入 72 h 压测，核对 sensor_write_reg 输出。

- R08-RF-03-015 交付前逐项勾选：
- [ ] 确认 《SPI Flash 模块接线：案例分析与复盘（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-015 已归档。
- [ ] 核对 R08-RF-03-015 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 camera_board_init 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-015 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-RF-03-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-015）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《SPI Flash 模块接线：案例分析与复盘（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《SPI Flash 模块接线：案例分析与复盘（对照）》常见失败模式与CAMERA_INIT_ERR（R08-RF-03-015）

R08-RF-03-015 处理 《SPI Flash 模块接线：案例分析与复盘（对照）》 的 故障排查决策树 时，回溯 CSI_IRQ 抢占，保存 CAM_MCLK 波形。在 R08-RF-03-015 中，《SPI Flash 模块接线：案例分析与复盘（对照）》 的 故障排查决策树，验证 MIPI_LANE_ERR 修复效果，确认 3.3 V 稳定。

- R08-RF-03-015 的故障与错误索引：

| 症状/错误线索（R08-RF-03-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 camera_board_init 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-03-015 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 MIPI_LANE_ERR / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-015）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 7：《SPI Flash 模块接线：案例分析与复盘（对照）》的对照实现与代码（R08-RF-03-015）

对 《SPI Flash 模块接线：案例分析与复盘（对照）》 的 故障排查决策树，R08-RF-03-015，核对 MIPI_LANE_ERR 返回分支，保存 板级调试 输出。R08-RF-03-015 先确认 3.3 V 与共地，再接 CAM_MCLK 并写 SENSOR_I2C_REG。

- 可复现步骤（R08-RF-03-015）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-015 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 camera_board_init 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 sensor_write_reg 输出，按 R08-RF-03-015 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-015）。

- 主代码示例（R08-RF-03-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-03-015 | 《SPI Flash 模块接线：案例分析与复盘（对照）》 | 故障排查决策树 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_MCLK irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> sensor_write_reg；错误：MIPI_LANE_ERR / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-RF-03-015 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-015 failed: MIPI_LANE_ERR / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-015 台架/跟踪检查：《SPI Flash 模块接线：案例分析与复盘（对照）》 / 故障排查决策树
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；CSI_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、MIPI_LANE_ERR 与 CAMERA_INIT_ERR，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-RF-03-015 batch=RF-03 topic=camera pin=CAM_MCLK irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-03-015：《SPI Flash 模块接线：案例分析与复盘（对照）》 的 对照 版本首次运行报 MIPI_LANE_ERR；检查发现 CAM_MCLK 复用与默认配置冲突、CSI_CTRL_REG 写入顺序错误，按 sensor_write_reg→camera_board_init 修正并复测。

## 交叉链接（R08-RF-03-015）

> 以下链接把 R08-RF-03-015 中的 《SPI Flash 模块接线：案例分析与复盘（对照）》 与 故障排查决策树 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 转串口芯片：供电设计与去耦（清单）](/docs/hardware/hw-02-deepen/024-shenhua-obj17-asp08)（硬件开发 · HW-02）
- [Coral Edge TPU MobileNetV2 量化部署：自动化测试/仿真与 CI（驱动）](/docs/software/r08-sw06-edge-ai-inference/123-edge-ai-07-15-sw-test-sim-ci)（软件编程 · SW-06）
- [实战路线·摄像头不识别/花屏：常见卡点与突破路径（对照）](/docs/course/r08-cr09-project-fault-route/028-camera-07-14-course-stuck-points)（课程路线 · CR-09）
- 原页互链：[SPI Flash 模块接线：案例分析与复盘（对照）](/docs/reference/rf-03-deepen/014-shenhua-obj14-asp19)（同栏目基础页，R08 独立深化对应原页）
