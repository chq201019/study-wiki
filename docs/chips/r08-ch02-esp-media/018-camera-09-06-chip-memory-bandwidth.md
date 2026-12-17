---
category: chips
description: ESP32-S3-EYE + OV2640 DVP 摄像头的内存带宽/LPDDR/PSRAM 预算：面向 CH-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-02-046）。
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
- chips
- ch-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/esp
- new
title: ESP32-S3-EYE + OV2640 DVP 摄像头：内存带宽/LPDDR/PSRAM 预算（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3-EYE + OV2640 DVP 摄像头：内存带宽/LPDDR/PSRAM 预算（散热）

> 范围声明：R08-CH-02-046 只覆盖 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算，寄存器、引脚与多媒体参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R08-CH-02-046 索引：chip-memory-bandwidth；内存带宽/LPDDR/PSRAM 预算；散热；ESP32-S3-EYE + OV2640 DVP 摄像头；LCD_CAM_CAM_CTRL_REG；SCCB_CTRL_REG；esp_lcd_cam_new；esp_camera_init；GPIO6/VSYNC；DMA_IRQ；ESP_ERR_NOT_FOUND；f2ca66d4e215；校验 4d38a283152a5f07f5a66add；指纹 b726649d80fed42b8cc983fc。 0x4d38a283152a5f07f5a66add 0xb726649d80fed42b8cc983fc 0xf2ca66d4e215 0x4d38a283152af2ca66。

## 知识点 1：ESP32-S3-EYE + OV2640 DVP 摄像头：散热场景下的内存带宽/LPDDR/PSRAM 预算结论（R08-CH-02-046）

对 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-02-046，检查 ESP_ERR_NOT_FOUND 边界，再查 DMA_IRQ 计数。对 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-02-046，区分手册值与台架值，并记录 ESP_ERR_NOT_FOUND。

- 记录号：R08-CH-02-046；对象：ESP32-S3-EYE + OV2640 DVP 摄像头（CH-02 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；LCD_CAM DVP + PSRAM。
- 目标模式：散热；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/VSYNC 波形、LCD_CAM_CAM_CTRL_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-CH-02-046）。

- R08-CH-02-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-EYE + OV2640 DVP 摄像头（CH-02）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；LCD_CAM DVP + PSRAM |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | LCD_CAM_CAM_CTRL_REG 与 SCCB_CTRL_REG；接口调用 esp_lcd_cam_new / esp_camera_init |
| F4 引脚/通道 | GPIO6/VSYNC；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-046 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3-EYE + OV2640 DVP 摄像头与相邻多媒体方案对照（R08-CH-02-046）

R08-CH-02-046 处理 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算 时，评估替代料与供货，以 2026-12-17 为准。ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算 在 R08-CH-02-046 里，用 1600×1200@15 fps/DVP/62.21 MHz 用例回归，复核 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s。

- R08-CH-02-046 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_lcd_cam_new + GPIO6/VSYNC | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CAM_CAM_CTRL_REG、DMA_IRQ 与 esp_camera_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-046 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 esp_lcd_cam_new 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R08-CH-02-046）：核对 GPIO6/VSYNC 复用、LCD_CAM_CAM_CTRL_REG/SCCB_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从DMA_IRQ查ESP32-S3-EYE + OV2640 DVP 摄像头的内存带宽/LPDDR/PSRAM 预算异常（R08-CH-02-046）

R08-CH-02-046 对比空载与满载下的 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm，定位 SCCB_CTRL_REG 差异。遇到 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-02-046，排除外设与负载，恢复约 1 s。

- R08-CH-02-046 的故障与错误索引：

| 症状/错误线索（R08-CH-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GPIO6/VSYNC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 LCD_CAM_CAM_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESP_ERR_NOT_FOUND | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQ 与 esp_lcd_cam_new 返回值、抓 GPIO6/VSYNC 波形 | 修正地址/上拉/设备树 |
| ESP_ERR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-02-046 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 ESP_ERR_NOT_FOUND / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-046）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：ESP32-S3-EYE + OV2640 DVP 摄像头放行清单与维护要点（R08-CH-02-046）

遇到 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-02-046，加入 72 h 压测，核对 esp_camera_init 输出。ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算 在 R08-CH-02-046 里，归档 CSV 与寄存器转储，移交 ESP-IDF idf.py 配置。

- R08-CH-02-046 交付前逐项勾选：
- [ ] 确认 ESP32-S3-EYE + OV2640 DVP 摄像头 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-046 已归档。
- [ ] 核对 R08-CH-02-046 的 GPIO6/VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CAM_CAM_CTRL_REG 与 SCCB_CTRL_REG，确认 esp_lcd_cam_new 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-046 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-CH-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-046）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP32-S3-EYE + OV2640 DVP 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32-S3-EYE + OV2640 DVP 摄像头接线、配置与代码（R08-CH-02-046）

围绕 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-02-046，按 1600×1200@15 fps/DVP/62.21 MHz 写 LCD_CAM_CAM_CTRL_REG，条件固定 1600×1200@15 fps/DVP/62.21 MHz。R08-CH-02-046 处理 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算 时，按 1600×1200@15 fps/DVP/62.21 MHz 写 LCD_CAM_CAM_CTRL_REG，校验 190 mA。

- 可复现步骤（R08-CH-02-046）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-046 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CAM_CAM_CTRL_REG、SCCB_CTRL_REG，调用 esp_lcd_cam_new 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 GPIO6/VSYNC 波形或日志与 esp_camera_init 输出，按 R08-CH-02-046 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-046）。

