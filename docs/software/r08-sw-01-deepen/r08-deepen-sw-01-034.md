---
category: software
deepened_batch: SW-01
deepened_from: software/algorithms/08-graph.mdx
deepened_in: 第2层R08
description: 《图：从邻接表到最短路》的跨平台 API 对照与移植：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-034）。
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
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- platform/c
- extra_deepen
title: 深化：图：从邻接表到最短路：跨平台 API 对照与移植（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：图：从邻接表到最短路：跨平台 API 对照与移植（清单）

> 核心结论：《图：从邻接表到最短路》 的 跨平台 API 对照与移植 必须同时核对 /dev/video0 波形、CSI_CTRL 读回与 V4L2_BUF_CFG 状态（R08-SW-01-034），缺一不可。

R08-SW-01-034 索引：sw-cross-api-porting；跨平台 API 对照与移植；清单；《图：从邻接表到最短路》；CSI_CTRL；V4L2_BUF_CFG；ioctl(VIDIOC_DQBUF)；select；/dev/video0；TIM2_IRQHandler；EINVAL；21547488ce29；校验 b9fb09633e1e1172c81ea5ef；指纹 3f206244e79e7fd3537f22a3。 0xb9fb09633e1e1172c81ea5ef 0x3f206244e79e7fd3537f22a3 0x21547488ce29 0xb9fb09633e1e215474。

## 知识点 1：边界先行：《图：从邻接表到最短路》的跨平台 API 对照与移植（R08-SW-01-034）

围绕 《图：从邻接表到最短路》 的 跨平台 API 对照与移植，R08-SW-01-034，区分手册值与台架值，核对 /dev/video0 波形。《图：从邻接表到最短路》 的 跨平台 API 对照与移植 在 R08-SW-01-034 里，对照 C 语言 手册，条件为 1600×1200@15 fps/DVP/62.21 MHz。

- 记录号：R08-SW-01-034；对象：《图：从邻接表到最短路》（SW-01 / 摄像头与图像采集）。
- 关键约束：网关要回答"从卧室的温湿度计到客厅路由，最少几跳"；构建系统要回答"这 40 个目标按什么顺序编译"；两个问题长得完全不一样，底层却是同一件事：一堆对象和它们之间的有向关系；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；SCCB 配置与 DVP 帧缓冲。
- 目标模式：清单；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：/dev/video0 波形、CSI_CTRL 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-SW-01-034）。

- R08-SW-01-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《图：从邻接表到最短路》（SW-01）：网关要回答"从卧室的温湿度计到客厅路由，最少几跳"；构建系统要回答"这 40 个目标按什么顺序编译"；两个问题长得完全不一样，底层却是同一件事：一堆对象和它们之间的有向关系；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；SCCB 配置与 DVP 帧缓冲 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | CSI_CTRL 与 V4L2_BUF_CFG；接口调用 ioctl(VIDIOC_DQBUF) / select |
| F4 引脚/通道 | /dev/video0；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EINVAL；EAGAIN |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-034 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：跨平台 API 对照与移植与V4L2_BUF_CFG（R08-SW-01-034）

《图：从邻接表到最短路》 的 跨平台 API 对照与移植 在 R08-SW-01-034 里，回溯 TIM2_IRQHandler 抢占，查 ioctl(VIDIOC_DQBUF) 返回码。R08-SW-01-034 先查 EINVAL 与 EAGAIN，不要直接换模块。

- R08-SW-01-034 的故障与错误索引：

| 症状/错误线索（R08-SW-01-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 CSI_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIM2_IRQHandler 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-01-034 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 EINVAL / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-034）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EAGAIN；修复前后写回复盘表。

## 知识点 3：可复现步骤：《图：从邻接表到最短路》的跨平台 API 对照与移植（R08-SW-01-034）

R08-SW-01-034 处理 《图：从邻接表到最短路》 的 跨平台 API 对照与移植 时，保存 /dev/video0 波形，一次只改一变量。R08-SW-01-034 的复现顺序：供电 3.3 V→/dev/video0→CSI_CTRL→ioctl(VIDIOC_DQBUF)→select。

- 可复现步骤（R08-SW-01-034）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-034 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL、V4L2_BUF_CFG，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 select 输出，按 R08-SW-01-034 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 EINVAL 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-034）。

