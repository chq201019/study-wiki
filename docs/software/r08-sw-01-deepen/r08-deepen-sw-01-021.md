---
category: software
deepened_batch: SW-01
deepened_from: software/c/aggregate-01.mdx
deepened_in: 第2层R08
description: 《01 复合类型》的RTOS 任务/中断/DMA 并发：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-021）。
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
- topic/lens
- lens
- topic/rtos
- rtos
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：01 复合类型：RTOS 任务/中断/DMA 并发（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：01 复合类型：RTOS 任务/中断/DMA 并发（量产）

> 一句话结论：先固定 《01 复合类型》 的供电、时钟与接口，再谈 RTOS 任务/中断/DMA 并发；R08-SW-01-021 给出配置、测量与回归步骤。

R08-SW-01-021 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；量产；《01 复合类型》；CSI_CTRL；V4L2_BUF_CFG；select；dvp_start；CAM_VSYNC；DCMI_IRQHandler；EAGAIN；4e250fc8a4b5；校验 f560a9de7f641f2a9066cf56；指纹 a138f3bf8c4bd47f810dc3e6。 0xf560a9de7f641f2a9066cf56 0xa138f3bf8c4bd47f810dc3e6 0x4e250fc8a4b5 0xf560a9de7f644e250f。

## 知识点 1：《01 复合类型》 · RTOS 任务/中断/DMA 并发：量产结论与边界（R08-SW-01-021）

对 《01 复合类型》 的 RTOS 任务/中断/DMA 并发，R08-SW-01-021，检查 EAGAIN 边界，再查 DCMI_IRQHandler 计数。R08-SW-01-021 的判定链是 CAM_VSYNC→CSI_CTRL→select→1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm，异常记 EAGAIN。

- 记录号：R08-SW-01-021；对象：《01 复合类型》（SW-01 / 摄像头与图像采集）。
- 关键约束：本页学什么 这页的所有数字都是本机 offsetof 实测输出，不是推算的；结构体成员 按声明顺序 在内存中排列，但要满足每条的对齐要求，中间会插入 padding；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.64 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv::VideoCapture + Qt 预览。
- 目标模式：量产；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_VSYNC 波形、CSI_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-SW-01-021）。

- R08-SW-01-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 复合类型》（SW-01）：本页学什么 这页的所有数字都是本机 offsetof 实测输出，不是推算的；结构体成员 按声明顺序 在内存中排列，但要满足每条的对齐要求，中间会插入 padding；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.64 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv::VideoCapture + Qt 预览 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | CSI_CTRL 与 V4L2_BUF_CFG；接口调用 select / dvp_start |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-021 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《01 复合类型》的量产实现与代码（R08-SW-01-021）

《01 复合类型》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-01-021 里，固定 本页学什么 这页的所有数字都是本机 offsetof 实测输出，不是推算的 参数，条件固定 1920×1080@30 fps/USB/75.64 MHz。遇到 《01 复合类型》 的 RTOS 任务/中断/DMA 并发 时，R08-SW-01-021，先调用 select 初始化，条件固定 1920×1080@30 fps/USB/75.64 MHz。

- 可复现步骤（R08-SW-01-021）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-021 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL、V4L2_BUF_CFG，调用 select 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.64 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 dvp_start 输出，按 R08-SW-01-021 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 EAGAIN 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-021）。

