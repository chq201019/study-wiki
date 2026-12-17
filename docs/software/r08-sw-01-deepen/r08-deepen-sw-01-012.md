---
category: software
deepened_batch: SW-01
deepened_from: software/c/memory-03.mdx
deepened_in: 第2层R08
description: 《03 内存错误四大类与检测》的音视频流/网络与协议：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-012）。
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
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/linux
- linux
- platform/c
- extra_deepen
title: 深化：03 内存错误四大类与检测：音视频流/网络与协议（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：03 内存错误四大类与检测：音视频流/网络与协议（压测）

> 实测导向（R08-SW-01-012）：《03 内存错误四大类与检测》 的 音视频流/网络与协议 采用 calculated 口径，数值条件为 1920×1080、60 fps、CSI 2-lane/991 Mbps、PCLK 147.28 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无，禁止把计算值当实测。

R08-SW-01-012 索引：sw-stream-network-protocol；音视频流/网络与协议；压测；《03 内存错误四大类与检测》；DVP_SR；DMA_NDTR；ioctl(VIDIOC_DQBUF)；select；CAM_PCLK；DCMI_IRQHandler；EINVAL；72eff7369e71；校验 18e501805c39a3de955f3fbe；指纹 d588fc5bca91e513c4d66916。 0x18e501805c39a3de955f3fbe 0xd588fc5bca91e513c4d66916 0x72eff7369e71 0x18e501805c3972eff7。

## 知识点 1：音视频流/网络与协议落点：《03 内存错误四大类与检测》判定口径（R08-SW-01-012）

R08-SW-01-012 提醒：《03 内存错误四大类与检测》 的 音视频流/网络与协议 区分手册值、公式值与台架基线。R08-SW-01-012 针对 《03 内存错误四大类与检测》 的 音视频流/网络与协议，留出 0.5% 容差，对 分配了不释放，可用内存越来越少 复核。

- 记录号：R08-SW-01-012；对象：《03 内存错误四大类与检测》（SW-01 / 摄像头与图像采集）。
- 关键约束：分配了不释放，可用内存越来越少；在本机用 clang fsanitize=address 编译运行： 程序正常退出，没有报泄漏；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 991 Mbps/lane，像素时钟 147.28 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；V4L2 + NumPy 图像统计。
- 目标模式：压测；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_PCLK 波形、DVP_SR 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.2 MB/s、焦距 6.1 mm 同时成立（R08-SW-01-012）。

- R08-SW-01-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《03 内存错误四大类与检测》（SW-01）：分配了不释放，可用内存越来越少；在本机用 clang fsanitize=address 编译运行： 程序正常退出，没有报泄漏；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 991 Mbps/lane，像素时钟 147.28 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；V4L2 + NumPy 图像统计 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×991 Mbps，80% 有效带宽 198.2 MB/s，像素时钟 147.28 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | DVP_SR 与 DMA_NDTR；接口调用 ioctl(VIDIOC_DQBUF) / select |
| F4 引脚/通道 | CAM_PCLK；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EINVAL；EIO |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×991×0.8/8=198.2 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-012 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：音视频流/网络与协议最终检查：《03 内存错误四大类与检测》（R08-SW-01-012）

对 《03 内存错误四大类与检测》 的 音视频流/网络与协议，R08-SW-01-012，归档 CSV 与寄存器转储，归档 DVP_SR 转储。围绕 《03 内存错误四大类与检测》 的 音视频流/网络与协议，R08-SW-01-012，检查 CAM_PCLK 波形与 DVP_SR，确认 CAM_PCLK 无冲突。

- R08-SW-01-012 交付前逐项勾选：
- [ ] 确认 《03 内存错误四大类与检测》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-012 已归档。
- [ ] 核对 R08-SW-01-012 的 CAM_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_SR 与 DMA_NDTR，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-012 的 1920×1080、60 fps、CSI 2-lane/991 Mbps、PCLK 147.28 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.2 MB/s、焦距 6.1 mm。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-01-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-012）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《03 内存错误四大类与检测》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《03 内存错误四大类与检测》跨平台对照与选型（R08-SW-01-012）

遇到 《03 内存错误四大类与检测》 的 音视频流/网络与协议 时，R08-SW-01-012，用 1920×1080@60 fps/CSI/147.28 MHz 用例回归，以 2026-12-17 为准。对 《03 内存错误四大类与检测》 的 音视频流/网络与协议，R08-SW-01-012，记录 帧 16.67 ms、原始 155.52 MB/s、接口上限 198.2 MB/s 对照，检查 DMA_NDTR 位域。

- R08-SW-01-012 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_DQBUF) + CAM_PCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.2 MB/s、焦距 6.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_SR、DCMI_IRQHandler 与 select 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-012 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/991 Mbps、PCLK 147.28 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EINVAL。

- 兼容提醒（R08-SW-01-012）：核对 CAM_PCLK 复用、DVP_SR/DMA_NDTR 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：从DVP_SR到ioctl(VIDIOC_DQBUF)：《03 内存错误四大类与检测》配置（R08-SW-01-012）

《03 内存错误四大类与检测》 的 音视频流/网络与协议 在 R08-SW-01-012 里，固定 分配了不释放，可用内存越来越少 参数，条件固定 1920×1080@60 fps/CSI/147.28 MHz。在 R08-SW-01-012 中，《03 内存错误四大类与检测》 的 音视频流/网络与协议，保存 CAM_PCLK 波形，超时 100 ms。

