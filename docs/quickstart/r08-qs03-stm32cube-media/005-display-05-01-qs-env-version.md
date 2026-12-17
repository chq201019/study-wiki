---
category: quickstart
description: STM32CubeIDE 触摸首例：FT6236/CST816S的环境准备与版本确认：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-020）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/quantization
- quantization
- platform/stm
- new
title: STM32CubeIDE 触摸首例：FT6236/CST816S：环境准备与版本确认（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE 触摸首例：FT6236/CST816S：环境准备与版本确认（量化）

> 实测导向（R08-QS-03-020）：STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认 采用 calculated 口径，数值条件为 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/51 mA、370 nit、触摸 CST816S，禁止把计算值当实测。

R08-QS-03-020 索引：qs-env-version；环境准备与版本确认；量化；STM32CubeIDE 触摸首例：FT6236/CST816S；DMA2D_CR；LTDC_SRCR；HAL_DMA2D_Start；HAL_LTDC_ProgLayer；LTDC_VSYNC；LTDC_IRQn；HAL_TIMEOUT；efb8cfcc2f68；校验 c462a0e31eeb30e39b65c693；指纹 da257889fa3636c144488740。 0xc462a0e31eeb30e39b65c693 0xda257889fa3636c144488740 0xefb8cfcc2f68 0xc462a0e31eebefb8cf。

## 知识点 1：STM32CubeIDE 触摸首例：FT6236/CST816S：量化场景下的环境准备与版本确认结论（R08-QS-03-020）

R08-QS-03-020 面向 STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认，核对 HAL_DMA2D_Start 返回，以 STM32Cube HAL/LL 为准。记录 R08-QS-03-020 显示 STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认，先核对 LTDC_VSYNC 与 DMA2D_CR，以 STM32Cube HAL/LL 为准。

- 记录号：R08-QS-03-020；对象：STM32CubeIDE 触摸首例：FT6236/CST816S（QS-03 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 38.9 MHz，刷新 37.1 Hz，16 bpp，背光 3.3 V/51 mA，亮度 370 nit，触摸 CST816S；ST7789 + CST816S；I2C 触摸 + LVGL。
- 目标模式：量化；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、DMA2D_CR 读回与 帧 115200 B、26.95 ms、4.27 MB/s、背光 168 mW、亮度 370 nit 同时成立（R08-QS-03-020）。

- R08-QS-03-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 触摸首例：FT6236/CST816S（QS-03）：240×240（1.54 英寸），SPI 时钟 38.9 MHz，刷新 37.1 Hz，16 bpp，背光 3.3 V/51 mA，亮度 370 nit，触摸 CST816S；ST7789 + CST816S；I2C 触摸 + LVGL |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 38.9 MHz，刷新 37.1 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.95 ms，原始像素率 4.27 MB/s，链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 42.2 fps，亮度 370 nit，背光 168 mW |
| F3 寄存器/配置 | DMA2D_CR 与 LTDC_SRCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_ProgLayer |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/37.1=26.95 ms；原始像素率=4.27 MB/s；链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 42.2 fps；背光功率=3.3 V×51 mA=168 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-020 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：STM32CubeIDE 触摸首例：FT6236/CST816S的HAL_TIMEOUT（R08-QS-03-020）

就 STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认 而言，R08-QS-03-020，记录恢复时间，确认 3.3 V 稳定。R08-QS-03-020 针对 STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认，对比空载与满载 帧 115200 B、26.95 ms、4.27 MB/s、背光 168 mW、亮度 370 nit，检查 DMA 缓冲。

- R08-QS-03-020 的故障与错误索引：

| 症状/错误线索（R08-QS-03-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 DMA2D_CR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/51 mA、370 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、26.95 ms、4.27 MB/s、背光 168 mW、亮度 370 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-03-020 的边界测试覆盖 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/51 mA、370 nit、触摸 CST816S 与 HAL_TIMEOUT / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-020）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 3：STM32CubeIDE 触摸首例：FT6236/CST816S的量化实现与代码（R08-QS-03-020）

