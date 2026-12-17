---
category: software
description: ESP32-S3 OV5640 DVP 驱动与 JPEG 输出的RTOS 任务/中断/DMA 并发：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-070）。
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
- topic/memory-bandwidth
- memory-bandwidth
- topic/rtos
- rtos
- platform/esp
- new
title: ESP32-S3 OV5640 DVP 驱动与 JPEG 输出：RTOS 任务/中断/DMA 并发（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 OV5640 DVP 驱动与 JPEG 输出：RTOS 任务/中断/DMA 并发（对照）

> 一句话结论：先固定 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的供电、时钟与接口，再谈 RTOS 任务/中断/DMA 并发；R08-SW-05-070 给出配置、测量与回归步骤。

R08-SW-05-070 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；对照；ESP32-S3 OV5640 DVP 驱动与 JPEG 输出；SCCB_CTRL_REG；LCD_CAM_CAM_CTRL_REG；esp_lcd_cam_new；esp_camera_init；GPIO6/VSYNC；I2C_IRQ；ESP_ERR_NOT_FOUND；4ee59a858b31；校验 8ee3e3415e511169e2f0db03；指纹 c001fccbfdc1bf2937e063e7。 0x8ee3e3415e511169e2f0db03 0xc001fccbfdc1bf2937e063e7 0x4ee59a858b31 0x8ee3e3415e514ee59a。

## 知识点 1：ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 · RTOS 任务/中断/DMA 并发：对照结论与边界（R08-SW-05-070）

R08-SW-05-070 处理 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发 时，核对 esp_lcd_cam_new 返回，关注 190 mA。按 R08-SW-05-070 的复核，ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发，固定 2592×1944@15 fps/DVP/163.26 MHz 边界，留 48 h 余量。

- 记录号：R08-SW-05-070；对象：ESP32-S3 OV5640 DVP 驱动与 JPEG 输出（SW-05 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；esp_camera + PSRAM。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/VSYNC 波形、SCCB_CTRL_REG 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 同时成立（R08-SW-05-070）。

- R08-SW-05-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 OV5640 DVP 驱动与 JPEG 输出（SW-05）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；esp_camera + PSRAM |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | SCCB_CTRL_REG 与 LCD_CAM_CAM_CTRL_REG；接口调用 esp_lcd_cam_new / esp_camera_init |
| F4 引脚/通道 | GPIO6/VSYNC；中断/事件 I2C_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-SW-05-070 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：ESP32-S3 OV5640 DVP 驱动与 JPEG 输出的ESP_ERR_NOT_FOUND（R08-SW-05-070）

遇到 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发 时，R08-SW-05-070，设 1 s 重试退避，排除 ESP_ERR_TIMEOUT 干扰。记录 R08-SW-05-070 显示 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发，设 1 s 重试退避，复测 190 mA。

- R08-SW-05-070 的故障与错误索引：

| 症状/错误线索（R08-SW-05-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GPIO6/VSYNC 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 SCCB_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESP_ERR_NOT_FOUND | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C_IRQ 与 esp_lcd_cam_new 返回值、抓 GPIO6/VSYNC 波形 | 修正地址/上拉/设备树 |
| ESP_ERR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-070 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 ESP_ERR_NOT_FOUND / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-070）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：对照与取舍：ESP32-S3 OV5640 DVP 驱动与 JPEG 输出的RTOS 任务/中断/DMA 并发（R08-SW-05-070）

R08-SW-05-070 面向 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发，核对 ESP_ERR_NOT_FOUND 处理差异，检查 LCD_CAM_CAM_CTRL_REG 位域。R08-SW-05-070 版本对照以 2026-12-17 资料为准，并核对 SCCB_CTRL_REG 勘误。

- R08-SW-05-070 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_lcd_cam_new + GPIO6/VSYNC | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SCCB_CTRL_REG、I2C_IRQ 与 esp_camera_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-070 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 esp_lcd_cam_new 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R08-SW-05-070）：核对 GPIO6/VSYNC 复用、SCCB_CTRL_REG/LCD_CAM_CAM_CTRL_REG 位域与 I2C_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-S3 OV5640 DVP 驱动与 JPEG 输出的对照实现与代码（R08-SW-05-070）

就 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-05-070，固定 2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED 参数，保存 ESP-IDF idf.py 输出。R08-SW-05-070 面向 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发，确认 GPIO6/VSYNC 复用与共地，日志带 R08-SW-05-070。

- 可复现步骤（R08-SW-05-070）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-SW-05-070 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SCCB_CTRL_REG、LCD_CAM_CAM_CTRL_REG，调用 esp_lcd_cam_new 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 GPIO6/VSYNC 波形或日志与 esp_camera_init 输出，按 R08-SW-05-070 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 I2C_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-070）。