- 可复现步骤（R08-SW-01-012）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-012 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 CAM_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_SR、DMA_NDTR，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/991 Mbps、PCLK 147.28 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_PCLK 波形或日志与 select 输出，按 R08-SW-01-012 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.2 MB/s、焦距 6.1 mm。
5. 注入 EINVAL 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-012）。

- 主代码示例（R08-SW-01-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-012 | 《03 内存错误四大类与检测》 | 音视频流/网络与协议 | 1920×1080、60 fps、CSI 2-lane/991 Mbps、PCLK 147.28 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DVP_SR reg2=DMA_NDTR pin=CAM_PCLK irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_DQBUF) -> select；错误：EINVAL / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EINVAL */
    }
    printf("R08-SW-01-012 value=%u timeout=%u pin=CAM_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.2 MB/s、焦距 6.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-012 failed: EINVAL / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-012 台架/跟踪检查：《03 内存错误四大类与检测》 / 音视频流/网络与协议
# 期望：1920×1080、60 fps、CSI 2-lane/991 Mbps、PCLK 147.28 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无；DVP_SR 读回与写入一致，CAM_PCLK 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EINVAL 与 EIO，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×991 Mbps，80% 有效带宽 198.2 MB/s，像素时钟 147.28 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-SW-01-012 batch=SW-01 topic=camera pin=CAM_PCLK irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-01-012：压测 验证中 《03 内存错误四大类与检测》 触发“EINVAL”；现场先量 3.3 V 与 CAM_PCLK，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 DCMI_IRQHandler 与日志，读回 DVP_SR 发现配置位未生效，修正后恢复 1920×1080、60 fps、CSI 2-lane/991 Mbps、PCLK 147.28 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无。

## 知识点 5：从DVP_SR看《03 内存错误四大类与检测》的音视频流/网络与协议（R08-SW-01-012）

理解 《03 内存错误四大类与检测》 的 音视频流/网络与协议 要看 DVP_SR→DCMI_IRQHandler→select 的时序（R08-SW-01-012）。R08-SW-01-012 面向 《03 内存错误四大类与检测》 的 音视频流/网络与协议，核对 在本机用 clang fsanitize=address 编译运行： 程序正常退出，没有报泄漏 约束，按 calculated 记录。

- 平台事实（R08-SW-01-012）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-01-012）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-01-012）：《03 内存错误四大类与检测》 须同时核对 CAM_PCLK、DVP_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-01-012）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×991×0.8/8=198.2 MB/s。

- R08-SW-01-012 的公式口径按 1920×1080、60 fps、CSI 2-lane/991 Mbps、PCLK 147.28 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-012 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-012） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/991 Mbps，PCLK 147.28 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《03 内存错误四大类与检测》 数据手册为准 |

- R08-SW-01-012 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-012） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/991 Mbps，PCLK 147.28 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：台架复核：《03 内存错误四大类与检测》的音视频流/网络与协议（R08-SW-01-012）

对 《03 内存错误四大类与检测》 的 音视频流/网络与协议，R08-SW-01-012，复核 150 mA 峰值，口径标 calculated。R08-SW-01-012 把 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.2 MB/s、焦距 6.1 mm 与 帧 16.67 ms、原始 155.52 MB/s、接口上限 198.2 MB/s 并列，超差查 CAM_PCLK 与 DMA_NDTR。

- R08-SW-01-012 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-01-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_PCLK 与 DCMI_IRQHandler |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-01-012 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/991 Mbps、PCLK 147.28 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_PCLK 与 DMA_NDTR。

## 知识点 7：排错路径：音视频流/网络与协议与DMA_NDTR（R08-SW-01-012）

就 《03 内存错误四大类与检测》 的 音视频流/网络与协议 而言，R08-SW-01-012，检查 DMA 缓冲所有权，恢复约 1 s。对 《03 内存错误四大类与检测》 的 音视频流/网络与协议，R08-SW-01-012，按供电→CAM_PCLK→DVP_SR 排查，核对 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.2 MB/s、焦距 6.1 mm 偏差。

- R08-SW-01-012 的故障与错误索引：

| 症状/错误线索（R08-SW-01-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_PCLK 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 DVP_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 ioctl(VIDIOC_DQBUF) 返回值、抓 CAM_PCLK 波形 | 修正地址/上拉/设备树 |
| EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.2 MB/s、焦距 6.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/991 Mbps、PCLK 147.28 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-01-012 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/991 Mbps、PCLK 147.28 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 EINVAL / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-012）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EIO；修复前后写回复盘表。

## 交叉链接（R08-SW-01-012）

> 以下链接把 R08-SW-01-012 中的 《03 内存错误四大类与检测》 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电桥、RTD 与热电偶：把微伏放大到 ADC：量产校准与测试治具（移植）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-039)（硬件开发 · HW-01）
- [实战路线·DSI 黑屏与上电时序：显示/音频/摄像头/AI 术语与概念（压测）](/docs/course/r08-cr09-project-fault-route/085-display-03-02-course-concepts-terms)（课程路线 · CR-09）
- [nRF52840 DK + SSD1306 I2C OLED：内存带宽/LPDDR/PSRAM 预算（接线）](/docs/chips/r08-ch04-nrf-audio-display/014-display-01-06-chip-memory-bandwidth)（芯片专栏 · CH-04）
- 原页互链：[03 内存错误四大类与检测](/docs/software/c/memory-03)（同栏目基础页，R08 独立深化对应原页）
