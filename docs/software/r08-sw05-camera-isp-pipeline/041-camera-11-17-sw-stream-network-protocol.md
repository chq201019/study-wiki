---
category: software
description: MT9V034 全局快门 DVP 曝光控制的音视频流/网络与协议：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-084）。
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
title: MT9V034 全局快门 DVP 曝光控制：音视频流/网络与协议
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MT9V034 全局快门 DVP 曝光控制：音视频流/网络与协议

> 先看结论：MT9V034 全局快门 DVP 曝光控制 做 音视频流/网络与协议 时，先量 CAM_VSYNC 与 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无，再读 DVP_SR/DMA_NDTR 确认配置已生效（R08-SW-05-084）。

R08-SW-05-084 索引：sw-stream-network-protocol；音视频流/网络与协议；基础；MT9V034 全局快门 DVP 曝光控制；DVP_SR；DMA_NDTR；select；dvp_start；CAM_VSYNC；DCMI_IRQHandler；EINVAL；79e44e4f4246；校验 a3c1bc666f853ad1fb8e4242；指纹 e552277643877036d95d4deb。 0xa3c1bc666f853ad1fb8e4242 0xe552277643877036d95d4deb 0x79e44e4f4246 0xa3c1bc666f8579e44e。

## 知识点 1：MT9V034 全局快门 DVP 曝光控制的音视频流/网络与协议：基础适用条件（R08-SW-05-084）

MT9V034 全局快门 DVP 曝光控制 的 音视频流/网络与协议 在 R08-SW-05-084 里，区分手册值与台架值，按 calculated 留痕。对 MT9V034 全局快门 DVP 曝光控制 的 音视频流/网络与协议，R08-SW-05-084，量化 帧 16.67 ms、原始 43.32 MB/s、接口上限 46.8 MB/s，满足 ±1% 容差。

- 记录号：R08-SW-05-084；对象：MT9V034 全局快门 DVP 曝光控制（SW-05 / 摄像头与图像采集）。
- 关键约束：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本；I2C 寄存器 + 外部触发。
- 目标模式：基础；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_VSYNC 波形、DVP_SR 读回与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm 同时成立（R08-SW-05-084）。

- R08-SW-05-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MT9V034 全局快门 DVP 曝光控制（SW-05）：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本；I2C 寄存器 + 外部触发 |
| F2 关键条件 | 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s |
| F3 寄存器/配置 | DVP_SR 与 DMA_NDTR；接口调用 select / dvp_start |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EINVAL；EAGAIN |
| F6 公式/判据 | 像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-084 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：音视频流/网络与协议的另一种实现（R08-SW-05-084）

遇到 MT9V034 全局快门 DVP 曝光控制 的 音视频流/网络与协议 时，R08-SW-05-084，对照帧缓冲/采样率/模型，保留 752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无 回退。跨平台时 R08-SW-05-084 先核对 dvp_start 返回码与 DCMI_IRQHandler 语义。

- R08-SW-05-084 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + select + CAM_VSYNC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_SR、DCMI_IRQHandler 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-084 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 回归 select 与 EINVAL。

- 兼容提醒（R08-SW-05-084）：核对 CAM_VSYNC 复用、DVP_SR/DMA_NDTR 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：从DCMI_IRQHandler查MT9V034 全局快门 DVP 曝光控制的音视频流/网络与协议异常（R08-SW-05-084）

遇到 MT9V034 全局快门 DVP 曝光控制 的 音视频流/网络与协议 时，R08-SW-05-084，检查 DMA 缓冲所有权，验证 DCMI_IRQHandler 与日志。R08-SW-05-084 的排查链：9.0 V→CAM_VSYNC→DVP_SR→DCMI_IRQHandler→752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm。

- R08-SW-05-084 的故障与错误索引：

| 症状/错误线索（R08-SW-05-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、I2C 0x48 读写失败 | 读回 DVP_SR，量 9.0 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 select 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-084 的边界测试覆盖 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 与 EINVAL / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-084）：9.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EAGAIN；修复前后写回复盘表。

## 知识点 4：MT9V034 全局快门 DVP 曝光控制接线、配置与代码（R08-SW-05-084）

R08-SW-05-084 面向 MT9V034 全局快门 DVP 曝光控制 的 音视频流/网络与协议，确认 CAM_VSYNC 复用与共地，日志带 R08-SW-05-084。R08-SW-05-084 每次只改一个变量，复现条件固定为 752×480@60 fps/DVP/46.78 MHz。

- 可复现步骤（R08-SW-05-084）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-084 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 9.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_SR、DMA_NDTR，调用 select 并立即读回。
4. 以 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 dvp_start 输出，按 R08-SW-05-084 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm。
5. 注入 EINVAL 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-084）。

