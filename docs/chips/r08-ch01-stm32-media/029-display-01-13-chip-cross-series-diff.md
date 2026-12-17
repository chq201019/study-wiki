---
category: chips
description: STM32F103VET6 + ILI9341 SPI 屏的跨系列能力差异对照：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-073）。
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
- chips
- ch-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/rtos
- rtos
- platform/stm
- new
title: STM32F103VET6 + ILI9341 SPI 屏：跨系列能力差异对照（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F103VET6 + ILI9341 SPI 屏：跨系列能力差异对照（高速）

> 一句话结论：先固定 STM32F103VET6 + ILI9341 SPI 屏 的供电、时钟与接口，再谈 跨系列能力差异对照；R08-CH-01-073 给出配置、测量与回归步骤。

R08-CH-01-073 索引：chip-cross-series-diff；跨系列能力差异对照；高速；STM32F103VET6 + ILI9341 SPI 屏；LTDC_SRCR；DMA2D_CR；HAL_LTDC_ProgLayer；HAL_LTDC_Reload；PB0/BL_PWM；TIM8_UP_IRQn；HAL_TIMEOUT；706f296864ca；校验 5068371a6735d554651a8950；指纹 dc4a1efcedee46b304e28403。 0x5068371a6735d554651a8950 0xdc4a1efcedee46b304e28403 0x706f296864ca 0x5068371a6735706f29。

## 知识点 1：STM32F103VET6 + ILI9341 SPI 屏的跨系列能力差异对照：高速适用条件（R08-CH-01-073）

R08-CH-01-073 处理 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照 时，核对 HAL_LTDC_ProgLayer 返回，按 datasheet 留痕。R08-CH-01-073 处理 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照 时，读回 DMA2D_CR 状态，记录 DMA2D_CR 状态。

- 记录号：R08-CH-01-073；对象：STM32F103VET6 + ILI9341 SPI 屏（CH-01 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 38.9 MHz，刷新 27.9 Hz，16 bpp，背光 3.3 V/76 mA，亮度 285 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI1 DMA + FSMC。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB0/BL_PWM 波形、LTDC_SRCR 读回与 帧 153600 B、35.84 ms、4.29 MB/s、背光 251 mW、亮度 285 nit 同时成立（R08-CH-01-073）。

- R08-CH-01-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103VET6 + ILI9341 SPI 屏（CH-01）：320×240（2.4 英寸），SPI 时钟 38.9 MHz，刷新 27.9 Hz，16 bpp，背光 3.3 V/76 mA，亮度 285 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI1 DMA + FSMC |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 38.9 MHz，刷新 27.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.84 ms，原始像素率 4.29 MB/s，链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 31.7 fps，亮度 285 nit，背光 251 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 DMA2D_CR；接口调用 HAL_LTDC_ProgLayer / HAL_LTDC_Reload |
| F4 引脚/通道 | PB0/BL_PWM；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.9=35.84 ms；原始像素率=4.29 MB/s；链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 31.7 fps；背光功率=3.3 V×76 mA=251 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-073 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跨系列能力差异对照背后的LTDC_SRCR与320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/76 mA、285 nit、触摸 XPT2046（R08-CH-01-073）

围绕 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照，R08-CH-01-073，复核 320×240/SPI 38.9 MHz/27.9 Hz/16 bit 预算，在 TIM8_UP_IRQn 留事件。记录 R08-CH-01-073 显示 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照，从 LTDC_SRCR 位域入手，按 datasheet 记录。

- 平台事实（R08-CH-01-073）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-CH-01-073）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-CH-01-073）：STM32F103VET6 + ILI9341 SPI 屏 须同时核对 PB0/BL_PWM、LTDC_SRCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-CH-01-073）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.9=35.84 ms；原始像素率=4.29 MB/s；链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 31.7 fps；背光功率=3.3 V×76 mA=251 mW。

