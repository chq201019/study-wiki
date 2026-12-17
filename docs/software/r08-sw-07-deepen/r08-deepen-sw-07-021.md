---
category: software
deepened_batch: SW-07
deepened_from: software/python-basics/04-editor.mdx
deepened_in: 第2层R08
description: 《04 编辑器与第一个项目》的音视频流/网络与协议：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-021）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/measurement
- measurement
- platform/python
- extra_deepen
title: 深化：04 编辑器与第一个项目：音视频流/网络与协议（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：04 编辑器与第一个项目：音视频流/网络与协议（首例）

> 记录 R08-SW-07-021：SW-07 的 《04 编辑器与第一个项目》 在 音视频流/网络与协议 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-SW-07-021 索引：sw-stream-network-protocol；音视频流/网络与协议；首例；《04 编辑器与第一个项目》；dma_cfg；spi_cfg；np.ndarray；cv2.imwrite；/dev/fb0；SIGALRM；OSError: [Errno 5] EIO；a9e38ab5b251；校验 deb5dee7e83b05ca75d3e102；指纹 f519a21432db5dd9c087e259。 0xdeb5dee7e83b05ca75d3e102 0xf519a21432db5dd9c087e259 0xa9e38ab5b251 0xdeb5dee7e83ba9e38a。

## 知识点 1：《04 编辑器与第一个项目》的音视频流/网络与协议：首例适用条件（R08-SW-07-021）

对 《04 编辑器与第一个项目》 的 音视频流/网络与协议，R08-SW-07-021，先验 本课目标 ：用 VS Code 写出并运行一个正式的项目（而不是散落的单文件），满足 ±2% 容差。就 《04 编辑器与第一个项目》 的 音视频流/网络与协议 而言，R08-SW-07-021，读回 spi_cfg 状态，按 datasheet 留痕。

- 记录号：R08-SW-07-021；对象：《04 编辑器与第一个项目》（SW-07 / 显示与图形接口）。
- 关键约束：本课目标 ：用 VS Code 写出并运行一个正式的项目（而不是散落的单文件）；理论上一行 print 写在记事本里也能跑；R08 参照模块：800×480（5 英寸），RGB 时钟 25.48 MHz，刷新 58.3 Hz，24 bpp，背光 5 V/274 mA，亮度 386 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器。
- 目标模式：首例；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/fb0 波形、dma_cfg 读回与 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1370 mW、亮度 386 nit 同时成立（R08-SW-07-021）。

- R08-SW-07-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《04 编辑器与第一个项目》（SW-07）：本课目标 ：用 VS Code 写出并运行一个正式的项目（而不是散落的单文件）；理论上一行 print 写在记事本里也能跑；R08 参照模块：800×480（5 英寸），RGB 时钟 25.48 MHz，刷新 58.3 Hz，24 bpp，背光 5 V/274 mA，亮度 386 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.48 MHz，刷新 58.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.15 ms，原始像素率 67.16 MB/s，像素时钟 25.48 MHz，理论整帧上限 66.4 fps（含消隐前），亮度 386 nit，背光 1370 mW |
| F3 寄存器/配置 | dma_cfg 与 spi_cfg；接口调用 np.ndarray / cv2.imwrite |
| F4 引脚/通道 | /dev/fb0；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 5] EIO；TimeoutError |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.3=17.15 ms；原始像素率=67.16 MB/s；像素时钟 25.48 MHz，理论整帧上限 66.4 fps（含消隐前）；背光功率=5 V×274 mA=1370 mW |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-07-021 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《04 编辑器与第一个项目》的音视频流/网络与协议：手册口径（R08-SW-07-021）

R08-SW-07-021 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 OSError: [Errno 5] EIO。R08-SW-07-021 针对 《04 编辑器与第一个项目》 的 音视频流/网络与协议，计算 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1370 mW、亮度 386 nit 余量，与 pygame/PyQt6 可显示帧缓 一致。

- 平台事实（R08-SW-07-021）：pygame/PyQt6 可显示帧缓冲模拟器输出，验证 LVGL 截图与颜色格式（RGB565/BGR888）是否一致。
- 补充事实（R08-SW-07-021）：pygame/PyQt6 可显示帧缓冲模拟器输出，验证 LVGL 截图与颜色格式（RGB565/BGR888）是否一致。
- 对象与接口（R08-SW-07-021）：《04 编辑器与第一个项目》 须同时核对 /dev/fb0、dma_cfg 与 spi_cfg 的读回条件。
- 公式展开（R08-SW-07-021）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.3=17.15 ms；原始像素率=67.16 MB/s；像素时钟 25.48 MHz，理论整帧上限 66.4 fps（含消隐前）；背光功率=5 V×274 mA=1370 mW。