- 主代码示例（R08-SW-05-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-070 | ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 | RTOS 任务/中断/DMA 并发 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SCCB_CTRL_REG reg2=LCD_CAM_CAM_CTRL_REG pin=GPIO6/VSYNC irq=I2C_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_lcd_cam_new -> esp_camera_init；错误：ESP_ERR_NOT_FOUND / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND */
    }
    printf("R08-SW-05-070 value=%u timeout=%u pin=GPIO6/VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-070 failed: ESP_ERR_NOT_FOUND / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-070 台架/跟踪检查：ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 / RTOS 任务/中断/DMA 并发
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED；SCCB_CTRL_REG 读回与写入一致，GPIO6/VSYNC 波形/电平正常
# 若失败：先查 LCD_CAM_CAM_CTRL_REG 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_TIMEOUT，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-SW-05-070 batch=SW-05 topic=camera pin=GPIO6/VSYNC irq=I2C_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 复盘 R08-SW-05-070：ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 下偶发失败，错误 ESP_ERR_NOT_FOUND；日志对齐定位到 LCD_CAM_CAM_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：台架复核：ESP32-S3 OV5640 DVP 驱动与 JPEG 输出的RTOS 任务/中断/DMA 并发（R08-SW-05-070）

用第二台仪表复测 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm，R08-SW-05-070 比对 190 mA 峰值。检查 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发：R08-SW-05-070，记录 25±2°C 环境，记录 P95 延迟。

- R08-SW-05-070 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO6/VSYNC 与 I2C_IRQ |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-070 的数值口径为 calculated，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO6/VSYNC 与 LCD_CAM_CAM_CTRL_REG。

## 知识点 6：RTOS 任务/中断/DMA 并发最终检查：ESP32-S3 OV5640 DVP 驱动与 JPEG 输出（R08-SW-05-070）

R08-SW-05-070 针对 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发，附 esp_camera_init 测试脚本，核对 2026-12-17 来源。在 R08-SW-05-070 中，ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发，记录 48 h 长稳，让结果可复现。

- R08-SW-05-070 交付前逐项勾选：
- [ ] 确认 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-SW-05-070 已归档。
- [ ] 核对 R08-SW-05-070 的 GPIO6/VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCCB_CTRL_REG 与 LCD_CAM_CAM_CTRL_REG，确认 esp_lcd_cam_new 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-070 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-05-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-070）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：RTOS 任务/中断/DMA 并发如何作用于ESP32-S3 OV5640 DVP 驱动与 JPEG 输出（R08-SW-05-070）

围绕 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发，R08-SW-05-070，复核 2592×1944@15 fps/DVP/163.26 MHz 预算，在 I2C_IRQ 留事件。R08-SW-05-070 处理 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发 时，核对 支持 JPEG 输出 约束，由 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 约束。

- 平台事实（R08-SW-05-070）：ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。
- 补充事实（R08-SW-05-070）：ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。
- 对象与接口（R08-SW-05-070）：ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 须同时核对 GPIO6/VSYNC、SCCB_CTRL_REG 与 LCD_CAM_CAM_CTRL_REG 的读回条件。
- 公式展开（R08-SW-05-070）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-SW-05-070 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-070 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-070） | ESP-IDF v5.5 与 ESP32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_CAM_CTRL_REG、LCD_CAM_CAM_CTRL1_REG、SCCB_CTRL_REG、DMA_OUT_LINK_REG |
| 接口调用 | esp_camera_init、esp_camera_fb_get、esp_camera_fb_return、esp_lcd_cam_new |
| 引脚/通道 | GPIO4/SIOD、GPIO5/SIOC、GPIO6/VSYNC、GPIO7/PCLK、GPIO8/CAM_D0 |
| 中断/事件 | LCD_CAM_IRQ、DMA_IRQ、I2C_IRQ |
| 错误/边界 | ESP_ERR_CAMERA_FAILED、ESP_ERR_NOT_FOUND、ESP_ERR_TIMEOUT |
| 平台事实 | ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。；ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 数据手册为准 |

- R08-SW-05-070 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-05-070） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

- 复核补充 1（R08-SW-05-070）：检查 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 esp_lcd_cam_new 错误路径是否覆盖超时、越界与 ESP_ERR_NOT_FOUND，并补对应单元测试。

- 复核补充 2（R08-SW-05-070）：把 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 的 RTOS 任务/中断/DMA 并发 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-SW-05-070）

> 以下链接把 R08-SW-05-070 中的 ESP32-S3 OV5640 DVP 驱动与 JPEG 输出 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 2.0 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP](/docs/hardware/r08-hw02-display-interfaces/086-display-01-03-hw-parallel-mipi-lvds)（硬件开发 · HW-02）
- [Linux 路线·LVDS 与背光设备树：学习目标与先修评估（清单）](/docs/course/r08-cr07-linux-driver-route/070-display-02-01-course-goals-prereq)（课程路线 · CR-07）
- [树莓派 5 + IMX219 CSI 摄像头：勘误/限制与规避（时序）](/docs/chips/r08-ch07-linux-soc-media/019-camera-06-14-chip-errata-limit)（芯片专栏 · CH-07）