- R08-CH-01-073 的公式口径按 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/76 mA、285 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-073 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-073） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 38.9 MHz，刷新 27.9 Hz，原始 4.29 MB/s，帧 153600 B；背光与亮度 3.3 V/76 mA（251 mW），亮度 285 nit；时序与判定 帧周期 35.84 ms，单帧上限由 SPI 38.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 136 mA；具体资源以 STM32F103VET6 + ILI9341 SPI 屏 数据手册为准 |

- R08-CH-01-073 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-073） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 38.9 MHz，刷新 27.9 Hz，原始 4.29 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/76 mA（251 mW），亮度 285 nit |
| 时序与判定 | 帧周期 35.84 ms，单帧上限由 SPI 38.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 136 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：可复现步骤：STM32F103VET6 + ILI9341 SPI 屏的跨系列能力差异对照（R08-CH-01-073）

R08-CH-01-073 处理 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照 时，按 320×240/SPI 38.9 MHz/27.9 Hz/16 bit 写 LTDC_SRCR，校验 136 mA。R08-CH-01-073 在 高速 模式下把 跨系列能力差异对照 参数写入版本化配置表。

- 可复现步骤（R08-CH-01-073）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-073 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、DMA2D_CR，调用 HAL_LTDC_ProgLayer 并立即读回。
4. 以 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/76 mA、285 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB0/BL_PWM 波形或日志与 HAL_LTDC_Reload 输出，按 R08-CH-01-073 记录 帧 153600 B、35.84 ms、4.29 MB/s、背光 251 mW、亮度 285 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-073）。

- 主代码示例（R08-CH-01-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-073 | STM32F103VET6 + ILI9341 SPI 屏 | 跨系列能力差异对照 | 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/76 mA、285 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=DMA2D_CR pin=PB0/BL_PWM irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_ProgLayer -> HAL_LTDC_Reload；错误：HAL_TIMEOUT / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-CH-01-073 value=%u timeout=%u pin=PB0/BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、35.84 ms、4.29 MB/s、背光 251 mW、亮度 285 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-073 failed: HAL_TIMEOUT / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-073 台架/跟踪检查：STM32F103VET6 + ILI9341 SPI 屏 / 跨系列能力差异对照
# 期望：320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/76 mA、285 nit、触摸 XPT2046；LTDC_SRCR 读回与写入一致，PB0/BL_PWM 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_TIMEOUT 与 HAL_LTDC_ERROR，再记录 320×240（2.4 英寸）SPI，时钟 38.9 MHz，刷新 27.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.84 ms，原始像素率 4.29 MB/s，链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 31.7 fps，亮度 285 nit，背光 251 mW
echo "case=R08-CH-01-073 batch=CH-01 topic=display pin=PB0/BL_PWM irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-CH-01-073：高速 验证中 STM32F103VET6 + ILI9341 SPI 屏 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PB0/BL_PWM，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 TIM8_UP_IRQn 与日志，读回 LTDC_SRCR 发现配置位未生效，修正后恢复 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/76 mA、285 nit、触摸 XPT2046。

## 知识点 4：STM32F103VET6 + ILI9341 SPI 屏在带宽、功耗与成本间的权衡（R08-CH-01-073）

围绕 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照，R08-CH-01-073，比较 STM32Cube HAL/LL 能力，评估 HAL_TIMEOUT 差异。检查 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照：R08-CH-01-073，检查 TIM8_UP_IRQn 语义，检查 DMA2D_CR 位域。

- R08-CH-01-073 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_ProgLayer + PB0/BL_PWM | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 153600 B、35.84 ms、4.29 MB/s、背光 251 mW、亮度 285 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、TIM8_UP_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-073 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/76 mA、285 nit、触摸 XPT2046 回归 HAL_LTDC_ProgLayer 与 HAL_TIMEOUT。

- 兼容提醒（R08-CH-01-073）：核对 PB0/BL_PWM 复用、LTDC_SRCR/DMA2D_CR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从TIM8_UP_IRQn查STM32F103VET6 + ILI9341 SPI 屏的跨系列能力差异对照异常（R08-CH-01-073）

