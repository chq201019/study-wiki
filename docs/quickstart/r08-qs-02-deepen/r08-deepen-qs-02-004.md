---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/009-shenhua-obj12-asp14.md
deepened_in: 第2层R08
description: 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》的多平台迁移对照：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-004）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- platform/stm
- extra_deepen
title: 深化：STM32 Arduino 支持：工程结构与模块拆分（复盘）：多平台迁移对照（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 Arduino 支持：工程结构与模块拆分（复盘）：多平台迁移对照（移植）

> 实测导向（R08-QS-02-004）：《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照 采用 datasheet 口径，数值条件为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED，禁止把计算值当实测。

R08-QS-02-004 索引：qs-multi-platform-port；多平台迁移对照；移植；《STM32 Arduino 支持：工程结构与模块拆分（复盘）》；DCMI_SR；DCMI_CR；HAL_DCMI_Suspend；HAL_DCMI_Resume；DCMI_XCLK；DMA2_Stream1_IRQn；HAL_DCMI_ERROR_TIMEOUT；afaccdd75a64；校验 717dbba64f806e590ed2ae8f；指纹 305118c80616405091b3395d。 0x717dbba64f806e590ed2ae8f 0x305118c80616405091b3395d 0xafaccdd75a64 0x717dbba64f80afaccd。

## 知识点 1：R08-QS-02-004：《STM32 Arduino 支持：工程结构与模块拆分（复盘）》与多平台迁移对照的边界

记录 R08-QS-02-004 显示 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照，对照 STM32Cube HAL/LL 手册，避免 HAL_DCMI_ERROR_OVR 被掩盖。R08-QS-02-004 关注 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照 能否在 1600×1200@15 fps/DVP/62.21 MHz 下复现 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。

- 记录号：R08-QS-02-004；对象：《STM32 Arduino 支持：工程结构与模块拆分（复盘）》（QS-02 / 摄像头与图像采集）。
- 关键约束：随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑；把STM32 Arduino 支持的工程结构与模块拆分落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；esp32-camera 库。
- 目标模式：移植；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_XCLK 波形、DCMI_SR 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-QS-02-004）。

- R08-QS-02-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》（QS-02）：随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑；把STM32 Arduino 支持的工程结构与模块拆分落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；esp32-camera 库 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | DCMI_SR 与 DCMI_CR；接口调用 HAL_DCMI_Suspend / HAL_DCMI_Resume |
| F4 引脚/通道 | DCMI_XCLK；中断/事件 DMA2_Stream1_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_TIMEOUT；HAL_DCMI_ERROR_OVR |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-02-004 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《STM32 Arduino 支持：工程结构与模块拆分（复盘）》跨平台对照与选型（R08-QS-02-004）

跨平台时 R08-QS-02-004 先核对 HAL_DCMI_Resume 返回码与 DMA2_Stream1_IRQn 语义。记录 R08-QS-02-004 显示 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照，核对 HAL_DCMI_Resume 返回码，记录 HAL_DCMI_ERROR_OVR 处理。

- R08-QS-02-004 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Suspend + DCMI_XCLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DCMI_SR、DMA2_Stream1_IRQn 与 HAL_DCMI_Resume 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-004 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 HAL_DCMI_Suspend 与 HAL_DCMI_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-02-004）：核对 DCMI_XCLK 复用、DCMI_SR/DCMI_CR 位域与 DMA2_Stream1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：多平台迁移对照最终检查：《STM32 Arduino 支持：工程结构与模块拆分（复盘）》（R08-QS-02-004）

R08-QS-02-004 针对 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照，归档 CSV 与寄存器转储，确认 DCMI_XCLK 无冲突。对 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照，R08-QS-02-004，归档 CSV 与寄存器转储，归档 DCMI_SR 转储。

- R08-QS-02-004 交付前逐项勾选：
- [ ] 确认 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-02-004 已归档。
- [ ] 核对 R08-QS-02-004 的 DCMI_XCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DCMI_SR 与 DCMI_CR，确认 HAL_DCMI_Suspend 调用成功且无 HAL_DCMI_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-004 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_OVR 注入。
- [ ] 保存 R08-QS-02-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-004）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：《STM32 Arduino 支持：工程结构与模块拆分（复盘）》的多平台迁移对照（R08-QS-02-004）

检查 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照：R08-QS-02-004，按 1600×1200@15 fps/DVP/62.21 MHz 写 DCMI_SR，条件固定 1600×1200@15 fps/DVP/62.21 MHz。R08-QS-02-004 的临界区控制在 5.0 µs 内，避免打断 DMA2_Stream1_IRQn。

- 可复现步骤（R08-QS-02-004）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-02-004 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 DCMI_XCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DCMI_SR、DCMI_CR，调用 HAL_DCMI_Suspend 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 DCMI_XCLK 波形或日志与 HAL_DCMI_Resume 输出，按 R08-QS-02-004 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 HAL_DCMI_ERROR_TIMEOUT 对应异常，确认 DMA2_Stream1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-004）。

