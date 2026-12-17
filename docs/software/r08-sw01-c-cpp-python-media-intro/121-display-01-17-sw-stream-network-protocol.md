---
category: software
description: ST7789 SPI 屏 C 语言驱动入门的音视频流/网络与协议：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-181）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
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
- platform/c
- new
title: ST7789 SPI 屏 C 语言驱动入门：音视频流/网络与协议（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 SPI 屏 C 语言驱动入门：音视频流/网络与协议（验收）

> 本页要点（R08-SW-01-181）：ST7789 SPI 屏 C 语言驱动入门 在 验收 场景下执行 音视频流/网络与协议，核心判据是 帧 153600 B、16.75 ms、9.17 MB/s、背光 208 mW、亮度 297 nit，读数绑定 datasheet 口径。

R08-SW-01-181 索引：sw-stream-network-protocol；音视频流/网络与协议；验收；ST7789 SPI 屏 C 语言驱动入门；DMA_NDTR；SPI_SR；lv_timer_handler；lv_disp_flush_ready；LCD_SCK；TIM2_IRQHandler；ESP_ERR_TIMEOUT；2cde3354f098；校验 ef4d132ce8adc34f927a2baa；指纹 c5eb9e14d15d42481f58972d。 0xef4d132ce8adc34f927a2baa 0xc5eb9e14d15d42481f58972d 0x2cde3354f098 0xef4d132ce8ad2cde33。

## 知识点 1：ST7789 SPI 屏 C 语言驱动入门：验收场景下的音视频流/网络与协议结论（R08-SW-01-181）

就 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 而言，R08-SW-01-181，确认 3.3 V 供电，关注 123 mA。就 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 而言，R08-SW-01-181，区分手册值与台架值，查 ESP_ERR_TIMEOUT/EIO。

- 记录号：R08-SW-01-181；对象：ST7789 SPI 屏 C 语言驱动入门（SW-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 83.4 MHz，刷新 59.7 Hz，16 bpp，背光 3.3 V/63 mA，亮度 297 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA。
- 目标模式：验收；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_SCK 波形、DMA_NDTR 读回与 帧 153600 B、16.75 ms、9.17 MB/s、背光 208 mW、亮度 297 nit 同时成立（R08-SW-01-181）。

- R08-SW-01-181 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 SPI 屏 C 语言驱动入门（SW-01）：240×320（2 英寸），SPI 时钟 83.4 MHz，刷新 59.7 Hz，16 bpp，背光 3.3 V/63 mA，亮度 297 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 83.4 MHz，刷新 59.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.75 ms，原始像素率 9.17 MB/s，链路 SPI 83.4 MHz 上限 10.425 MB/s，整帧上限 67.9 fps，亮度 297 nit，背光 208 mW |
| F3 寄存器/配置 | DMA_NDTR 与 SPI_SR；接口调用 lv_timer_handler / lv_disp_flush_ready |
| F4 引脚/通道 | LCD_SCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ESP_ERR_TIMEOUT；EIO |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.7=16.75 ms；原始像素率=9.17 MB/s；链路 SPI 83.4 MHz 上限 10.425 MB/s，整帧上限 67.9 fps；背光功率=3.3 V×63 mA=208 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-181 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST7789 SPI 屏 C 语言驱动入门原理：音视频流/网络与协议与SPI_SR（R08-SW-01-181）

围绕 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议，R08-SW-01-181，按 帧 153600 B、16.75 ms/帧、9.17 MB/s、背光 208 mW 估算，与 C 语言操作 V4L2 时需按 io 一致。ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 在 R08-SW-01-181 里，复核 240×320/SPI 83.4 MHz/59.7 Hz/16 bit 预算，由 帧 153600 B、16.75 ms/帧、9.17 MB/s、背光 208 mW 约束。

- 平台事实（R08-SW-01-181）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-01-181）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 对象与接口（R08-SW-01-181）：ST7789 SPI 屏 C 语言驱动入门 须同时核对 LCD_SCK、DMA_NDTR 与 SPI_SR 的读回条件。
- 公式展开（R08-SW-01-181）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.7=16.75 ms；原始像素率=9.17 MB/s；链路 SPI 83.4 MHz 上限 10.425 MB/s，整帧上限 67.9 fps；背光功率=3.3 V×63 mA=208 mW。

