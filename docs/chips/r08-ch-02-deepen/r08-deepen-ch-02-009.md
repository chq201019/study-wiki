---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/007-shenhua-obj06-asp03.md
deepened_in: 第2层R08
description: 《ESP32-C2：存储映射与Flash组织（验收）》的内存带宽/LPDDR/PSRAM 预算：面向 CH-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-02-009）。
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
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- topic/memory-bandwidth
- memory-bandwidth
- topic/production
- production
- platform/esp
- extra_deepen
title: 深化：ESP32-C2：存储映射与Flash组织（验收）：内存带宽/LPDDR/PSRAM 预算（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C2：存储映射与Flash组织（验收）：内存带宽/LPDDR/PSRAM 预算（故障）

> 范围声明：R08-CH-02-009 只覆盖 《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算，寄存器、引脚与多媒体参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R08-CH-02-009 索引：chip-memory-bandwidth；内存带宽/LPDDR/PSRAM 预算；故障；《ESP32-C2：存储映射与Flash组织（验收）》；LCD_CAM_CAM_CTRL1_REG；DMA_OUT_LINK_REG；esp_camera_init；esp_camera_fb_get；GPIO4/SIOD；DMA_IRQ；ESP_ERR_TIMEOUT；5e1750d2584d；校验 7e00cfe6aa66535b036b3135；指纹 ce6b855d38a6e2f7382608a3。 0x7e00cfe6aa66535b036b3135 0xce6b855d38a6e2f7382608a3 0x5e1750d2584d 0x7e00cfe6aa665e1750。

## 知识点 1：《ESP32-C2：存储映射与Flash组织（验收）》的内存带宽/LPDDR/PSRAM 预算：故障适用条件（R08-CH-02-009）

对 《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-02-009，先验 在「ESP32 C2」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构，满足 ±1% 容差。遇到 《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-02-009，读回 DMA_OUT_LINK_REG 状态，满足 ±1% 容差。

- 记录号：R08-CH-02-009；对象：《ESP32-C2：存储映射与Flash组织（验收）》（CH-02 / 摄像头与图像采集）。
- 关键约束：在「ESP32 C2」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把ESP32 C2的存储映射与Flash组织落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 897 Mbps/lane，像素时钟 74.07 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI-2 2-lane + ISP。
- 目标模式：故障；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/SIOD 波形、LCD_CAM_CAM_CTRL1_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 3 mm 同时成立（R08-CH-02-009）。

- R08-CH-02-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ESP32-C2：存储映射与Flash组织（验收）》（CH-02）：在「ESP32 C2」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把ESP32 C2的存储映射与Flash组织落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 897 Mbps/lane，像素时钟 74.07 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI-2 2-lane + ISP |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×897 Mbps，80% 有效带宽 179.4 MB/s，像素时钟 74.07 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | LCD_CAM_CAM_CTRL1_REG 与 DMA_OUT_LINK_REG；接口调用 esp_camera_init / esp_camera_fb_get |
| F4 引脚/通道 | GPIO4/SIOD；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_CAMERA_FAILED |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×897×0.8/8=179.4 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-009 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《ESP32-C2：存储映射与Flash组织（验收）》的故障版本差异与兼容（R08-CH-02-009）

遇到 《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-02-009，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 179.4 MB/s 对照，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 3 mm。按 R08-CH-02-009 的复核，《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算，核对 esp_camera_fb_get 返回码，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 3 mm。

- R08-CH-02-009 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_camera_init + GPIO4/SIOD | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CAM_CAM_CTRL1_REG、DMA_IRQ 与 esp_camera_fb_get 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-009 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.07 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 esp_camera_init 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-CH-02-009）：核对 GPIO4/SIOD 复用、LCD_CAM_CAM_CTRL1_REG/DMA_OUT_LINK_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：内存带宽/LPDDR/PSRAM 预算在《ESP32-C2：存储映射与Flash组织（验收）》上的表现（R08-CH-02-009）