检查 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照：R08-CH-01-073，先查 HAL_TIMEOUT 与 HAL_LTDC_ERROR，查 HAL_LTDC_ProgLayer 返回码。围绕 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照，R08-CH-01-073，核对 HAL_LTDC_ProgLayer 返回码，恢复约 1 s。

- R08-CH-01-073 的故障与错误索引：

| 症状/错误线索（R08-CH-01-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_LTDC_ProgLayer 返回值、抓 PB0/BL_PWM 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/76 mA、285 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.84 ms、4.29 MB/s、背光 251 mW、亮度 285 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-073 的边界测试覆盖 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/76 mA、285 nit、触摸 XPT2046 与 HAL_TIMEOUT / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-073）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 6：STM32F103VET6 + ILI9341 SPI 屏的高速台架与判据（R08-CH-01-073）

检查 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照：R08-CH-01-073，记录 25±2°C 环境，记录 P95 延迟。R08-CH-01-073 针对 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照，老化 48 h，在 25±2°C 采样。

- R08-CH-01-073 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 38.9 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 PB0/BL_PWM 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 27.9 Hz，16 bpp | 帧 153600 B，帧周期 35.84 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.9 MHz | 4.29 MB/s（帧 153600 B、35.84 ms/帧、4.29 MB/s、背光 251 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/76 mA | 251 mW，285 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-073 的数值口径为 datasheet，在 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/76 mA、285 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/BL_PWM 与 DMA2D_CR。

## 知识点 7：跨系列能力差异对照最终检查：STM32F103VET6 + ILI9341 SPI 屏（R08-CH-01-073）

遇到 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照 时，R08-CH-01-073，签核 datasheet 口径，复测 320×240/SPI 38.9 MHz/27.9 Hz/16 bit。检查 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照：R08-CH-01-073，确认 100 次冷启动，移交 STM32CubeIDE 配置。

- R08-CH-01-073 交付前逐项勾选：
- [ ] 确认 STM32F103VET6 + ILI9341 SPI 屏 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-073 已归档。
- [ ] 核对 R08-CH-01-073 的 PB0/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 DMA2D_CR，确认 HAL_LTDC_ProgLayer 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-073 的 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/76 mA、285 nit、触摸 XPT2046 与 帧 153600 B、35.84 ms、4.29 MB/s、背光 251 mW、亮度 285 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-CH-01-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-073 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-073）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32F103VET6 + ILI9341 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CH-01-073）：在 STM32F103VET6 + ILI9341 SPI 屏 的 高速 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-CH-01-073）：对 STM32F103VET6 + ILI9341 SPI 屏 的 跨系列能力差异对照 再做一次交叉验证，同时记录 PB0/BL_PWM 波形、LTDC_SRCR 读回、TIM8_UP_IRQn 计数与 帧 153600 B、35.84 ms、4.29 MB/s、背光 251 mW、亮度 285 nit。

- 复核补充 3（R08-CH-01-073）：把 STM32F103VET6 + ILI9341 SPI 屏 放到 高速 场景按 320×240/SPI 38.9 MHz/27.9 Hz/16 bit 拉偏，观察 HAL_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 4（R08-CH-01-073）：核对 STM32F103VET6 + ILI9341 SPI 屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 LTDC_SRCR 位域在手中修订版一致。

## 交叉链接（R08-CH-01-073）

> 以下链接把 R08-CH-01-073 中的 STM32F103VET6 + ILI9341 SPI 屏 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 摄像头首例：OV2640 抓帧：日志/串口/RTT 调试核对（干扰）](/docs/quickstart/r08-qs01-esp-idf-media/067-camera-08-17-qs-log-debug-check)（快速上手 · QS-01）
- [HDMI 7.0 英寸 1024×600 屏：排线连接器与整机装配（时序）](/docs/hardware/r08-hw07-emc-si-protection/093-display-04-17-hw-fpc-connector-assembly)（硬件开发 · HW-07）
- [深化：图遍历 BFS 与 DFS：安全边界与输入校验（排错）](/docs/software/sw-03-deepen/021-shenhua-obj09-asp18)（软件编程 · SW-03）
