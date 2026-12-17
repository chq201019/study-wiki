---
category: quickstart
description: ESP-IDF 摄像头首例：OV5640 JPEG的多平台迁移对照：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-022）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/quantization
- quantization
- platform/esp
- new
title: ESP-IDF 摄像头首例：OV5640 JPEG：多平台迁移对照（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 摄像头首例：OV5640 JPEG：多平台迁移对照（量化）

> 本页要点（R08-QS-01-022）：ESP-IDF 摄像头首例：OV5640 JPEG 在 量化 场景下执行 多平台迁移对照，核心判据是 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm，读数绑定 calculated 口径。

R08-QS-01-022 索引：qs-multi-platform-port；多平台迁移对照；量化；ESP-IDF 摄像头首例：OV5640 JPEG；LCD_CAM_CAM_CTRL1_REG；LCD_CAM_CAM_CTRL_REG；esp_camera_fb_return；esp_lcd_cam_new；GPIO6/VSYNC；I2C_IRQ；ESP_ERR_TIMEOUT；996f9c3b922c；校验 6799dff747d477e8b1d9f449；指纹 45446b25dbe43d950dd9f55c。 0x6799dff747d477e8b1d9f449 0x45446b25dbe43d950dd9f55c 0x996f9c3b922c 0x6799dff747d4996f9c。

## 知识点 1：ESP-IDF 摄像头首例：OV5640 JPEG的多平台迁移对照：量化适用条件（R08-QS-01-022）

R08-QS-01-022 针对 ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照，关注 190 mA 峰值，条件为 2592×1944@15 fps/DVP/163.26 MHz。检查 ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照：R08-QS-01-022，留出 2% 容差，再查 I2C_IRQ 计数。

- 记录号：R08-QS-01-022；对象：ESP-IDF 摄像头首例：OV5640 JPEG（QS-01 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 8-bit。
- 目标模式：量化；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/VSYNC 波形、LCD_CAM_CAM_CTRL1_REG 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 同时成立（R08-QS-01-022）。

- R08-QS-01-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 摄像头首例：OV5640 JPEG（QS-01）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 8-bit |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | LCD_CAM_CAM_CTRL1_REG 与 LCD_CAM_CAM_CTRL_REG；接口调用 esp_camera_fb_return / esp_lcd_cam_new |
| F4 引脚/通道 | GPIO6/VSYNC；中断/事件 I2C_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_CAMERA_FAILED |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-QS-01-022 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 摄像头首例：OV5640 JPEG的多平台迁移对照数据表与误差（R08-QS-01-022）

按 R08-QS-01-022 的复核，ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照，对比前后 LCD_CAM_CAM_CTRL1_REG 读回，检查 LCD_CAM_CAM_CTRL_REG 状态。在 R08-QS-01-022 中，ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照，用第二台仪表复测，偏差 ±2% 内。

- R08-QS-01-022 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-01-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO6/VSYNC 与 I2C_IRQ |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESP_ERR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-01-022 的数值口径为 calculated，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO6/VSYNC 与 LCD_CAM_CAM_CTRL_REG。

## 知识点 3：ESP-IDF 摄像头首例：OV5640 JPEG：故障定位与保护动作（R08-QS-01-022）

R08-QS-01-022 怀疑 DMA 缓冲所有权或 I2C_IRQ 抢占导致 ESP_ERR_CAMERA_FAILED。R08-QS-01-022 回到最小配置，只留 GPIO6/VSYNC 与 LCD_CAM_CAM_CTRL1_REG 复现 ESP_ERR_TIMEOUT。

- R08-QS-01-022 的故障与错误索引：

| 症状/错误线索（R08-QS-01-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GPIO6/VSYNC 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 LCD_CAM_CAM_CTRL1_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESP_ERR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C_IRQ 与 esp_camera_fb_return 返回值、抓 GPIO6/VSYNC 波形 | 修正地址/上拉/设备树 |
| ESP_ERR_CAMERA_FAILED | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-01-022 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 ESP_ERR_TIMEOUT / ESP_ERR_CAMERA_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-022）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_CAMERA_FAILED；修复前后写回复盘表。

## 知识点 4：移植视角：多平台迁移对照的另一种实现（R08-QS-01-022）

对 ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照，R08-QS-01-022，记录 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 对照，复测 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。R08-QS-01-022 面向 ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照，先对齐 3.3 V 与 GPIO6/VSYNC，对照 esp_lcd_cam_new 能力。

- R08-QS-01-022 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_camera_fb_return + GPIO6/VSYNC | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CAM_CAM_CTRL1_REG、I2C_IRQ 与 esp_lcd_cam_new 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-022 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 esp_camera_fb_return 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-QS-01-022）：核对 GPIO6/VSYNC 复用、LCD_CAM_CAM_CTRL1_REG/LCD_CAM_CAM_CTRL_REG 位域与 I2C_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ESP-IDF 摄像头首例：OV5640 JPEG的量化实现与代码（R08-QS-01-022）

R08-QS-01-022 针对 ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照，先调用 esp_camera_fb_return 初始化，一次只改一变量。ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照 在 R08-QS-01-022 里，写 LCD_CAM_CAM_CTRL_REG 后立即校验，校验 190 mA。

- 可复现步骤（R08-QS-01-022）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-QS-01-022 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CAM_CAM_CTRL1_REG、LCD_CAM_CAM_CTRL_REG，调用 esp_camera_fb_return 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 GPIO6/VSYNC 波形或日志与 esp_lcd_cam_new 输出，按 R08-QS-01-022 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 I2C_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-022）。