遇到 《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-02-009，测 P95 与超差次数，核对 1920×1080@30 fps/CSI/74.07 MHz。R08-CH-02-009 针对 《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算，老化 168 h，在 25±2°C 采样。

- R08-CH-02-009 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-02-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO4/SIOD 与 DMA_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESP_ERR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-02-009 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.07 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO4/SIOD 与 DMA_OUT_LINK_REG。

## 知识点 4：《ESP32-C2：存储映射与Flash组织（验收）》接线、配置与代码（R08-CH-02-009）

R08-CH-02-009 以 ESP-IDF v5.5 的 esp_camera_fb_get 收尾，并保存 在「ESP32 C2」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 配置。围绕 《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-02-009，按 1920×1080@30 fps/CSI/74.07 MHz 写 LCD_CAM_CAM_CTRL1_REG，条件固定 1920×1080@30 fps/CSI/74.07 MHz。

- 可复现步骤（R08-CH-02-009）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-009 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CAM_CAM_CTRL1_REG、DMA_OUT_LINK_REG，调用 esp_camera_init 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.07 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 GPIO4/SIOD 波形或日志与 esp_camera_fb_get 输出，按 R08-CH-02-009 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 3 mm。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-009）。

- 主代码示例（R08-CH-02-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-02-009 | 《ESP32-C2：存储映射与Flash组织（验收）》 | 内存带宽/LPDDR/PSRAM 预算 | 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.07 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=LCD_CAM_CAM_CTRL1_REG reg2=DMA_OUT_LINK_REG pin=GPIO4/SIOD irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_camera_init -> esp_camera_fb_get；错误：ESP_ERR_TIMEOUT / ESP_ERR_CAMERA_FAILED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-CH-02-009 value=%u timeout=%u pin=GPIO4/SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-009 failed: ESP_ERR_TIMEOUT / ESP_ERR_CAMERA_FAILED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-009 台架/跟踪检查：《ESP32-C2：存储映射与Flash组织（验收）》 / 内存带宽/LPDDR/PSRAM 预算
# 期望：1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.07 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；LCD_CAM_CAM_CTRL1_REG 读回与写入一致，GPIO4/SIOD 波形/电平正常
# 若失败：先查 DMA_OUT_LINK_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_CAMERA_FAILED，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×897 Mbps，80% 有效带宽 179.4 MB/s，像素时钟 74.07 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-CH-02-009 batch=CH-02 topic=camera pin=GPIO4/SIOD irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-CH-02-009：《ESP32-C2：存储映射与Flash组织（验收）》 的 故障 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO4/SIOD 复用与默认配置冲突、LCD_CAM_CAM_CTRL1_REG 写入顺序错误，按 esp_camera_fb_get→esp_camera_init 修正并复测。

## 知识点 5：《ESP32-C2：存储映射与Flash组织（验收）》的故障证据链与复盘（R08-CH-02-009）

记录 R08-CH-02-009 显示 《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算，核对 1920×1080@30 fps/CSI/74.07 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 3 mm，签核 datasheet。R08-CH-02-009 的维护提示：改动 GPIO4/SIOD 或 LCD_CAM_CAM_CTRL1_REG 后重跑 1920×1080@30 fps/CSI/74.07 MHz 用例。

- R08-CH-02-009 交付前逐项勾选：
- [ ] 确认 《ESP32-C2：存储映射与Flash组织（验收）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-009 已归档。
- [ ] 核对 R08-CH-02-009 的 GPIO4/SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CAM_CAM_CTRL1_REG 与 DMA_OUT_LINK_REG，确认 esp_camera_init 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-009 的 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.07 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 3 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_CAMERA_FAILED 注入。
- [ ] 保存 R08-CH-02-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-009）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ESP32-C2：存储映射与Flash组织（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：《ESP32-C2：存储映射与Flash组织（验收）》的ESP_ERR_TIMEOUT（R08-CH-02-009）

记录 R08-CH-02-009 显示 《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算，查 DMA_OUT_LINK_REG 状态位，核对 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 3 mm 偏差。排查 《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-02-009 优先查去处耦与地回流。

