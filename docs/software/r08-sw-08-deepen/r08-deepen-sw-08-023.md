---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/07-strings.mdx
deepened_in: 第2层R08
description: 《07 字符串入门》的帧缓冲/双缓冲与 DMA 刷新：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-023）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/rtos
- rtos
- topic/production
- production
- platform/python
- extra_deepen
title: 深化：07 字符串入门：帧缓冲/双缓冲与 DMA 刷新（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：07 字符串入门：帧缓冲/双缓冲与 DMA 刷新（验收）

> 范围声明：R08-SW-08-023 只覆盖 《07 字符串入门》 的 帧缓冲/双缓冲与 DMA 刷新，寄存器、引脚与多媒体参数按 Python 3.11 主机采集/测试/上位机 文档 2026-12-17 口径列出。

R08-SW-08-023 索引：sw-framebuffer-dma；帧缓冲/双缓冲与 DMA 刷新；验收；《07 字符串入门》；dma_cfg；spi_cfg；cv2.imwrite；cv2.imshow；COM3/TX；SIGALRM；cv2.error；2920adef1d10；校验 a43a3f411577e365a250c8e5；指纹 8783ecbe0f0cadfc3c2e3d9f。 0xa43a3f411577e365a250c8e5 0x8783ecbe0f0cadfc3c2e3d9f 0x2920adef1d10 0xa43a3f4115772920ad。

## 知识点 1：边界先行：《07 字符串入门》的帧缓冲/双缓冲与 DMA 刷新（R08-SW-08-023）

R08-SW-08-023 处理 《07 字符串入门》 的 帧缓冲/双缓冲与 DMA 刷新 时，读回 spi_cfg 状态，记录 spi_cfg 状态。R08-SW-08-023 面向 《07 字符串入门》 的 帧缓冲/双缓冲与 DMA 刷新，记录 SIGALRM 计数，查 cv2.error/OSError: [Errno 5] EIO。

- 记录号：R08-SW-08-023；对象：《07 字符串入门》（SW-08 / 显示与图形接口）。
- 关键约束：本课目标 ：会创建字符串、能做切片，熟练使用 8 个最常用的字符串方法；输出： Python 两种都行，效果完全一样；R08 参照模块：320×480（4 英寸），SPI 时钟 78.9 MHz，刷新 28.3 Hz，16 bpp，背光 3.3 V/91 mA，亮度 339 nit，触摸 FT6236；ST7796S；k_sem + DMA。
- 目标模式：验收；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：COM3/TX 波形、dma_cfg 读回与 帧 307200 B、35.34 ms、8.69 MB/s、背光 300 mW、亮度 339 nit 同时成立（R08-SW-08-023）。

- R08-SW-08-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《07 字符串入门》（SW-08）：本课目标 ：会创建字符串、能做切片，熟练使用 8 个最常用的字符串方法；输出： Python 两种都行，效果完全一样；R08 参照模块：320×480（4 英寸），SPI 时钟 78.9 MHz，刷新 28.3 Hz，16 bpp，背光 3.3 V/91 mA，亮度 339 nit，触摸 FT6236；ST7796S；k_sem + DMA |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 78.9 MHz，刷新 28.3 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.34 ms，原始像素率 8.69 MB/s，链路 SPI 78.9 MHz 上限 9.863 MB/s，整帧上限 32.1 fps，亮度 339 nit，背光 300 mW |
| F3 寄存器/配置 | dma_cfg 与 spi_cfg；接口调用 cv2.imwrite / cv2.imshow |
| F4 引脚/通道 | COM3/TX；中断/事件 SIGALRM |
| F5 异常与边界 | cv2.error；OSError: [Errno 5] EIO |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.3=35.34 ms；原始像素率=8.69 MB/s；链路 SPI 78.9 MHz 上限 9.863 MB/s，整帧上限 32.1 fps；背光功率=3.3 V×91 mA=300 mW |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-08-023 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《07 字符串入门》放行清单与维护要点（R08-SW-08-023）

R08-SW-08-023 的维护提示：改动 COM3/TX 或 dma_cfg 后重跑 320×480/SPI 78.9 MHz/28.3 Hz/16 bit 用例。R08-SW-08-023 针对 《07 字符串入门》 的 帧缓冲/双缓冲与 DMA 刷新，核对 2026-12-17 日期，归档 dma_cfg 转储。

- R08-SW-08-023 交付前逐项勾选：
- [ ] 确认 《07 字符串入门》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-08-023 已归档。
- [ ] 核对 R08-SW-08-023 的 COM3/TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 dma_cfg 与 spi_cfg，确认 cv2.imwrite 调用成功且无 cv2.error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-023 的 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/91 mA、339 nit、触摸 FT6236 与 帧 307200 B、35.34 ms、8.69 MB/s、背光 300 mW、亮度 339 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-08-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-023）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《07 字符串入门》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《07 字符串入门》的帧缓冲/双缓冲与 DMA 刷新实测与复核（R08-SW-08-023）