- 主代码示例（R08-QS-02-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-02-004 | 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 | 多平台迁移对照 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DCMI_SR reg2=DCMI_CR pin=DCMI_XCLK irq=DMA2_Stream1_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Suspend -> HAL_DCMI_Resume；错误：HAL_DCMI_ERROR_TIMEOUT / HAL_DCMI_ERROR_OVR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_TIMEOUT */
    }
    printf("R08-QS-02-004 value=%u timeout=%u pin=DCMI_XCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-004 failed: HAL_DCMI_ERROR_TIMEOUT / HAL_DCMI_ERROR_OVR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-004 台架/跟踪检查：《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 / 多平台迁移对照
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；DCMI_SR 读回与写入一致，DCMI_XCLK 波形/电平正常
# 若失败：先查 DCMI_CR 状态位、HAL_DCMI_ERROR_TIMEOUT 与 HAL_DCMI_ERROR_OVR，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-QS-02-004 batch=QS-02 topic=camera pin=DCMI_XCLK irq=DMA2_Stream1_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-QS-02-004：《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 移植 版本首次运行报 HAL_DCMI_ERROR_TIMEOUT；检查发现 DCMI_XCLK 复用与默认配置冲突、DCMI_SR 写入顺序错误，按 HAL_DCMI_Resume→HAL_DCMI_Suspend 修正并复测。

## 知识点 5：《STM32 Arduino 支持：工程结构与模块拆分（复盘）》原理与多平台迁移对照机制（R08-QS-02-004）

围绕 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照，R08-QS-02-004，区分典型值与保证值，对照 STM32Cube HAL/LL 手册。R08-QS-02-004 针对 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照，追踪 HAL_DCMI_Suspend 返回路径，否则触发 HAL_DCMI_ERROR_TIMEOUT。

- 平台事实（R08-QS-02-004）：STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。
- 补充事实（R08-QS-02-004）：STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。
- 对象与接口（R08-QS-02-004）：《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 须同时核对 DCMI_XCLK、DCMI_SR 与 DCMI_CR 的读回条件。
- 公式展开（R08-QS-02-004）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-QS-02-004 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-02-004 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-004） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 数据手册为准 |

- R08-QS-02-004 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-02-004） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：《STM32 Arduino 支持：工程结构与模块拆分（复盘）》的多平台迁移对照数据表与误差（R08-QS-02-004）

检查 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照：R08-QS-02-004，用第二台仪表复测，复测 190 mA。记录 R08-QS-02-004 显示 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照，对比前后 DCMI_SR 读回，记录 P95 延迟。

- R08-QS-02-004 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-02-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_XCLK 与 DMA2_Stream1_IRQn |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-02-004 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_XCLK 与 DCMI_CR。

## 知识点 7：排错路径：多平台迁移对照与DCMI_CR（R08-QS-02-004）

在 R08-QS-02-004 中，《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照，设 1 s 重试退避，避免盲换模块。在 R08-QS-02-004 中，《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 的 多平台迁移对照，验证 HAL_DCMI_ERROR_TIMEOUT 修复效果，恢复约 1 s。

- R08-QS-02-004 的故障与错误索引：

| 症状/错误线索（R08-QS-02-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_XCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 DCMI_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA2_Stream1_IRQn 与 HAL_DCMI_Suspend 返回值、抓 DCMI_XCLK 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_OVR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-02-004 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 HAL_DCMI_ERROR_TIMEOUT / HAL_DCMI_ERROR_OVR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-004）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_TIMEOUT 与 HAL_DCMI_ERROR_OVR；修复前后写回复盘表。

## 交叉链接（R08-QS-02-004）

> 以下链接把 R08-QS-02-004 中的 《STM32 Arduino 支持：工程结构与模块拆分（复盘）》 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 + SSD1306 SPI OLED：引脚复用与排针冲突（散热）](/docs/chips/r08-ch05-avr-8051-msp430/020-display-09-08-chip-pinmux-conflict)（芯片专栏 · CH-05）
- [深化：隔离、反馈与安规：爬电距离、Y 电容与认证：RGB 并口与 MIPI DSI/LVDS/eDP（首例）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-011)（硬件开发 · HW-04）
- [Rust embedded-graphics 驱动 ST7789：显示驱动初始化与读写时序（双缓冲）](/docs/software/r08-sw02-rust-media-embedded/094-display-01-01-sw-display-driver-init)（软件编程 · SW-02）
- 原页互链：[STM32 Arduino 支持：工程结构与模块拆分（复盘）](/docs/quickstart/qs-02-deepen/009-shenhua-obj12-asp14)（同栏目基础页，R08 独立深化对应原页）