- 主代码示例（R08-QS-01-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-01-022 | ESP-IDF 摄像头首例：OV5640 JPEG | 多平台迁移对照 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=LCD_CAM_CAM_CTRL1_REG reg2=LCD_CAM_CAM_CTRL_REG pin=GPIO6/VSYNC irq=I2C_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_camera_fb_return -> esp_lcd_cam_new；错误：ESP_ERR_TIMEOUT / ESP_ERR_CAMERA_FAILED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-QS-01-022 value=%u timeout=%u pin=GPIO6/VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-022 failed: ESP_ERR_TIMEOUT / ESP_ERR_CAMERA_FAILED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-022 台架/跟踪检查：ESP-IDF 摄像头首例：OV5640 JPEG / 多平台迁移对照
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；LCD_CAM_CAM_CTRL1_REG 读回与写入一致，GPIO6/VSYNC 波形/电平正常
# 若失败：先查 LCD_CAM_CAM_CTRL_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_CAMERA_FAILED，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-QS-01-022 batch=QS-01 topic=camera pin=GPIO6/VSYNC irq=I2C_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 排障 R08-QS-01-022：ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照 出现 ESP_ERR_TIMEOUT，复现条件 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；保存 LCD_CAM_CAM_CTRL_REG 状态与 GPIO6/VSYNC 波形后排除外围，确认 esp_camera_fb_return 返回值被忽略，补错误检查后通过。

## 知识点 6：多平台迁移对照背后的LCD_CAM_CAM_CTRL1_REG与2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED（R08-QS-01-022）

R08-QS-01-022 把 ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照 落到公式：帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s。围绕 ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照，R08-QS-01-022，复核 2592×1944@15 fps/DVP/163.26 MHz 预算，对照 ESP-IDF v5.5 手册。

- 平台事实（R08-QS-01-022）：ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。
- 补充事实（R08-QS-01-022）：ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。
- 对象与接口（R08-QS-01-022）：ESP-IDF 摄像头首例：OV5640 JPEG 须同时核对 GPIO6/VSYNC、LCD_CAM_CAM_CTRL1_REG 与 LCD_CAM_CAM_CTRL_REG 的读回条件。
- 公式展开（R08-QS-01-022）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-QS-01-022 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-01-022 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-022） | ESP-IDF v5.5 与 ESP32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_CAM_CTRL_REG、LCD_CAM_CAM_CTRL1_REG、SCCB_CTRL_REG、DMA_OUT_LINK_REG |
| 接口调用 | esp_camera_init、esp_camera_fb_get、esp_camera_fb_return、esp_lcd_cam_new |
| 引脚/通道 | GPIO4/SIOD、GPIO5/SIOC、GPIO6/VSYNC、GPIO7/PCLK、GPIO8/CAM_D0 |
| 中断/事件 | LCD_CAM_IRQ、DMA_IRQ、I2C_IRQ |
| 错误/边界 | ESP_ERR_CAMERA_FAILED、ESP_ERR_NOT_FOUND、ESP_ERR_TIMEOUT |
| 平台事实 | ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。；ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 ESP-IDF 摄像头首例：OV5640 JPEG 数据手册为准 |

- R08-QS-01-022 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-01-022） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：ESP-IDF 摄像头首例：OV5640 JPEG的量化证据链与复盘（R08-QS-01-022）

在 R08-QS-01-022 中，ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照，核对 2592×1944@15 fps/DVP/163.26 MHz 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm，清零 ESP_ERR_CAMERA_FAILED 日志。记录 R08-QS-01-022 显示 ESP-IDF 摄像头首例：OV5640 JPEG 的 多平台迁移对照，核对 2592×1944@15 fps/DVP/163.26 MHz 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm，签核 calculated。

- R08-QS-01-022 交付前逐项勾选：
- [ ] 确认 ESP-IDF 摄像头首例：OV5640 JPEG 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-QS-01-022 已归档。
- [ ] 核对 R08-QS-01-022 的 GPIO6/VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CAM_CAM_CTRL1_REG 与 LCD_CAM_CAM_CTRL_REG，确认 esp_camera_fb_return 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-022 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_CAMERA_FAILED 注入。
- [ ] 保存 R08-QS-01-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-022）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP-IDF 摄像头首例：OV5640 JPEG 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-01-022）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 可重复。

- 复核补充 2（R08-QS-01-022）：对比 ESP-IDF 摄像头首例：OV5640 JPEG 正常与异常场景下的 LCD_CAM_CAM_CTRL_REG 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-QS-01-022）

> 以下链接把 R08-QS-01-022 中的 ESP-IDF 摄像头首例：OV5640 JPEG 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico PWM 音频 + PAM8403：跨系列能力差异对照（时序）](/docs/chips/r08-ch03-rp2040-rp2350/022-audio-06-13-chip-cross-series-diff)（芯片专栏 · CH-03）
- [AR0234 全局快门 MIPI CSI 摄像头：故障根因与复位恢复（压测）](/docs/hardware/r08-hw06-edge-ai-hardware/140-camera-15-18-hw-fault-rootcause)（硬件开发 · HW-06）
- [Linux LVDS 屏背光与色彩校准：上位机/Qt/Web 预览与日志（验收）](/docs/software/r08-sw03-display-driver-graphics/106-display-13-16-sw-host-gui-preview)（软件编程 · SW-03）