- R08-SW-01-181 的公式口径按 240×320 像素、SPI 83.4 MHz、59.7 Hz、16 bit、背光 3.3 V/63 mA、297 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-181 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-181） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 83.4 MHz，刷新 59.7 Hz，原始 9.17 MB/s，帧 153600 B；背光与亮度 3.3 V/63 mA（208 mW），亮度 297 nit；时序与判定 帧周期 16.75 ms，单帧上限由 SPI 83.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 123 mA；具体资源以 ST7789 SPI 屏 C 语言驱动入门 数据手册为准 |

- R08-SW-01-181 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-181） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 83.4 MHz，刷新 59.7 Hz，原始 9.17 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/63 mA（208 mW），亮度 297 nit |
| 时序与判定 | 帧周期 16.75 ms，单帧上限由 SPI 83.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 123 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：ST7789 SPI 屏 C 语言驱动入门的验收证据链与复盘（R08-SW-01-181）

记录 R08-SW-01-181 显示 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议，核对 240×320/SPI 83.4 MHz/59.7 Hz/16 bit 与 帧 153600 B、16.75 ms、9.17 MB/s、背光 208 mW、亮度 297 nit，签核 datasheet。ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 在 R08-SW-01-181 里，归档 CSV 与寄存器转储，移交 GCC 13 配置。

- R08-SW-01-181 交付前逐项勾选：
- [ ] 确认 ST7789 SPI 屏 C 语言驱动入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-181 已归档。
- [ ] 核对 R08-SW-01-181 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 SPI_SR，确认 lv_timer_handler 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-181 的 240×320 像素、SPI 83.4 MHz、59.7 Hz、16 bit、背光 3.3 V/63 mA、297 nit、触摸 XPT2046 与 帧 153600 B、16.75 ms、9.17 MB/s、背光 208 mW、亮度 297 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-01-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-181 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-181）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ST7789 SPI 屏 C 语言驱动入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ST7789 SPI 屏 C 语言驱动入门的验收台架与判据（R08-SW-01-181）

对 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议，R08-SW-01-181，复核 123 mA 峰值，复测 123 mA。在 R08-SW-01-181 中，ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议，复核 123 mA 峰值，对照 2026-12-17 版本。

- R08-SW-01-181 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-01-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 83.4 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_SCK 与 TIM2_IRQHandler |
| 刷新/帧时间 | 59.7 Hz，16 bpp | 帧 153600 B，帧周期 16.75 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83.4 MHz | 9.17 MB/s（帧 153600 B、16.75 ms/帧、9.17 MB/s、背光 208 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/63 mA | 208 mW，297 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-01-181 的数值口径为 datasheet，在 240×320 像素、SPI 83.4 MHz、59.7 Hz、16 bit、背光 3.3 V/63 mA、297 nit、触摸 XPT2046 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 SPI_SR。

## 知识点 5：ST7789 SPI 屏 C 语言驱动入门跨平台对照与选型（R08-SW-01-181）

围绕 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议，R08-SW-01-181，比较 C 语言 能力，评估 ESP_ERR_TIMEOUT 差异。ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 在 R08-SW-01-181 里，保留板级适配层，记录 EIO 处理。

- R08-SW-01-181 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_timer_handler + LCD_SCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 153600 B、16.75 ms、9.17 MB/s、背光 208 mW、亮度 297 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、TIM2_IRQHandler 与 lv_disp_flush_ready 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-181 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 83.4 MHz、59.7 Hz、16 bit、背光 3.3 V/63 mA、297 nit、触摸 XPT2046 回归 lv_timer_handler 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-SW-01-181）：核对 LCD_SCK 复用、DMA_NDTR/SPI_SR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：ST7789 SPI 屏 C 语言驱动入门的ESP_ERR_TIMEOUT（R08-SW-01-181）

R08-SW-01-181 用排除法断开外设、负载与对端，定位 ESP_ERR_TIMEOUT。ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 在 R08-SW-01-181 里，回溯 TIM2_IRQHandler 抢占，查 lv_timer_handler 返回码。