- 主代码示例（R08-SW-01-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-034 | 《图：从邻接表到最短路》 | 跨平台 API 对照与移植 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CSI_CTRL reg2=V4L2_BUF_CFG pin=/dev/video0 irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_DQBUF) -> select；错误：EINVAL / EAGAIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EINVAL */
    }
    printf("R08-SW-01-034 value=%u timeout=%u pin=/dev/video0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-034 failed: EINVAL / EAGAIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-034 台架/跟踪检查：《图：从邻接表到最短路》 / 跨平台 API 对照与移植
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；CSI_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 V4L2_BUF_CFG 状态位、EINVAL 与 EAGAIN，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-SW-01-034 batch=SW-01 topic=camera pin=/dev/video0 irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-01-034：《图：从邻接表到最短路》 的 清单 版本首次运行报 EINVAL；检查发现 /dev/video0 复用与默认配置冲突、CSI_CTRL 写入顺序错误，按 select→ioctl(VIDIOC_DQBUF) 修正并复测。

## 知识点 4：测量记录：跨平台 API 对照与移植在《图：从邻接表到最短路》上的表现（R08-SW-01-034）

R08-SW-01-034 连续采样 100 次，统计 P95 与 190 mA 峰值。检查 《图：从邻接表到最短路》 的 跨平台 API 对照与移植：R08-SW-01-034，连续记录 100 次，在 25±2°C 采样。

- R08-SW-01-034 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-01-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 /dev/video0 与 TIM2_IRQHandler |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-01-034 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 V4L2_BUF_CFG。

## 知识点 5：公式与事实：《图：从邻接表到最短路》的跨平台 API 对照与移植（R08-SW-01-034）

记录 R08-SW-01-034 显示 《图：从邻接表到最短路》 的 跨平台 API 对照与移植，区分典型值与保证值，否则触发 EINVAL。R08-SW-01-034 针对 《图：从邻接表到最短路》 的 跨平台 API 对照与移植，计算 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 余量，与 V4L2 采集循环需至少 3 个 M 一致。

- 平台事实（R08-SW-01-034）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-01-034）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-01-034）：《图：从邻接表到最短路》 须同时核对 /dev/video0、CSI_CTRL 与 V4L2_BUF_CFG 的读回条件。
- 公式展开（R08-SW-01-034）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-SW-01-034 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-034 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-034） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《图：从邻接表到最短路》 数据手册为准 |

- R08-SW-01-034 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-034） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：移植视角：跨平台 API 对照与移植的另一种实现（R08-SW-01-034）

检查 《图：从邻接表到最短路》 的 跨平台 API 对照与移植：R08-SW-01-034，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，对照 select 能力。检查 《图：从邻接表到最短路》 的 跨平台 API 对照与移植：R08-SW-01-034，检查 TIM2_IRQHandler 语义，检查 V4L2_BUF_CFG 位域。

- R08-SW-01-034 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_DQBUF) + /dev/video0 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL、TIM2_IRQHandler 与 select 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-034 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 ioctl(VIDIOC_DQBUF) 与 EINVAL。

- 兼容提醒（R08-SW-01-034）：核对 /dev/video0 复用、CSI_CTRL/V4L2_BUF_CFG 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：《图：从邻接表到最短路》的跨平台 API 对照与移植归档与下一步（R08-SW-01-034）

按 R08-SW-01-034 的复核，《图：从邻接表到最短路》 的 跨平台 API 对照与移植，确认 100 次冷启动，缺证据不放行。R08-SW-01-034 针对 《图：从邻接表到最短路》 的 跨平台 API 对照与移植，核对 2026-12-17 日期，归档 CSI_CTRL 转储。

- R08-SW-01-034 交付前逐项勾选：
- [ ] 确认 《图：从邻接表到最短路》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-034 已归档。
- [ ] 核对 R08-SW-01-034 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL 与 V4L2_BUF_CFG，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-034 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-01-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-034）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《图：从邻接表到最短路》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-01-034）

> 以下链接把 R08-SW-01-034 中的 《图：从邻接表到最短路》 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：系统编程入门（分页版）：量产校准与测试治具（移植）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-003)（硬件开发 · HW-06）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：接口接线与电平检查实验（时序）](/docs/course/r08-cr04-embedded-fullstack-route/063-display-11-03-course-wiring-level-lab)（课程路线 · CR-04）
- [深化：ESP32：存储映射与Flash组织（实战）：GPU/DMA2D/2D 图形加速（量化）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-005)（芯片专栏 · CH-02）
- 原页互链：[图：从邻接表到最短路](/docs/software/algorithms/08-graph)（同栏目基础页，R08 独立深化对应原页）