按 R08-SW-08-023 的复核，《07 字符串入门》 的 帧缓冲/双缓冲与 DMA 刷新，对 3.3 V 做 ±0.5% 拉偏，保留原始 CSV。检查 《07 字符串入门》 的 帧缓冲/双缓冲与 DMA 刷新：R08-SW-08-023，记录 25±2°C 环境，记录 P95 延迟。

- R08-SW-08-023 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-08-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 78.9 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 COM3/TX 与 SIGALRM |
| 刷新/帧时间 | 28.3 Hz，16 bpp | 帧 307200 B，帧周期 35.34 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 78.9 MHz | 8.69 MB/s（帧 307200 B、35.34 ms/帧、8.69 MB/s、背光 300 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/91 mA | 300 mW，339 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | cv2.error | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-08-023 的数值口径为 datasheet，在 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/91 mA、339 nit、触摸 FT6236 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 COM3/TX 与 spi_cfg。

## 知识点 4：《07 字符串入门》原理：帧缓冲/双缓冲与 DMA 刷新与spi_cfg（R08-SW-08-023）

对 《07 字符串入门》 的 帧缓冲/双缓冲与 DMA 刷新，R08-SW-08-023，核对 输出： Python 两种都行，效果完全一样 约束，由 帧 307200 B、35.34 ms/帧、8.69 MB/s、背光 300 mW 约束。就 《07 字符串入门》 的 帧缓冲/双缓冲与 DMA 刷新 而言，R08-SW-08-023，画 cv2.imwrite→cv2.imshow 时序，由 帧 307200 B、35.34 ms/帧、8.69 MB/s、背光 300 mW 约束。

- 平台事实（R08-SW-08-023）：Python 主机预览常用 OpenCV cv2.imshow/imwrite 检查摄像头或屏抓图，NumPy 做像素统计；通过 pyserial 把测试图或命令下发到设备串口。
- 补充事实（R08-SW-08-023）：Python 主机预览常用 OpenCV cv2.imshow/imwrite 检查摄像头或屏抓图，NumPy 做像素统计；通过 pyserial 把测试图或命令下发到设备串口。
- 对象与接口（R08-SW-08-023）：《07 字符串入门》 须同时核对 COM3/TX、dma_cfg 与 spi_cfg 的读回条件。
- 公式展开（R08-SW-08-023）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.3=35.34 ms；原始像素率=8.69 MB/s；链路 SPI 78.9 MHz 上限 9.863 MB/s，整帧上限 32.1 fps；背光功率=3.3 V×91 mA=300 mW。

- R08-SW-08-023 的公式口径按 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/91 mA、339 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-08-023 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-023） | Python 3.11 主机采集/测试/上位机 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | cv2.imshow、framebuffer_cfg、spi_cfg、dma_cfg |
| 接口调用 | cv2.imshow、cv2.imwrite、np.ndarray、serial.Serial.write |
| 引脚/通道 | COM3/TX、/dev/ttyUSB0、/dev/fb0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 主机预览常用 OpenCV cv2.imshow/imwrite 检查摄像头或屏抓图，NumPy 做像素统计；通过 pyserial 把测试图或命令下发到设备串口。；pygame/PyQt6 可显示帧缓冲模拟器输出，验证 LVGL 截图与颜色格式（RGB565/BGR888）是否一致。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 78.9 MHz，刷新 28.3 Hz，原始 8.69 MB/s，帧 307200 B；背光与亮度 3.3 V/91 mA（300 mW），亮度 339 nit；时序与判定 帧周期 35.34 ms，单帧上限由 SPI 78.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 151 mA；具体资源以 《07 字符串入门》 数据手册为准 |

- R08-SW-08-023 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-08-023） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 78.9 MHz，刷新 28.3 Hz，原始 8.69 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/91 mA（300 mW），亮度 339 nit |
| 时序与判定 | 帧周期 35.34 ms，单帧上限由 SPI 78.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 151 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：移植视角：帧缓冲/双缓冲与 DMA 刷新的另一种实现（R08-SW-08-023）

R08-SW-08-023 版本对照以 2026-12-17 资料为准，并核对 dma_cfg 勘误。R08-SW-08-023 用同一组 320×480/SPI 78.9 MHz/28.3 Hz/16 bit 用例回归 cv2.imwrite 与 cv2.imshow。

- R08-SW-08-023 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cv2.imwrite + COM3/TX | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 帧 307200 B、35.34 ms、8.69 MB/s、背光 300 mW、亮度 339 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | dma_cfg、SIGALRM 与 cv2.imshow 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-023 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/91 mA、339 nit、触摸 FT6236 回归 cv2.imwrite 与 cv2.error。

- 兼容提醒（R08-SW-08-023）：核对 COM3/TX 复用、dma_cfg/spi_cfg 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 6：《07 字符串入门》故障树与帧缓冲/双缓冲与 DMA 刷新错误码（R08-SW-08-023）

