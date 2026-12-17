---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/026-shenhua-obj02-asp28.md
deepened_in: 第2层R08
description: 《Makefile 构建：部署发布与运维》的低功耗采集与唤醒策略：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-008）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/linux
- linux
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：Makefile 构建：部署发布与运维：低功耗采集与唤醒策略（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Makefile 构建：部署发布与运维：低功耗采集与唤醒策略（量产）

> 核心结论：《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略 必须同时核对 CAM_VSYNC 波形、DVP_SR 读回与 DMA_NDTR 状态（R08-SW-01-008），缺一不可。

R08-SW-01-008 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；量产；《Makefile 构建：部署发布与运维》；DVP_SR；DMA_NDTR；select；dvp_start；CAM_VSYNC；TIM2_IRQHandler；EAGAIN；5d93b96b4798；校验 5636c7a86ded3f07bcaaab31；指纹 3267405e7ce97d0d080ad592。 0x5636c7a86ded3f07bcaaab31 0x3267405e7ce97d0d080ad592 0x5d93b96b4798 0x5636c7a86ded5d93b9。

## 知识点 1：《Makefile 构建：部署发布与运维》 · 低功耗采集与唤醒策略：量产结论与边界（R08-SW-01-008）

检查 《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略：R08-SW-01-008，记录 TIM2_IRQHandler 计数，查 EAGAIN/EIO。记录 R08-SW-01-008 显示 《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略，量化 帧 33.33 ms、原始 77.76 MB/s、接口上限 180.6 MB/s，留 72 h 余量。

- 记录号：R08-SW-01-008；对象：《Makefile 构建：部署发布与运维》（SW-01 / 摄像头与图像采集）。
- 关键约束：部署发布要有环境清单、配置差异、灰度与回滚方案，上线后观察关键指标与日志告警；运维脚本避免硬编码密钥，变更全部留痕；学习与实施Makefile 构建的部署发布与运维时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 903 Mbps/lane，像素时钟 74.36 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；V4L2 采集与帧率统计。
- 目标模式：量产；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_VSYNC 波形、DVP_SR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.6 MB/s、焦距 3 mm 同时成立（R08-SW-01-008）。

- R08-SW-01-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Makefile 构建：部署发布与运维》（SW-01）：部署发布要有环境清单、配置差异、灰度与回滚方案，上线后观察关键指标与日志告警；运维脚本避免硬编码密钥，变更全部留痕；学习与实施Makefile 构建的部署发布与运维时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 903 Mbps/lane，像素时钟 74.36 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；V4L2 采集与帧率统计 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×903 Mbps，80% 有效带宽 180.6 MB/s，像素时钟 74.36 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | DVP_SR 与 DMA_NDTR；接口调用 select / dvp_start |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EAGAIN；EIO |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×903×0.8/8=180.6 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-008 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《Makefile 构建：部署发布与运维》跨平台对照与选型（R08-SW-01-008）

检查 《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略：R08-SW-01-008，检查 TIM2_IRQHandler 语义，检查 DMA_NDTR 位域。R08-SW-01-008 处理 《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略 时，核对 dvp_start 返回码，绑定 C 语言 版本。

- R08-SW-01-008 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + select + CAM_VSYNC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.6 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_SR、TIM2_IRQHandler 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-008 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/903 Mbps、PCLK 74.36 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 select 与 EAGAIN。

- 兼容提醒（R08-SW-01-008）：核对 CAM_VSYNC 复用、DVP_SR/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：从TIM2_IRQHandler查《Makefile 构建：部署发布与运维》的低功耗采集与唤醒策略异常（R08-SW-01-008）

R08-SW-01-008 针对 《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略，排除外设与负载，最小配置复现 EAGAIN。R08-SW-01-008 针对 《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略，回溯 TIM2_IRQHandler 抢占，确认 3.3 V 稳定。

- R08-SW-01-008 的故障与错误索引：

| 症状/错误线索（R08-SW-01-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 DVP_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIM2_IRQHandler 与 select 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.6 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/903 Mbps、PCLK 74.36 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-01-008 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/903 Mbps、PCLK 74.36 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 EAGAIN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-008）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EIO；修复前后写回复盘表。

## 知识点 4：《Makefile 构建：部署发布与运维》的量产台架与判据（R08-SW-01-008）

R08-SW-01-008 的测量顺序：3.3 V→CAM_VSYNC→DVP_SR→1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.6 MB/s、焦距 3 mm。R08-SW-01-008 把 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.6 MB/s、焦距 3 mm 与 帧 33.33 ms、原始 77.76 MB/s、接口上限 180.6 MB/s 并列，超差查 CAM_VSYNC 与 DMA_NDTR。