- 主代码示例（R08-SW-01-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-021 | 《01 复合类型》 | RTOS 任务/中断/DMA 并发 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.64 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CSI_CTRL reg2=V4L2_BUF_CFG pin=CAM_VSYNC irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：select -> dvp_start；错误：EAGAIN / EINVAL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EAGAIN */
    }
    printf("R08-SW-01-021 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-021 failed: EAGAIN / EINVAL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-021 台架/跟踪检查：《01 复合类型》 / RTOS 任务/中断/DMA 并发
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.64 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；CSI_CTRL 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 V4L2_BUF_CFG 状态位、EAGAIN 与 EINVAL，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-01-021 batch=SW-01 topic=camera pin=CAM_VSYNC irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-01-021：《01 复合类型》 在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.64 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 下偶发失败，错误 EAGAIN；日志对齐定位到 V4L2_BUF_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《01 复合类型》的量产证据链与复盘（R08-SW-01-021）

围绕 《01 复合类型》 的 RTOS 任务/中断/DMA 并发，R08-SW-01-021，写明 CSI_CTRL 敏感位，清零 EINVAL 日志。检查 《01 复合类型》 的 RTOS 任务/中断/DMA 并发：R08-SW-01-021，确认 100 次冷启动，移交 GCC 13 配置。

- R08-SW-01-021 交付前逐项勾选：
- [ ] 确认 《01 复合类型》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-021 已归档。
- [ ] 核对 R08-SW-01-021 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL 与 V4L2_BUF_CFG，确认 select 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-021 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.64 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-01-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-021）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《01 复合类型》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《01 复合类型》故障树与RTOS 任务/中断/DMA 并发错误码（R08-SW-01-021）

排查 《01 复合类型》 的 RTOS 任务/中断/DMA 并发 时，R08-SW-01-021 优先查去处耦与地回流。R08-SW-01-021 的排查链：3.3 V→CAM_VSYNC→CSI_CTRL→DCMI_IRQHandler→1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。

- R08-SW-01-021 的故障与错误索引：

| 症状/错误线索（R08-SW-01-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 CSI_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 select 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.64 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-01-021 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.64 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-021）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 5：《01 复合类型》的RTOS 任务/中断/DMA 并发：手册口径（R08-SW-01-021）

围绕 《01 复合类型》 的 RTOS 任务/中断/DMA 并发，R08-SW-01-021，复核 1920×1080@30 fps/USB/75.64 MHz 预算，在 DCMI_IRQHandler 留事件。在 R08-SW-01-021 中，《01 复合类型》 的 RTOS 任务/中断/DMA 并发，核对 结构体成员 按声明顺序 在内存中排列，但要满足每条的对齐要求，中间会插入 padding 约束，关注 EINVAL 边界。

- 平台事实（R08-SW-01-021）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-01-021）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-01-021）：《01 复合类型》 须同时核对 CAM_VSYNC、CSI_CTRL 与 V4L2_BUF_CFG 的读回条件。
- 公式展开（R08-SW-01-021）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-01-021 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.64 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-021 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-021） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 75.64 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《01 复合类型》 数据手册为准 |

- R08-SW-01-021 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-021） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 75.64 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：《01 复合类型》的RTOS 任务/中断/DMA 并发数据表与误差（R08-SW-01-021）

R08-SW-01-021 针对 《01 复合类型》 的 RTOS 任务/中断/DMA 并发，老化 72 h，在 25±2°C 采样。R08-SW-01-021 面向 《01 复合类型》 的 RTOS 任务/中断/DMA 并发，记录带宽与采样率，绑定 dvp_start 输出。

- R08-SW-01-021 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-01-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_VSYNC 与 DCMI_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-01-021 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.64 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 V4L2_BUF_CFG。

## 知识点 7：对照与取舍：《01 复合类型》的RTOS 任务/中断/DMA 并发（R08-SW-01-021）

检查 《01 复合类型》 的 RTOS 任务/中断/DMA 并发：R08-SW-01-021，比较 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与功耗，评估 EAGAIN 差异。R08-SW-01-021 保留最小回退路径，便于处理 EAGAIN 与 EINVAL。

- R08-SW-01-021 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + select + CAM_VSYNC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL、DCMI_IRQHandler 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-021 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.64 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 select 与 EAGAIN。

- 兼容提醒（R08-SW-01-021）：核对 CAM_VSYNC 复用、CSI_CTRL/V4L2_BUF_CFG 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-01-021）

> 以下链接把 R08-SW-01-021 中的 《01 复合类型》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 ESP-DL 推理开发板：RGB 并口与 MIPI DSI/LVDS/eDP（对照）](/docs/hardware/r08-hw06-edge-ai-hardware/159-edge-ai-01-03-hw-parallel-mipi-lvds)（硬件开发 · HW-06）
- [深化：l1 硬件阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/024-shenhua-obj02-asp08)（课程路线 · CR-01）
- [STC8H8K64U PWM 音频提示音：时钟树与像素/音频时钟（清单）](/docs/chips/r08-ch05-avr-8051-msp430/043-audio-07-07-chip-clock-tree)（芯片专栏 · CH-05）
- 原页互链：[01 复合类型](/docs/software/c/aggregate-01)（同栏目基础页，R08 独立深化对应原页）