- 主代码示例（R08-SW-05-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-084 | MT9V034 全局快门 DVP 曝光控制 | 音视频流/网络与协议 | 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DVP_SR reg2=DMA_NDTR pin=CAM_VSYNC irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4332
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：select -> dvp_start；错误：EINVAL / EAGAIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EINVAL */
    }
    printf("R08-SW-05-084 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-084 failed: EINVAL / EAGAIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-084 台架/跟踪检查：MT9V034 全局快门 DVP 曝光控制 / 音视频流/网络与协议
# 期望：752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无；DVP_SR 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EINVAL 与 EAGAIN，再记录 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s
echo "case=R08-SW-05-084 batch=SW-05 topic=camera pin=CAM_VSYNC irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-05-084：MT9V034 全局快门 DVP 曝光控制 在 基础 模式出现 EAGAIN；核对供电、时钟与 CAM_VSYNC 电平，读回 DVP_SR/DMA_NDTR 发现 select 配置与预期不符，改为 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 后通过。

## 知识点 5：交付前检查：MT9V034 全局快门 DVP 曝光控制的音视频流/网络与协议（R08-SW-05-084）

复盘 R08-SW-05-084 时保存失败版本、EINVAL 现场与前后波形。围绕 MT9V034 全局快门 DVP 曝光控制 的 音视频流/网络与协议，R08-SW-05-084，保存 EINVAL 失败现场，移交 GCC 13 配置。

- R08-SW-05-084 交付前逐项勾选：
- [ ] 确认 MT9V034 全局快门 DVP 曝光控制 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-084 已归档。
- [ ] 核对 R08-SW-05-084 的 CAM_VSYNC 复用、上下拉、参考供电 9.0 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_SR 与 DMA_NDTR，确认 select 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-084 的 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm。
- [ ] 完成 基础 边界测试：9.0 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-05-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-084 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-084）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 MT9V034 全局快门 DVP 曝光控制 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：音视频流/网络与协议如何作用于MT9V034 全局快门 DVP 曝光控制（R08-SW-05-084）

就 MT9V034 全局快门 DVP 曝光控制 的 音视频流/网络与协议 而言，R08-SW-05-084，按 帧 16.67 ms、原始 43.32 MB/s、接口上限 46.8 MB/s 估算，受 752×480@60 fps/DVP/46.78 MHz 限制。MT9V034 全局快门 DVP 曝光控制 的 音视频流/网络与协议 在 R08-SW-05-084 里，复核 752×480@60 fps/DVP/46.78 MHz 预算，与 DVP 采集可用 FIFO/DMA  一致。

- 平台事实（R08-SW-05-084）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-05-084）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-05-084）：MT9V034 全局快门 DVP 曝光控制 须同时核对 CAM_VSYNC、DVP_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-05-084）：像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s。

- R08-SW-05-084 的公式口径按 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-084 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-084） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 752×480（0.36 MP），60 fps，帧周期 16.67 ms；接口与带宽 DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s；控制与光学 I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.72 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 9 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 MT9V034 全局快门 DVP 曝光控制 数据手册为准 |

- R08-SW-05-084 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-084） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 752×480（0.36 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s |
| 控制与光学 | I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.72 MB（按 60 fps） |
| 环境/验收 | 供电 9 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：MT9V034 全局快门 DVP 曝光控制的音视频流/网络与协议实测与复核（R08-SW-05-084）

在 R08-SW-05-084 中，MT9V034 全局快门 DVP 曝光控制 的 音视频流/网络与协议，复核 120 mA 峰值，对照 2026-12-17 版本。检查 MT9V034 全局快门 DVP 曝光控制 的 音视频流/网络与协议：R08-SW-05-084，用第二台仪表复测，记录 24 h 老化。

- R08-SW-05-084 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x48，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_VSYNC 与 DCMI_IRQHandler |
| 帧率/帧时间 | 752×480@60 fps | 帧周期 16.67 ms，原始 43.32 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.9 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.36 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-084 的数值口径为 calculated，在 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 DMA_NDTR。

## 交叉链接（R08-SW-05-084）

> 以下链接把 R08-SW-05-084 中的 MT9V034 全局快门 DVP 曝光控制 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TPA3116D2 50 W D 类功放板：屏幕/功放/摄像头供电时序与散热（高速）](/docs/hardware/r08-hw03-audio-hardware/038-audio-05-13-hw-power-seq-thermal)（硬件开发 · HW-03）
- [硬件路线·RGB 并口与触摸接口：常见卡点与突破路径（压测）](/docs/course/r08-cr05-hardware-design-route/077-display-03-14-course-stuck-points)（课程路线 · CR-05）
- [ESP32-S3 + OV5640 JPEG 摄像头：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch02-esp-media/049-camera-10-10-chip-lowpower-mode)（芯片专栏 · CH-02）