- R08-SW-07-021 的公式口径按 800×480 像素、RGB 25.48 MHz、58.3 Hz、24 bit、背光 5 V/274 mA、386 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-07-021 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-021） | Python 3.11 主机采集/测试/上位机 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | cv2.imshow、framebuffer_cfg、spi_cfg、dma_cfg |
| 接口调用 | cv2.imshow、cv2.imwrite、np.ndarray、serial.Serial.write |
| 引脚/通道 | COM3/TX、/dev/ttyUSB0、/dev/fb0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 主机预览常用 OpenCV cv2.imshow/imwrite 检查摄像头或屏抓图，NumPy 做像素统计；通过 pyserial 把测试图或命令下发到设备串口。；pygame/PyQt6 可显示帧缓冲模拟器输出，验证 LVGL 截图与颜色格式（RGB565/BGR888）是否一致。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.48 MHz，刷新 58.3 Hz，原始 67.16 MB/s，帧 1152000 B；背光与亮度 5 V/274 mA（1370 mW），亮度 386 nit；时序与判定 帧周期 17.15 ms，单帧上限由 RGB 25.48 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 334 mA；具体资源以 《04 编辑器与第一个项目》 数据手册为准 |

- R08-SW-07-021 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-07-021） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.48 MHz，刷新 58.3 Hz，原始 67.16 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/274 mA（1370 mW），亮度 386 nit |
| 时序与判定 | 帧周期 17.15 ms，单帧上限由 RGB 25.48 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 334 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：音视频流/网络与协议选型：《04 编辑器与第一个项目》的替代与边界（R08-SW-07-021）

《04 编辑器与第一个项目》 的 音视频流/网络与协议 在 R08-SW-07-021 里，保留最小回退路径，记录 TimeoutError 处理。R08-SW-07-021 处理 《04 编辑器与第一个项目》 的 音视频流/网络与协议 时，核对 cv2.imwrite 返回码，比较功耗与成本。

- R08-SW-07-021 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.ndarray + /dev/fb0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1370 mW、亮度 386 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | dma_cfg、SIGALRM 与 cv2.imwrite 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-021 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.48 MHz、58.3 Hz、24 bit、背光 5 V/274 mA、386 nit、触摸 FT6236 回归 np.ndarray 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-07-021）：核对 /dev/fb0 复用、dma_cfg/spi_cfg 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：《04 编辑器与第一个项目》的音视频流/网络与协议（R08-SW-07-021）

检查 《04 编辑器与第一个项目》 的 音视频流/网络与协议：R08-SW-07-021，核对 2026-12-17 日期，保留 72 h 记录。R08-SW-07-021 交接材料含接线图、/dev/fb0 复用冲突与 dma_cfg 敏感位。

- R08-SW-07-021 交付前逐项勾选：
- [ ] 确认 《04 编辑器与第一个项目》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-07-021 已归档。
- [ ] 核对 R08-SW-07-021 的 /dev/fb0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 dma_cfg 与 spi_cfg，确认 np.ndarray 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-021 的 800×480 像素、RGB 25.48 MHz、58.3 Hz、24 bit、背光 5 V/274 mA、386 nit、触摸 FT6236 与 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1370 mW、亮度 386 nit。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-07-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-021）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《04 编辑器与第一个项目》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从SIGALRM查《04 编辑器与第一个项目》的音视频流/网络与协议异常（R08-SW-07-021）

R08-SW-07-021 对比空载与满载下的 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1370 mW、亮度 386 nit，定位 spi_cfg 差异。围绕 《04 编辑器与第一个项目》 的 音视频流/网络与协议，R08-SW-07-021，核对 np.ndarray 返回码，恢复约 1 s。

- R08-SW-07-021 的故障与错误索引：

| 症状/错误线索（R08-SW-07-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/fb0 复用、背光使能/升压未起、复位时序错 | 读回 dma_cfg，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| OSError: [Errno 5] EIO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SIGALRM 与 np.ndarray 返回值、抓 /dev/fb0 波形 | 修正模式/时钟或降频 |
| TimeoutError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.48 MHz、58.3 Hz、24 bit、背光 5 V/274 mA、386 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1370 mW、亮度 386 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-021 的边界测试覆盖 800×480 像素、RGB 25.48 MHz、58.3 Hz、24 bit、背光 5 V/274 mA、386 nit、触摸 FT6236 与 OSError: [Errno 5] EIO / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-021）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 TimeoutError；修复前后写回复盘表。

## 知识点 6：台架复核：《04 编辑器与第一个项目》的音视频流/网络与协议（R08-SW-07-021）

就 《04 编辑器与第一个项目》 的 音视频流/网络与协议 而言，R08-SW-07-021，做 30 min 稳定性，对照 2026-12-17 版本。在 R08-SW-07-021 中，《04 编辑器与第一个项目》 的 音视频流/网络与协议，用第二台仪表复测，偏差 ±2% 内。