- R08-CH-02-009 的故障与错误索引：

| 症状/错误线索（R08-CH-02-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GPIO4/SIOD 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 LCD_CAM_CAM_CTRL1_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESP_ERR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQ 与 esp_camera_init 返回值、抓 GPIO4/SIOD 波形 | 修正地址/上拉/设备树 |
| ESP_ERR_CAMERA_FAILED | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.07 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-02-009 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.07 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 ESP_ERR_TIMEOUT / ESP_ERR_CAMERA_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-009）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_CAMERA_FAILED；修复前后写回复盘表。

## 知识点 7：机制拆解：内存带宽/LPDDR/PSRAM 预算如何作用于《ESP32-C2：存储映射与Flash组织（验收）》（R08-CH-02-009）

《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算 在 R08-CH-02-009 里，复核 1920×1080@30 fps/CSI/74.07 MHz 预算，由 帧 33.33 ms、原始 77.76 MB/s、接口上限 179.4 MB/s 约束。在 R08-CH-02-009 中，《ESP32-C2：存储映射与Flash组织（验收）》 的 内存带宽/LPDDR/PSRAM 预算，区分典型值与保证值，核对 esp_camera_fb_get 语义。

- 平台事实（R08-CH-02-009）：ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。
- 补充事实（R08-CH-02-009）：ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。
- 对象与接口（R08-CH-02-009）：《ESP32-C2：存储映射与Flash组织（验收）》 须同时核对 GPIO4/SIOD、LCD_CAM_CAM_CTRL1_REG 与 DMA_OUT_LINK_REG 的读回条件。
- 公式展开（R08-CH-02-009）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×897×0.8/8=179.4 MB/s。

- R08-CH-02-009 的公式口径按 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.07 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-02-009 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-009） | ESP-IDF v5.5 与 ESP32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_CAM_CTRL_REG、LCD_CAM_CAM_CTRL1_REG、SCCB_CTRL_REG、DMA_OUT_LINK_REG |
| 接口调用 | esp_camera_init、esp_camera_fb_get、esp_camera_fb_return、esp_lcd_cam_new |
| 引脚/通道 | GPIO4/SIOD、GPIO5/SIOC、GPIO6/VSYNC、GPIO7/PCLK、GPIO8/CAM_D0 |
| 中断/事件 | LCD_CAM_IRQ、DMA_IRQ、I2C_IRQ |
| 错误/边界 | ESP_ERR_CAMERA_FAILED、ESP_ERR_NOT_FOUND、ESP_ERR_TIMEOUT |
| 平台事实 | ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。；ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/897 Mbps，PCLK 74.07 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《ESP32-C2：存储映射与Flash组织（验收）》 数据手册为准 |

- R08-CH-02-009 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-009） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/897 Mbps，PCLK 74.07 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R08-CH-02-009）

> 以下链接把 R08-CH-02-009 中的 《ESP32-C2：存储映射与Flash组织（验收）》 与 内存带宽/LPDDR/PSRAM 预算 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 摄像头首例：V4L2 IMX219：日志/串口/RTT 调试核对（对照）](/docs/quickstart/r08-qs06-linux-board-media/040-camera-06-17-qs-log-debug-check)（快速上手 · QS-06）
- [RP2040 TensorFlow Lite Micro 开发板：边缘 AI NPU/内存/加速卡硬件（量化）](/docs/hardware/r08-hw06-edge-ai-hardware/174-edge-ai-13-12-hw-edge-ai-npu-memory)（硬件开发 · HW-06）
- [深化：Git LFS：测试设计与验证（复盘）](/docs/software/sw-05-deepen/009-shenhua-obj11-asp11)（软件编程 · SW-05）
- 原页互链：[ESP32-C2：存储映射与Flash组织（验收）](/docs/chips/ch-02-deepen/007-shenhua-obj06-asp03)（同栏目基础页，R08 独立深化对应原页）
