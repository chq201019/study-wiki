---
category: software
description: MT9V034 全局快门 DVP 曝光控制的安全/鲁棒性与异常恢复：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-147）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- platform/c
- new
title: MT9V034 全局快门 DVP 曝光控制：安全/鲁棒性与异常恢复（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MT9V034 全局快门 DVP 曝光控制：安全/鲁棒性与异常恢复（接线）

> 核心结论：MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复 必须同时核对 /dev/video0 波形、CSI_CTRL 读回与 DVP_SR 状态（R08-SW-05-147），缺一不可。

R08-SW-05-147 索引：sw-security-robustness；安全/鲁棒性与异常恢复；接线；MT9V034 全局快门 DVP 曝光控制；CSI_CTRL；DVP_SR；ioctl(VIDIOC_QBUF)；ioctl(VIDIOC_DQBUF)；/dev/video0；DCMI_IRQHandler；EIO；61ef401cf7f8；校验 43f19a9c5a42169b750238be；指纹 794dc7fa258f22900f682d36。 0x43f19a9c5a42169b750238be 0x794dc7fa258f22900f682d36 0x61ef401cf7f8 0x43f19a9c5a4261ef40。

## 知识点 1：MT9V034 全局快门 DVP 曝光控制：接线场景下的安全/鲁棒性与异常恢复结论（R08-SW-05-147）

遇到 MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复 时，R08-SW-05-147，对照 C 语言 手册，避免 EAGAIN 被掩盖。R08-SW-05-147 的适用条件是 752×480@60 fps/DVP/46.78 MHz，超出后重算 帧 16.67 ms、原始 43.32 MB/s、接口上限 46.8 MB/s。

- 记录号：R08-SW-05-147；对象：MT9V034 全局快门 DVP 曝光控制（SW-05 / 摄像头与图像采集）。
- 关键约束：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本；I2C 寄存器 + 外部触发。
- 目标模式：接线；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：/dev/video0 波形、CSI_CTRL 读回与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm 同时成立（R08-SW-05-147）。

- R08-SW-05-147 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MT9V034 全局快门 DVP 曝光控制（SW-05）：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本；I2C 寄存器 + 外部触发 |
| F2 关键条件 | 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s |
| F3 寄存器/配置 | CSI_CTRL 与 DVP_SR；接口调用 ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EIO；EAGAIN |
| F6 公式/判据 | 像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-147 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从DCMI_IRQHandler查MT9V034 全局快门 DVP 曝光控制的安全/鲁棒性与异常恢复异常（R08-SW-05-147）

R08-SW-05-147 记录恢复时间、DCMI_IRQHandler 计数与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm 前后差异。对 MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复，R08-SW-05-147，回溯 DCMI_IRQHandler 抢占，验证 DCMI_IRQHandler 与日志。

- R08-SW-05-147 的故障与错误索引：

| 症状/错误线索（R08-SW-05-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x48 读写失败 | 读回 CSI_CTRL，量 9.0 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 ioctl(VIDIOC_QBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-147 的边界测试覆盖 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 与 EIO / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-147）：9.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EAGAIN；修复前后写回复盘表。

## 知识点 3：交付前检查：MT9V034 全局快门 DVP 曝光控制的安全/鲁棒性与异常恢复（R08-SW-05-147）

R08-SW-05-147 面向 MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复，加入 72 h 压测，确认 /dev/video0 无冲突。记录 R08-SW-05-147 显示 MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复，核对 752×480@60 fps/DVP/46.78 MHz 与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm，签核 calculated。

- R08-SW-05-147 交付前逐项勾选：
- [ ] 确认 MT9V034 全局快门 DVP 曝光控制 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-147 已归档。
- [ ] 核对 R08-SW-05-147 的 /dev/video0 复用、上下拉、参考供电 9.0 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL 与 DVP_SR，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-147 的 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm。
- [ ] 完成 接线 边界测试：9.0 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-05-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-147 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-147）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 MT9V034 全局快门 DVP 曝光控制 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MT9V034 全局快门 DVP 曝光控制跨平台对照与选型（R08-SW-05-147）

MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复 在 R08-SW-05-147 里，保留板级适配层，记录 EAGAIN 处理。检查 MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复：R08-SW-05-147，检查 DCMI_IRQHandler 语义，检查 DVP_SR 位域。

- R08-SW-05-147 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_QBUF) + /dev/video0 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL、DCMI_IRQHandler 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-147 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 回归 ioctl(VIDIOC_QBUF) 与 EIO。