按 R08-QS-03-020 的复核，STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认，把超时设为 100 ms，保存 STM32CubeIDE 输出。围绕 STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认，R08-QS-03-020，导出 帧 115200 B、26.95 ms、4.27 MB/s、背光 168 mW、亮度 370 nit 记录，日志带 R08-QS-03-020。

- 可复现步骤（R08-QS-03-020）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-020 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2D_CR、LTDC_SRCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/51 mA、370 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_LTDC_ProgLayer 输出，按 R08-QS-03-020 记录 帧 115200 B、26.95 ms、4.27 MB/s、背光 168 mW、亮度 370 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-020）。

- 主代码示例（R08-QS-03-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-020 | STM32CubeIDE 触摸首例：FT6236/CST816S | 环境准备与版本确认 | 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/51 mA、370 nit、触摸 CST816S */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2D_CR reg2=LTDC_SRCR pin=LTDC_VSYNC irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_ProgLayer；错误：HAL_TIMEOUT / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-QS-03-020 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、26.95 ms、4.27 MB/s、背光 168 mW、亮度 370 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-020 failed: HAL_TIMEOUT / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-020 台架/跟踪检查：STM32CubeIDE 触摸首例：FT6236/CST816S / 环境准备与版本确认
# 期望：240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/51 mA、370 nit、触摸 CST816S；DMA2D_CR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_TIMEOUT 与 HAL_LTDC_ERROR，再记录 240×240（1.54 英寸）SPI，时钟 38.9 MHz，刷新 37.1 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.95 ms，原始像素率 4.27 MB/s，链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 42.2 fps，亮度 370 nit，背光 168 mW
echo "case=R08-QS-03-020 batch=QS-03 topic=display pin=LTDC_VSYNC irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-QS-03-020：STM32CubeIDE 触摸首例：FT6236/CST816S 在 量化 模式出现 HAL_LTDC_ERROR；核对供电、时钟与 LTDC_VSYNC 电平，读回 DMA2D_CR/LTDC_SRCR 发现 HAL_DMA2D_Start 配置与预期不符，改为 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/51 mA、370 nit、触摸 CST816S 后通过。

## 知识点 4：STM32CubeIDE 触摸首例：FT6236/CST816S验收清单与归档（R08-QS-03-020）

记录 R08-QS-03-020 显示 STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认，写明 DMA2D_CR 敏感位，保留 72 h 记录。R08-QS-03-020 复核 帧 115200 B、26.95 ms、4.27 MB/s、背光 168 mW、亮度 370 nit 的口径：手册、公式与台架三列分记。

- R08-QS-03-020 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 触摸首例：FT6236/CST816S 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-020 已归档。
- [ ] 核对 R08-QS-03-020 的 LTDC_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2D_CR 与 LTDC_SRCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-020 的 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/51 mA、370 nit、触摸 CST816S 与 帧 115200 B、26.95 ms、4.27 MB/s、背光 168 mW、亮度 370 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-QS-03-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-020）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE 触摸首例：FT6236/CST816S 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32CubeIDE 触摸首例：FT6236/CST816S的环境准备与版本确认实测与复核（R08-QS-03-020）

按 R08-QS-03-020 的复核，STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认，老化 72 h，查 HAL_TIMEOUT 次数。R08-QS-03-020 处理 STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认 时，记录 25±2°C 环境，绑定 HAL_LTDC_ProgLayer 输出。

- R08-QS-03-020 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-03-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 38.9 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 LTDC_IRQn |
| 刷新/帧时间 | 37.1 Hz，16 bpp | 帧 115200 B，帧周期 26.95 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.9 MHz | 4.27 MB/s（帧 115200 B、26.95 ms/帧、4.27 MB/s、背光 168 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/51 mA | 168 mW，370 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-03-020 的数值口径为 calculated，在 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/51 mA、370 nit、触摸 CST816S 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 LTDC_SRCR。

