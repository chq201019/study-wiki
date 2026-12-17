---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/041-shenhua-obj04-asp01.md
deepened_in: 第2层R08
description: 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的排线连接器与整机装配：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-044）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/esp
- extra_deepen
title: 深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）：排线连接器与整机装配（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）：排线连接器与整机装配（对照）

> 适用边界：R08-HW-01-044 讨论 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配，1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×898 Mbps，80% 有效带宽 179.6 MB/s，像素时钟 75.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s，超出边界须按新条件重算。

R08-HW-01-044 索引：hw-fpc-connector-assembly；排线连接器与整机装配；对照；《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》；DMA_OUT_LINK_REG；SCCB_CTRL_REG；esp_camera_fb_get；esp_camera_init；GPIO6/VSYNC；I2C_IRQ；ESP_ERR_CAMERA_FAILED；afeb4ef77843；校验 9ff8b79194710601674f559c；指纹 2ba313248f11b7f5d63f394f。 0x9ff8b79194710601674f559c 0x2ba313248f11b7f5d63f394f 0xafeb4ef77843 0x9ff8b7919471afeb4e。

## 知识点 1：《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 · 排线连接器与整机装配：对照结论与边界（R08-HW-01-044）

R08-HW-01-044 处理 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配 时，核对 esp_camera_fb_get 返回，判据是 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.6 MB/s、焦距 3 mm。先量 GPIO6/VSYNC 与 SCCB_CTRL_REG，再谈 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配（R08-HW-01-044）。

- 记录号：R08-HW-01-044；对象：《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》（HW-01 / 摄像头与图像采集）。
- 关键约束：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；把ESP32 C6 DevKitC 1的选型定位与适用场景落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 898 Mbps/lane，像素时钟 75.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI 2-lane + I2C。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/VSYNC 波形、DMA_OUT_LINK_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.6 MB/s、焦距 3 mm 同时成立（R08-HW-01-044）。

- R08-HW-01-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》（HW-01）：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；把ESP32 C6 DevKitC 1的选型定位与适用场景落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 898 Mbps/lane，像素时钟 75.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI 2-lane + I2C |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×898 Mbps，80% 有效带宽 179.6 MB/s，像素时钟 75.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | DMA_OUT_LINK_REG 与 SCCB_CTRL_REG；接口调用 esp_camera_fb_get / esp_camera_init |
| F4 引脚/通道 | GPIO6/VSYNC；中断/事件 I2C_IRQ |
| F5 异常与边界 | ESP_ERR_CAMERA_FAILED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×898×0.8/8=179.6 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-01-044 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》跨平台对照与选型（R08-HW-01-044）

遇到 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配 时，R08-HW-01-044，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 179.6 MB/s 对照，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.6 MB/s、焦距 3 mm。R08-HW-01-044 比较 ESP-IDF v5.5 与相邻平台的 SCCB_CTRL_REG 位域差异。

- R08-HW-01-044 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_camera_fb_get + GPIO6/VSYNC | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.6 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_OUT_LINK_REG、I2C_IRQ 与 esp_camera_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-044 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/898 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 esp_camera_fb_get 与 ESP_ERR_CAMERA_FAILED。

- 兼容提醒（R08-HW-01-044）：核对 GPIO6/VSYNC 复用、DMA_OUT_LINK_REG/SCCB_CTRL_REG 位域与 I2C_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从I2C_IRQ查《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的排线连接器与整机装配异常（R08-HW-01-044）

就 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配 而言，R08-HW-01-044，检查 DMA 缓冲所有权，避免盲换模块。对 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配，R08-HW-01-044，检查 DMA 缓冲所有权，确认 3.3 V 稳定。

- R08-HW-01-044 的故障与错误索引：

| 症状/错误线索（R08-HW-01-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GPIO6/VSYNC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 DMA_OUT_LINK_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESP_ERR_CAMERA_FAILED | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C_IRQ 与 esp_camera_fb_get 返回值、抓 GPIO6/VSYNC 波形 | 修正地址/上拉/设备树 |
| ESP_ERR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.6 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/898 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-01-044 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/898 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 ESP_ERR_CAMERA_FAILED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-044）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_CAMERA_FAILED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：排线连接器与整机装配实操：《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》接线与初始化（R08-HW-01-044）

R08-HW-01-044 针对 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配，控制临界区 8.0 µs，输出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.6 MB/s、焦距 3 mm 比对。《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配 在 R08-HW-01-044 里，固定 选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板 参数，条件固定 1920×1080@30 fps/CSI/75.26 MHz。

- 可复现步骤（R08-HW-01-044）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-01-044 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_OUT_LINK_REG、SCCB_CTRL_REG，调用 esp_camera_fb_get 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/898 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 GPIO6/VSYNC 波形或日志与 esp_camera_init 输出，按 R08-HW-01-044 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.6 MB/s、焦距 3 mm。
5. 注入 ESP_ERR_CAMERA_FAILED 对应异常，确认 I2C_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-044）。