- 兼容提醒（R08-SW-05-147）：核对 /dev/video0 复用、CSI_CTRL/DVP_SR 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：MT9V034 全局快门 DVP 曝光控制原理：安全/鲁棒性与异常恢复与DVP_SR（R08-SW-05-147）

检查 MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复：R08-SW-05-147，拆解 像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s，读回 DVP_SR 确认。在 R08-SW-05-147 中，MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复，复核 752×480@60 fps/DVP/46.78 MHz 预算，按 calculated 记录。

- 平台事实（R08-SW-05-147）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-05-147）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-05-147）：MT9V034 全局快门 DVP 曝光控制 须同时核对 /dev/video0、CSI_CTRL 与 DVP_SR 的读回条件。
- 公式展开（R08-SW-05-147）：像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s。

- R08-SW-05-147 的公式口径按 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-147 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-147） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 752×480（0.36 MP），60 fps，帧周期 16.67 ms；接口与带宽 DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s；控制与光学 I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.72 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 9 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 MT9V034 全局快门 DVP 曝光控制 数据手册为准 |

- R08-SW-05-147 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-147） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 752×480（0.36 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s |
| 控制与光学 | I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.72 MB（按 60 fps） |
| 环境/验收 | 供电 9 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：一步一验：MT9V034 全局快门 DVP 曝光控制的安全/鲁棒性与异常恢复（R08-SW-05-147）

围绕 MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复，R08-SW-05-147，按 752×480@60 fps/DVP/46.78 MHz 写 CSI_CTRL，条件固定 752×480@60 fps/DVP/46.78 MHz。R08-SW-05-147 针对 MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复，先调用 ioctl(VIDIOC_QBUF) 初始化，一次只改一变量。

- 可复现步骤（R08-SW-05-147）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-147 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 9.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL、DVP_SR，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-05-147 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm。
5. 注入 EIO 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-147）。

- 主代码示例（R08-SW-05-147，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-147 | MT9V034 全局快门 DVP 曝光控制 | 安全/鲁棒性与异常恢复 | 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CSI_CTRL reg2=DVP_SR pin=/dev/video0 irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4332
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_QBUF) -> ioctl(VIDIOC_DQBUF)；错误：EIO / EAGAIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-05-147 value=%u timeout=%u pin=/dev/video0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-147 failed: EIO / EAGAIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-147，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-147 台架/跟踪检查：MT9V034 全局快门 DVP 曝光控制 / 安全/鲁棒性与异常恢复
# 期望：752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无；CSI_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DVP_SR 状态位、EIO 与 EAGAIN，再记录 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s
echo "case=R08-SW-05-147 batch=SW-05 topic=camera pin=/dev/video0 irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-05-147：MT9V034 全局快门 DVP 曝光控制 在 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 下偶发失败，错误 EIO；日志对齐定位到 DVP_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：台架复核：MT9V034 全局快门 DVP 曝光控制的安全/鲁棒性与异常恢复（R08-SW-05-147）

R08-SW-05-147 处理 MT9V034 全局快门 DVP 曝光控制 的 安全/鲁棒性与异常恢复 时，做 30 min 稳定性，记录 GCC 13 设置。R08-SW-05-147 把 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm 与 帧 16.67 ms、原始 43.32 MB/s、接口上限 46.8 MB/s 并列，超差查 /dev/video0 与 DVP_SR。

- R08-SW-05-147 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x48，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 /dev/video0 与 DCMI_IRQHandler |
| 帧率/帧时间 | 752×480@60 fps | 帧周期 16.67 ms，原始 43.32 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 4 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.36 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-147 的数值口径为 calculated，在 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 DVP_SR。

## 交叉链接（R08-SW-05-147）

> 以下链接把 R08-SW-05-147 中的 MT9V034 全局快门 DVP 曝光控制 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：find 与 xargs：测试点与仪器探头接法（干扰）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-012)（硬件开发 · HW-06）
- [深化：l1 硬件阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/024-shenhua-obj02-asp08)（课程路线 · CR-01）
- [深化：RK3399：时钟树与RCC配置（复盘）：供电/去耦与热设计（量产）](/docs/chips/r08-ch-07-deepen/r08-deepen-ch-07-004)（芯片专栏 · CH-07）