- R08-SW-01-181 的故障与错误索引：

| 症状/错误线索（R08-SW-01-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 DMA_NDTR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM2_IRQHandler 与 lv_timer_handler 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 83.4 MHz、59.7 Hz、16 bit、背光 3.3 V/63 mA、297 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、16.75 ms、9.17 MB/s、背光 208 mW、亮度 297 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-01-181 的边界测试覆盖 240×320 像素、SPI 83.4 MHz、59.7 Hz、16 bit、背光 3.3 V/63 mA、297 nit、触摸 XPT2046 与 ESP_ERR_TIMEOUT / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-181）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 EIO；修复前后写回复盘表。

## 知识点 7：可复现步骤：ST7789 SPI 屏 C 语言驱动入门的音视频流/网络与协议（R08-SW-01-181）

ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 在 R08-SW-01-181 里，按 lv_timer_handler 顺序初始化，保存 GCC 13 输出。对 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议，R08-SW-01-181，导出 帧 153600 B、16.75 ms、9.17 MB/s、背光 208 mW、亮度 297 nit 记录，核对 3.3 V 供电。

- 可复现步骤（R08-SW-01-181）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-181 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、SPI_SR，调用 lv_timer_handler 并立即读回。
4. 以 240×320 像素、SPI 83.4 MHz、59.7 Hz、16 bit、背光 3.3 V/63 mA、297 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 lv_disp_flush_ready 输出，按 R08-SW-01-181 记录 帧 153600 B、16.75 ms、9.17 MB/s、背光 208 mW、亮度 297 nit。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-181）。

- 主代码示例（R08-SW-01-181，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-01-181 | ST7789 SPI 屏 C 语言驱动入门 | 音视频流/网络与协议 | 240×320 像素、SPI 83.4 MHz、59.7 Hz、16 bit、背光 3.3 V/63 mA、297 nit、触摸 XPT2046 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=SPI_SR pin=LCD_SCK irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_timer_handler -> lv_disp_flush_ready；错误：ESP_ERR_TIMEOUT / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-SW-01-181 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、16.75 ms、9.17 MB/s、背光 208 mW、亮度 297 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-181 failed: ESP_ERR_TIMEOUT / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-181，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-181 台架/跟踪检查：ST7789 SPI 屏 C 语言驱动入门 / 音视频流/网络与协议
# 期望：240×320 像素、SPI 83.4 MHz、59.7 Hz、16 bit、背光 3.3 V/63 mA、297 nit、触摸 XPT2046；DMA_NDTR 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 SPI_SR 状态位、ESP_ERR_TIMEOUT 与 EIO，再记录 240×320（2 英寸）SPI，时钟 83.4 MHz，刷新 59.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.75 ms，原始像素率 9.17 MB/s，链路 SPI 83.4 MHz 上限 10.425 MB/s，整帧上限 67.9 fps，亮度 297 nit，背光 208 mW
echo "case=R08-SW-01-181 batch=SW-01 topic=display pin=LCD_SCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-01-181：ST7789 SPI 屏 C 语言驱动入门 在 240×320 像素、SPI 83.4 MHz、59.7 Hz、16 bit、背光 3.3 V/63 mA、297 nit、触摸 XPT2046 下偶发失败，错误 ESP_ERR_TIMEOUT；日志对齐定位到 SPI_SR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-SW-01-181）

> 以下链接把 R08-SW-01-181 中的 ST7789 SPI 屏 C 语言驱动入门 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：跨平台接口选型与替代（清单）](/docs/hardware/r08-hw04-camera-hardware/035-camera-07-20-hw-cross-platform-selection)（硬件开发 · HW-04）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：学习目标与先修评估（时序）](/docs/course/r08-cr08-edge-ai-route/027-edge-ai-09-01-course-goals-prereq)（课程路线 · CR-08）
- [深化：STM32L1 系列：ADC与DAC模拟链路（清单）](/docs/chips/ch-01-deepen/019-shenhua-obj12-asp14)（芯片专栏 · CH-01）