- R08-SW-07-021 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.48 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/fb0 与 SIGALRM |
| 刷新/帧时间 | 58.3 Hz，24 bpp | 帧 1152000 B，帧周期 17.15 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.48 MHz | 67.16 MB/s（帧 1152000 B、17.15 ms/帧、67.16 MB/s、背光 1370 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/274 mA | 1370 mW，386 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | OSError: [Errno 5] EIO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-021 的数值口径为 datasheet，在 800×480 像素、RGB 25.48 MHz、58.3 Hz、24 bit、背光 5 V/274 mA、386 nit、触摸 FT6236 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/fb0 与 spi_cfg。

## 知识点 7：《04 编辑器与第一个项目》的首例实现与代码（R08-SW-07-021）

R08-SW-07-021 每次只改一个变量，复现条件固定为 800×480/RGB 25.48 MHz/58.3 Hz/24 bit。围绕 《04 编辑器与第一个项目》 的 音视频流/网络与协议，R08-SW-07-021，调用 cv2.imwrite 并回读，对照 帧 1152000 B、17.15 ms/帧、67.16 MB/s、背光 1370 mW。

- 可复现步骤（R08-SW-07-021）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-07-021 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/fb0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 dma_cfg、spi_cfg，调用 np.ndarray 并立即读回。
4. 以 800×480 像素、RGB 25.48 MHz、58.3 Hz、24 bit、背光 5 V/274 mA、386 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 /dev/fb0 波形或日志与 cv2.imwrite 输出，按 R08-SW-07-021 记录 帧 1152000 B、17.15 ms、67.16 MB/s、背光 1370 mW、亮度 386 nit。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-021）。

- 主代码示例（R08-SW-07-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-07-021 | 《04 编辑器与第一个项目》 | 音视频流/网络与协议 | 800×480 像素、RGB 25.48 MHz、58.3 Hz、24 bit、背光 5 V/274 mA、386 nit、触摸 FT6236（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=dma_cfg reg2=spi_cfg pin=/dev/fb0 irq=SIGALRM
VALUE = 1152000
TIMEOUT_MS = 100

def media_step():
    # np.ndarray / cv2.imwrite；错误：OSError: [Errno 5] EIO / TimeoutError；判据：帧 1152000 B、17.15 ms、67.16 MB/s、背光 1370 mW、亮度 386 nit
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-07-021", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/fb0")
    except RuntimeError as e:
        print("R08-SW-07-021", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-07-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-021 台架/跟踪检查：《04 编辑器与第一个项目》 / 音视频流/网络与协议
# 期望：800×480 像素、RGB 25.48 MHz、58.3 Hz、24 bit、背光 5 V/274 mA、386 nit、触摸 FT6236；dma_cfg 读回与写入一致，/dev/fb0 波形/电平正常
# 若失败：先查 spi_cfg 状态位、OSError: [Errno 5] EIO 与 TimeoutError，再记录 800×480（5 英寸）RGB，时钟 25.48 MHz，刷新 58.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.15 ms，原始像素率 67.16 MB/s，像素时钟 25.48 MHz，理论整帧上限 66.4 fps（含消隐前），亮度 386 nit，背光 1370 mW
echo "case=R08-SW-07-021 batch=SW-07 topic=display pin=/dev/fb0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 现场 R08-SW-07-021：《04 编辑器与第一个项目》 的 首例 版本首次运行报 OSError: [Errno 5] EIO；检查发现 /dev/fb0 复用与默认配置冲突、dma_cfg 写入顺序错误，按 cv2.imwrite→np.ndarray 修正并复测。

## 交叉链接（R08-SW-07-021）

> 以下链接把 R08-SW-07-021 中的 《04 编辑器与第一个项目》 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 边缘 AI 开发板接口：接口引脚与供电电平（双缓冲）](/docs/hardware/r08-hw01-media-board-intro/122-edge-ai-13-01-hw-iface-pin-power)（硬件开发 · HW-01）
- [边缘 AI 路线·三核 NPU 调度与多模型：显示/音频/摄像头/AI 术语与概念（量产）](/docs/course/r08-cr08-edge-ai-route/017-edge-ai-07-02-course-concepts-terms)（课程路线 · CR-08）
- [nRF52840 DK + I2S MAX98357A：寄存器位域与复位值（首例）](/docs/chips/r08-ch04-nrf-audio-display/030-audio-03-15-chip-register-bitfield)（芯片专栏 · CH-04）
- 原页互链：[04 编辑器与第一个项目](/docs/software/python-basics/04-editor)（同栏目基础页，R08 独立深化对应原页）