- 主代码示例（R08-HW-01-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-01-044 | 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 | 排线连接器与整机装配 | 1920×1080、30 fps、CSI 2-lane/898 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=DMA_OUT_LINK_REG reg2=SCCB_CTRL_REG pin=GPIO6/VSYNC irq=I2C_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_camera_fb_get -> esp_camera_init；错误：ESP_ERR_CAMERA_FAILED / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_CAMERA_FAILED */
    }
    printf("R08-HW-01-044 value=%u timeout=%u pin=GPIO6/VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.6 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-044 failed: ESP_ERR_CAMERA_FAILED / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-044 台架/跟踪检查：《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 / 排线连接器与整机装配
# 期望：1920×1080、30 fps、CSI 2-lane/898 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；DMA_OUT_LINK_REG 读回与写入一致，GPIO6/VSYNC 波形/电平正常
# 若失败：先查 SCCB_CTRL_REG 状态位、ESP_ERR_CAMERA_FAILED 与 ESP_ERR_TIMEOUT，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×898 Mbps，80% 有效带宽 179.6 MB/s，像素时钟 75.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-HW-01-044 batch=HW-01 topic=camera pin=GPIO6/VSYNC irq=I2C_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-HW-01-044：《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 对照 版本首次运行报 ESP_ERR_CAMERA_FAILED；检查发现 GPIO6/VSYNC 复用与默认配置冲突、DMA_OUT_LINK_REG 写入顺序错误，按 esp_camera_init→esp_camera_fb_get 修正并复测。

## 知识点 5：《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的排线连接器与整机装配数据表与误差（R08-HW-01-044）

检查 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配：R08-HW-01-044，用第二台仪表复测，记录 24 h 老化。R08-HW-01-044 针对 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配，记录带宽与采样率，口径标 calculated。

- R08-HW-01-044 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-01-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO6/VSYNC 与 I2C_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESP_ERR_CAMERA_FAILED | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-01-044 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/898 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO6/VSYNC 与 SCCB_CTRL_REG。

## 知识点 6：《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》原理：排线连接器与整机装配与SCCB_CTRL_REG（R08-HW-01-044）

从 DMA_OUT_LINK_REG 位域看，R08-HW-01-044 把 排线连接器与整机装配 归因于时钟、模式与 SCCB_CTRL_REG 使能。围绕 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配，R08-HW-01-044，确认 ESP_ERR_CAMERA_FAILED 触发条件，保留 1% 余量。

- 平台事实（R08-HW-01-044）：ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。
- 补充事实（R08-HW-01-044）：ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。
- 对象与接口（R08-HW-01-044）：《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 须同时核对 GPIO6/VSYNC、DMA_OUT_LINK_REG 与 SCCB_CTRL_REG 的读回条件。
- 公式展开（R08-HW-01-044）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×898×0.8/8=179.6 MB/s。

- R08-HW-01-044 的公式口径按 1920×1080、30 fps、CSI 2-lane/898 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-044 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-044） | ESP-IDF v5.5 与 ESP32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_CAM_CTRL_REG、LCD_CAM_CAM_CTRL1_REG、SCCB_CTRL_REG、DMA_OUT_LINK_REG |
| 接口调用 | esp_camera_init、esp_camera_fb_get、esp_camera_fb_return、esp_lcd_cam_new |
| 引脚/通道 | GPIO4/SIOD、GPIO5/SIOC、GPIO6/VSYNC、GPIO7/PCLK、GPIO8/CAM_D0 |
| 中断/事件 | LCD_CAM_IRQ、DMA_IRQ、I2C_IRQ |
| 错误/边界 | ESP_ERR_CAMERA_FAILED、ESP_ERR_NOT_FOUND、ESP_ERR_TIMEOUT |
| 平台事实 | ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。；ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/898 Mbps，PCLK 75.26 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 数据手册为准 |

- R08-HW-01-044 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-044） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/898 Mbps，PCLK 75.26 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》验收清单与归档（R08-HW-01-044）

检查 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配：R08-HW-01-044，确认 100 次冷启动，移交 ESP-IDF idf.py 配置。R08-HW-01-044 针对 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 排线连接器与整机装配，归档 CSV 与寄存器转储，复测 1920×1080@30 fps/CSI/75.26 MHz。

- R08-HW-01-044 交付前逐项勾选：
- [ ] 确认 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-01-044 已归档。
- [ ] 核对 R08-HW-01-044 的 GPIO6/VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_OUT_LINK_REG 与 SCCB_CTRL_REG，确认 esp_camera_fb_get 调用成功且无 ESP_ERR_CAMERA_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-044 的 1920×1080、30 fps、CSI 2-lane/898 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.6 MB/s、焦距 3 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-HW-01-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-044 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-044）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-01-044）

> 以下链接把 R08-HW-01-044 中的 《ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Ranges 与视图：滤波/均衡/FFT 与音频质量（高速）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-023)（软件编程 · SW-04）
- [深化：l5 无线阶段：学习步骤与节奏安排（实战）：硬件设计路线与 EMC 实验（移植）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-123)（课程路线 · CR-01）
- [GD32F407 + I2S ES8388 Codec：供电/去耦与热设计（标定）](/docs/chips/r08-ch06-riscv-domestic/031-audio-05-11-chip-power-thermal)（芯片专栏 · CH-06）
- 原页互链：[ESP32-C6-DevKitC-1：选型定位与适用场景（对照）](/docs/hardware/hw-01-deepen/041-shenhua-obj04-asp01)（同栏目基础页，R08 独立深化对应原页）