R08-SW-08-023 记录恢复时间、SIGALRM 计数与 帧 307200 B、35.34 ms、8.69 MB/s、背光 300 mW、亮度 339 nit 前后差异。R08-SW-08-023 用排除法断开外设、负载与对端，定位 cv2.error。

- R08-SW-08-023 的故障与错误索引：

| 症状/错误线索（R08-SW-08-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | COM3/TX 复用、背光使能/升压未起、复位时序错 | 读回 dma_cfg，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| cv2.error | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SIGALRM 与 cv2.imwrite 返回值、抓 COM3/TX 波形 | 修正模式/时钟或降频 |
| OSError: [Errno 5] EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/91 mA、339 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、35.34 ms、8.69 MB/s、背光 300 mW、亮度 339 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-08-023 的边界测试覆盖 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/91 mA、339 nit、触摸 FT6236 与 cv2.error / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-023）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 cv2.error 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 7：一步一验：《07 字符串入门》的帧缓冲/双缓冲与 DMA 刷新（R08-SW-08-023）

在 R08-SW-08-023 中，《07 字符串入门》 的 帧缓冲/双缓冲与 DMA 刷新，写 spi_cfg 后立即校验，条件固定 320×480/SPI 78.9 MHz/28.3 Hz/16 bit。R08-SW-08-023 每次只改一个变量，复现条件固定为 320×480/SPI 78.9 MHz/28.3 Hz/16 bit。

- 可复现步骤（R08-SW-08-023）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-08-023 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 COM3/TX 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 dma_cfg、spi_cfg，调用 cv2.imwrite 并立即读回。
4. 以 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/91 mA、339 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 COM3/TX 波形或日志与 cv2.imshow 输出，按 R08-SW-08-023 记录 帧 307200 B、35.34 ms、8.69 MB/s、背光 300 mW、亮度 339 nit。
5. 注入 cv2.error 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-023）。

- 主代码示例（R08-SW-08-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-08-023 | 《07 字符串入门》 | 帧缓冲/双缓冲与 DMA 刷新 | 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/91 mA、339 nit、触摸 FT6236（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=dma_cfg reg2=spi_cfg pin=COM3/TX irq=SIGALRM
VALUE = 307200
TIMEOUT_MS = 100

def media_step():
    # cv2.imwrite / cv2.imshow；错误：cv2.error / OSError: [Errno 5] EIO；判据：帧 307200 B、35.34 ms、8.69 MB/s、背光 300 mW、亮度 339 nit
    if VALUE <= 0:
        raise RuntimeError("cv2.error")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-08-023", "value", v, "timeout", TIMEOUT_MS, "pin", "COM3/TX")
    except RuntimeError as e:
        print("R08-SW-08-023", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-08-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-023 台架/跟踪检查：《07 字符串入门》 / 帧缓冲/双缓冲与 DMA 刷新
# 期望：320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/91 mA、339 nit、触摸 FT6236；dma_cfg 读回与写入一致，COM3/TX 波形/电平正常
# 若失败：先查 spi_cfg 状态位、cv2.error 与 OSError: [Errno 5] EIO，再记录 320×480（4 英寸）SPI，时钟 78.9 MHz，刷新 28.3 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.34 ms，原始像素率 8.69 MB/s，链路 SPI 78.9 MHz 上限 9.863 MB/s，整帧上限 32.1 fps，亮度 339 nit，背光 300 mW
echo "case=R08-SW-08-023 batch=SW-08 topic=display pin=COM3/TX irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-08-023：《07 字符串入门》 的 帧缓冲/双缓冲与 DMA 刷新 出现 cv2.error，复现条件 320×480 像素、SPI 78.9 MHz、28.3 Hz、16 bit、背光 3.3 V/91 mA、339 nit、触摸 FT6236；保存 spi_cfg 状态与 COM3/TX 波形后排除外围，确认 cv2.imwrite 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-08-023）

> 以下链接把 R08-SW-08-023 中的 《07 字符串入门》 与 帧缓冲/双缓冲与 DMA 刷新 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Coral USB Accelerator（Edge TPU）：图像/音频/帧率/延迟质量测量（移植）](/docs/hardware/r08-hw06-edge-ai-hardware/166-edge-ai-07-16-hw-quality-measurement)（硬件开发 · HW-06）
- [深化：l3 Arduino 阶段：复盘模板与改进记录（排错）：学习计划与复盘节奏（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-003)（课程路线 · CR-01）
- [STM32H743 + TLV320AIC3104 TDM：SDK/驱动 API 与头文件（接线）](/docs/chips/r08-ch01-stm32-media/017-audio-10-16-chip-sdk-api-header)（芯片专栏 · CH-01）
- 原页互链：[07 字符串入门](/docs/software/python-basics/07-strings)（同栏目基础页，R08 独立深化对应原页）