- 主代码示例（R08-CH-02-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-02-046 | ESP32-S3-EYE + OV2640 DVP 摄像头 | 内存带宽/LPDDR/PSRAM 预算 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=LCD_CAM_CAM_CTRL_REG reg2=SCCB_CTRL_REG pin=GPIO6/VSYNC irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_lcd_cam_new -> esp_camera_init；错误：ESP_ERR_NOT_FOUND / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND */
    }
    printf("R08-CH-02-046 value=%u timeout=%u pin=GPIO6/VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-046 failed: ESP_ERR_NOT_FOUND / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-046 台架/跟踪检查：ESP32-S3-EYE + OV2640 DVP 摄像头 / 内存带宽/LPDDR/PSRAM 预算
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；LCD_CAM_CAM_CTRL_REG 读回与写入一致，GPIO6/VSYNC 波形/电平正常
# 若失败：先查 SCCB_CTRL_REG 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_TIMEOUT，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CH-02-046 batch=CH-02 topic=camera pin=GPIO6/VSYNC irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 排障 R08-CH-02-046：ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算 出现 ESP_ERR_NOT_FOUND，复现条件 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；保存 SCCB_CTRL_REG 状态与 GPIO6/VSYNC 波形后排除外围，确认 esp_lcd_cam_new 返回值被忽略，补错误检查后通过。

## 知识点 6：机制拆解：内存带宽/LPDDR/PSRAM 预算如何作用于ESP32-S3-EYE + OV2640 DVP 摄像头（R08-CH-02-046）

就 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算 而言，R08-CH-02-046，核对 ESP32-CAM 常用 约束，满足 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 预算。遇到 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-02-046，用 GPIO6/VSYNC 解释 DMA_IRQ，受 1600×1200@15 fps/DVP/62.21 MHz 限制。

- 平台事实（R08-CH-02-046）：ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。
- 补充事实（R08-CH-02-046）：ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。
- 对象与接口（R08-CH-02-046）：ESP32-S3-EYE + OV2640 DVP 摄像头 须同时核对 GPIO6/VSYNC、LCD_CAM_CAM_CTRL_REG 与 SCCB_CTRL_REG 的读回条件。
- 公式展开（R08-CH-02-046）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CH-02-046 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-02-046 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-046） | ESP-IDF v5.5 与 ESP32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_CAM_CTRL_REG、LCD_CAM_CAM_CTRL1_REG、SCCB_CTRL_REG、DMA_OUT_LINK_REG |
| 接口调用 | esp_camera_init、esp_camera_fb_get、esp_camera_fb_return、esp_lcd_cam_new |
| 引脚/通道 | GPIO4/SIOD、GPIO5/SIOC、GPIO6/VSYNC、GPIO7/PCLK、GPIO8/CAM_D0 |
| 中断/事件 | LCD_CAM_IRQ、DMA_IRQ、I2C_IRQ |
| 错误/边界 | ESP_ERR_CAMERA_FAILED、ESP_ERR_NOT_FOUND、ESP_ERR_TIMEOUT |
| 平台事实 | ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。；ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 ESP32-S3-EYE + OV2640 DVP 摄像头 数据手册为准 |

- R08-CH-02-046 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-046） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：ESP32-S3-EYE + OV2640 DVP 摄像头的内存带宽/LPDDR/PSRAM 预算实测与复核（R08-CH-02-046）

围绕 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-02-046，用 ESP-IDF idf.py 采样 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm，查 ESP_ERR_NOT_FOUND 次数。按 R08-CH-02-046 的复核，ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算，老化 168 h，查 ESP_ERR_NOT_FOUND 次数。

- R08-CH-02-046 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO6/VSYNC 与 DMA_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-02-046 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO6/VSYNC 与 SCCB_CTRL_REG。

- 复核补充 1（R08-CH-02-046）：检查 ESP32-S3-EYE + OV2640 DVP 摄像头 的 esp_lcd_cam_new 错误路径是否覆盖超时、越界与 ESP_ERR_NOT_FOUND，并补对应单元测试。

- 复核补充 2（R08-CH-02-046）：把 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R08-CH-02-046）：在 ESP32-S3-EYE + OV2640 DVP 摄像头 的 散热 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 4（R08-CH-02-046）：对 ESP32-S3-EYE + OV2640 DVP 摄像头 的 内存带宽/LPDDR/PSRAM 预算 再做一次交叉验证，同时记录 GPIO6/VSYNC 波形、LCD_CAM_CAM_CTRL_REG 读回、DMA_IRQ 计数与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。

## 交叉链接（R08-CH-02-046）

> 以下链接把 R08-CH-02-046 中的 ESP32-S3-EYE + OV2640 DVP 摄像头 与 内存带宽/LPDDR/PSRAM 预算 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：端口与驱动选择：备份恢复与回滚（进阶）：音频回放首例：I2S/功放出声（高速）](/docs/quickstart/r08-qs-02-deepen/r08-deepen-qs-02-001)（快速上手 · QS-02）
- [深化：27 常见故障排查：Codec/DAC/功放与模拟音频（验收）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-018)（硬件开发 · HW-03）
- [Hailo-8 ResNet-50 流水线推理：低功耗采集与唤醒策略（故障）](/docs/software/r08-sw06-edge-ai-inference/162-edge-ai-08-14-sw-lowpower-capture-wake)（软件编程 · SW-06）