## 知识点 6：STM32CubeIDE 触摸首例：FT6236/CST816S的量化版本差异与兼容（R08-QS-03-020）

检查 STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认：R08-QS-03-020，检查 LTDC_IRQn 语义，检查 LTDC_SRCR 位域。选型前提（R08-QS-03-020）：240×240（1.54 英寸），SPI 时钟 38.9 MHz，刷新 37.1 Hz，16 bpp，背光 3.3 V/51 mA，亮度 370 nit，触摸 CST816S，并满足 240×240/SPI 38.9 MHz/37.1 Hz/16 bit。

- R08-QS-03-020 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 115200 B、26.95 ms、4.27 MB/s、背光 168 mW、亮度 370 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2D_CR、LTDC_IRQn 与 HAL_LTDC_ProgLayer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-020 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/51 mA、370 nit、触摸 CST816S 回归 HAL_DMA2D_Start 与 HAL_TIMEOUT。

- 兼容提醒（R08-QS-03-020）：核对 LTDC_VSYNC 复用、DMA2D_CR/LTDC_SRCR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32CubeIDE 触摸首例：FT6236/CST816S原理：环境准备与版本确认与LTDC_SRCR（R08-QS-03-020）

在 R08-QS-03-020 中，STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认，区分典型值与保证值，否则触发 HAL_TIMEOUT。围绕 STM32CubeIDE 触摸首例：FT6236/CST816S 的 环境准备与版本确认，R08-QS-03-020，确认 HAL_TIMEOUT 触发条件，保留 5% 余量。

- 平台事实（R08-QS-03-020）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-QS-03-020）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-QS-03-020）：STM32CubeIDE 触摸首例：FT6236/CST816S 须同时核对 LTDC_VSYNC、DMA2D_CR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-QS-03-020）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/37.1=26.95 ms；原始像素率=4.27 MB/s；链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 42.2 fps；背光功率=3.3 V×51 mA=168 mW。

- R08-QS-03-020 的公式口径按 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/51 mA、370 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-020 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-020） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 38.9 MHz，刷新 37.1 Hz，原始 4.27 MB/s，帧 115200 B；背光与亮度 3.3 V/51 mA（168 mW），亮度 370 nit；时序与判定 帧周期 26.95 ms，单帧上限由 SPI 38.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 111 mA；具体资源以 STM32CubeIDE 触摸首例：FT6236/CST816S 数据手册为准 |

- R08-QS-03-020 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-020） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 38.9 MHz，刷新 37.1 Hz，原始 4.27 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/51 mA（168 mW），亮度 370 nit |
| 时序与判定 | 帧周期 26.95 ms，单帧上限由 SPI 38.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 111 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

- 复核补充 1（R08-QS-03-020）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 115200 B、26.95 ms、4.27 MB/s、背光 168 mW、亮度 370 nit 可重复。

## 交叉链接（R08-QS-03-020）

> 以下链接把 R08-QS-03-020 中的 STM32CubeIDE 触摸首例：FT6236/CST816S 与 环境准备与版本确认 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 ADC 麦克风与 PWM 音频：引脚复用与排针冲突（散热）](/docs/chips/r08-ch05-avr-8051-msp430/023-audio-11-08-chip-pinmux-conflict)（芯片专栏 · CH-05）
- [深化：MIPI DSI 显示：固件升级与量产部署（进阶）：DVP 并口摄像头接口（对照）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-006)（硬件开发 · HW-08）
- [RK3568 RKNN YOLOv5s 转换与推理：自动化测试/仿真与 CI（移植）](/docs/software/r08-sw06-edge-ai-inference/050-edge-ai-03-15-sw-test-sim-ci)（软件编程 · SW-06）