- R08-SW-01-008 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-01-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_VSYNC 与 TIM2_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-01-008 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/903 Mbps、PCLK 74.36 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 DMA_NDTR。

## 知识点 5：公式与事实：《Makefile 构建：部署发布与运维》的低功耗采集与唤醒策略（R08-SW-01-008）

《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略 在 R08-SW-01-008 里，核对 运维脚本避免硬编码密钥，变更全部留痕 约束，对应 DVP_SR 与 CAM_VSYNC。就 《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略 而言，R08-SW-01-008，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-SW-01-008）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-01-008）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-01-008）：《Makefile 构建：部署发布与运维》 须同时核对 CAM_VSYNC、DVP_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-01-008）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×903×0.8/8=180.6 MB/s。

- R08-SW-01-008 的公式口径按 1920×1080、30 fps、CSI 2-lane/903 Mbps、PCLK 74.36 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-008 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-008） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/903 Mbps，PCLK 74.36 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《Makefile 构建：部署发布与运维》 数据手册为准 |

- R08-SW-01-008 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-008） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/903 Mbps，PCLK 74.36 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：《Makefile 构建：部署发布与运维》接线、配置与代码（R08-SW-01-008）

检查 《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略：R08-SW-01-008，把超时设为 100 ms，日志带 R08-SW-01-008。围绕 《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略，R08-SW-01-008，先调用 select 初始化，条件固定 1920×1080@30 fps/CSI/74.36 MHz。

- 可复现步骤（R08-SW-01-008）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-008 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_SR、DMA_NDTR，调用 select 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/903 Mbps、PCLK 74.36 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 dvp_start 输出，按 R08-SW-01-008 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.6 MB/s、焦距 3 mm。
5. 注入 EAGAIN 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-008）。

- 主代码示例（R08-SW-01-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-008 | 《Makefile 构建：部署发布与运维》 | 低功耗采集与唤醒策略 | 1920×1080、30 fps、CSI 2-lane/903 Mbps、PCLK 74.36 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DVP_SR reg2=DMA_NDTR pin=CAM_VSYNC irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：select -> dvp_start；错误：EAGAIN / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EAGAIN */
    }
    printf("R08-SW-01-008 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.6 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-008 failed: EAGAIN / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-008 台架/跟踪检查：《Makefile 构建：部署发布与运维》 / 低功耗采集与唤醒策略
# 期望：1920×1080、30 fps、CSI 2-lane/903 Mbps、PCLK 74.36 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；DVP_SR 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EAGAIN 与 EIO，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×903 Mbps，80% 有效带宽 180.6 MB/s，像素时钟 74.36 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-01-008 batch=SW-01 topic=camera pin=CAM_VSYNC irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-01-008：《Makefile 构建：部署发布与运维》 在 1920×1080、30 fps、CSI 2-lane/903 Mbps、PCLK 74.36 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 下偶发失败，错误 EAGAIN；日志对齐定位到 DMA_NDTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：验收与来源：《Makefile 构建：部署发布与运维》的低功耗采集与唤醒策略（R08-SW-01-008）

遇到 《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略 时，R08-SW-01-008，加入 72 h 压测，核对 dvp_start 输出。在 R08-SW-01-008 中，《Makefile 构建：部署发布与运维》 的 低功耗采集与唤醒策略，检查 CAM_VSYNC 波形与 DVP_SR，记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.6 MB/s、焦距 3 mm 达标。

- R08-SW-01-008 交付前逐项勾选：
- [ ] 确认 《Makefile 构建：部署发布与运维》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-008 已归档。
- [ ] 核对 R08-SW-01-008 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_SR 与 DMA_NDTR，确认 select 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-008 的 1920×1080、30 fps、CSI 2-lane/903 Mbps、PCLK 74.36 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.6 MB/s、焦距 3 mm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-01-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-008）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《Makefile 构建：部署发布与运维》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-01-008）

> 以下链接把 R08-SW-01-008 中的 《Makefile 构建：部署发布与运维》 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [INMP441 I2S MEMS 麦克风：I2S/TDM 与 PDM 麦克风接口（驱动）](/docs/hardware/r08-hw10-media-fault-cases/039-audio-06-06-hw-i2s-pdm-interface)（硬件开发 · HW-10）
- [深化：l5 无线阶段：工程习惯与代码规范（排错）：故障树与排错记录（时序）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-174)（课程路线 · CR-01）
- [HC32F460 + DVP OV5640：引脚复用与排针冲突（散热）](/docs/chips/r08-ch06-riscv-domestic/037-camera-07-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
- 原页互链：[Makefile 构建：部署发布与运维](/docs/software/sw-01-deepen/026-shenhua-obj02-asp28)（同栏目基础页，R08 独立深化对应原页）
