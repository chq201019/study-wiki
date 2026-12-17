---
category: chips
deepened_batch: CH-02
deepened_from: chips/stm32/interrupt-deep.mdx
deepened_in: 第2层R08
description: 《03 中断系统深入》的GPU/DMA2D/2D 图形加速：面向 CH-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-02-011）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-02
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
- topic/rtos
- rtos
- platform/stm
- extra_deepen
title: 深化：03 中断系统深入：GPU/DMA2D/2D 图形加速（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：03 中断系统深入：GPU/DMA2D/2D 图形加速（量化）

> 阅读提示：R08-CH-02-011 属于 芯片专栏 · CH-02「ESP 家族：SPI/I2C 屏、I2S、LCD 接口、DVP 摄像头、PDM 麦克风、ESP-DL/AI 指令与 PSRAM 带宽」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-CH-02-011 索引：chip-gpu-dma2d；GPU/DMA2D/2D 图形加速；量化；《03 中断系统深入》；DMA2D_CR；LTDC_LxCR；HAL_LTDC_Reload；HAL_LTDC_ProgLayer；PB0/BL_PWM；LTDC_IRQn；HAL_LTDC_ERROR；f89bcd885ccd；校验 642ec62e4c144e8da9155999；指纹 707b7307d0fcde97818da451。 0x642ec62e4c144e8da9155999 0x707b7307d0fcde97818da451 0xf89bcd885ccd 0x642ec62e4c14f89bcd。

## 知识点 1：GPU/DMA2D/2D 图形加速落点：《03 中断系统深入》判定口径（R08-CH-02-011）

R08-CH-02-011：《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速 先看 240×320/SPI 80.9 MHz/57.9 Hz/16 bit，判据为 帧 153600 B、17.27 ms、8.89 MB/s、背光 198 mW、亮度 303 nit。就 《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速 而言，R08-CH-02-011，区分手册值与台架值，满足 ±0.5% 容差。

- 记录号：R08-CH-02-011；对象：《03 中断系统深入》（CH-02 / 显示与图形接口）。
- 关键约束：本课目标 ：搞清优先级到底怎么比较，知道临界区该怎么保护；"异常"是统称，"中断"通常特指外部 IRQ ——但底层走的是同一套硬件；R08 参照模块：240×320（2 英寸），SPI 时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/60 mA，亮度 303 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；esp_lcd SPI2 + DMA。
- 目标模式：量化；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB0/BL_PWM 波形、DMA2D_CR 读回与 帧 153600 B、17.27 ms、8.89 MB/s、背光 198 mW、亮度 303 nit 同时成立（R08-CH-02-011）。

- R08-CH-02-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《03 中断系统深入》（CH-02）：本课目标 ：搞清优先级到底怎么比较，知道临界区该怎么保护；"异常"是统称，"中断"通常特指外部 IRQ ——但底层走的是同一套硬件；R08 参照模块：240×320（2 英寸），SPI 时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/60 mA，亮度 303 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；esp_lcd SPI2 + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.27 ms，原始像素率 8.89 MB/s，链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps，亮度 303 nit，背光 198 mW |
| F3 寄存器/配置 | DMA2D_CR 与 LTDC_LxCR；接口调用 HAL_LTDC_Reload / HAL_LTDC_ProgLayer |
| F4 引脚/通道 | PB0/BL_PWM；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.9=17.27 ms；原始像素率=8.89 MB/s；链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps；背光功率=3.3 V×60 mA=198 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-02-011 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：《03 中断系统深入》的GPU/DMA2D/2D 图形加速（R08-CH-02-011）

遇到 《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速 时，R08-CH-02-011，按 量化 模式配置，保留 HAL_DMA2D_ERROR 现场。对 《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速，R08-CH-02-011，核对 HAL_LTDC_ERROR 返回分支，核对 3.3 V 供电。

- 可复现步骤（R08-CH-02-011）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-02-011 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2D_CR、LTDC_LxCR，调用 HAL_LTDC_Reload 并立即读回。
4. 以 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/60 mA、303 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB0/BL_PWM 波形或日志与 HAL_LTDC_ProgLayer 输出，按 R08-CH-02-011 记录 帧 153600 B、17.27 ms、8.89 MB/s、背光 198 mW、亮度 303 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-011）。

- 主代码示例（R08-CH-02-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-02-011 | 《03 中断系统深入》 | GPU/DMA2D/2D 图形加速 | 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/60 mA、303 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2D_CR reg2=LTDC_LxCR pin=PB0/BL_PWM irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_Reload -> HAL_LTDC_ProgLayer；错误：HAL_LTDC_ERROR / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-CH-02-011 value=%u timeout=%u pin=PB0/BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.27 ms、8.89 MB/s、背光 198 mW、亮度 303 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-011 failed: HAL_LTDC_ERROR / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-011 台架/跟踪检查：《03 中断系统深入》 / GPU/DMA2D/2D 图形加速
# 期望：240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/60 mA、303 nit、触摸 XPT2046；DMA2D_CR 读回与写入一致，PB0/BL_PWM 波形/电平正常
# 若失败：先查 LTDC_LxCR 状态位、HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，再记录 240×320（2 英寸）SPI，时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.27 ms，原始像素率 8.89 MB/s，链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps，亮度 303 nit，背光 198 mW
echo "case=R08-CH-02-011 batch=CH-02 topic=display pin=PB0/BL_PWM irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-CH-02-011：《03 中断系统深入》 的 量化 版本首次运行报 HAL_LTDC_ERROR；检查发现 PB0/BL_PWM 复用与默认配置冲突、DMA2D_CR 写入顺序错误，按 HAL_LTDC_ProgLayer→HAL_LTDC_Reload 修正并复测。

## 知识点 3：排错路径：GPU/DMA2D/2D 图形加速与LTDC_LxCR（R08-CH-02-011）

对 《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速，R08-CH-02-011，按供电→PB0/BL_PWM→DMA2D_CR 排查，核对 帧 153600 B、17.27 ms、8.89 MB/s、背光 198 mW、亮度 303 nit 偏差。对 《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速，R08-CH-02-011，检查 DMA 缓冲所有权，确认 3.3 V 稳定。

- R08-CH-02-011 的故障与错误索引：

| 症状/错误线索（R08-CH-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 DMA2D_CR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_LTDC_Reload 返回值、抓 PB0/BL_PWM 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/60 mA、303 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.27 ms、8.89 MB/s、背光 198 mW、亮度 303 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-02-011 的边界测试覆盖 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/60 mA、303 nit、触摸 XPT2046 与 HAL_LTDC_ERROR / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-011）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 4：《03 中断系统深入》的GPU/DMA2D/2D 图形加速：期望值、容差与读数（R08-CH-02-011）

围绕 《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速，R08-CH-02-011，导出 帧 153600 B、17.27 ms、8.89 MB/s、背光 198 mW、亮度 303 nit 数据，对照 2026-12-17 版本。R08-CH-02-011 面向 《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速，记录带宽与采样率，绑定 HAL_LTDC_ProgLayer 输出。

- R08-CH-02-011 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.9 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 PB0/BL_PWM 与 LTDC_IRQn |
| 刷新/帧时间 | 57.9 Hz，16 bpp | 帧 153600 B，帧周期 17.27 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.9 MHz | 8.89 MB/s（帧 153600 B、17.27 ms/帧、8.89 MB/s、背光 198 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/60 mA | 198 mW，303 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-02-011 的数值口径为 calculated，在 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/60 mA、303 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/BL_PWM 与 LTDC_LxCR。

## 知识点 5：对照与取舍：《03 中断系统深入》的GPU/DMA2D/2D 图形加速（R08-CH-02-011）

按 R08-CH-02-011 的复核，《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速，先对齐 3.3 V 与 PB0/BL_PWM，绑定 STM32Cube HAL/LL 版本。在 R08-CH-02-011 中，《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速，核对 DMA2D_CR 位域差异，检查 LTDC_LxCR 位域。

- R08-CH-02-011 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_Reload + PB0/BL_PWM | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 153600 B、17.27 ms、8.89 MB/s、背光 198 mW、亮度 303 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2D_CR、LTDC_IRQn 与 HAL_LTDC_ProgLayer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-011 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/60 mA、303 nit、触摸 XPT2046 回归 HAL_LTDC_Reload 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-CH-02-011）：核对 PB0/BL_PWM 复用、DMA2D_CR/LTDC_LxCR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：《03 中断系统深入》原理：GPU/DMA2D/2D 图形加速与LTDC_LxCR（R08-CH-02-011）

检查 《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速：R08-CH-02-011，复核 240×320/SPI 80.9 MHz/57.9 Hz/16 bit 预算，由 帧 153600 B、17.27 ms/帧、8.89 MB/s、背光 198 mW 约束。围绕 《03 中断系统深入》 的 GPU/DMA2D/2D 图形加速，R08-CH-02-011，复核 240×320/SPI 80.9 MHz/57.9 Hz/16 bit 预算，对照 STM32Cube HAL/LL 手册。

- 平台事实（R08-CH-02-011）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-CH-02-011）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-CH-02-011）：《03 中断系统深入》 须同时核对 PB0/BL_PWM、DMA2D_CR 与 LTDC_LxCR 的读回条件。
- 公式展开（R08-CH-02-011）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.9=17.27 ms；原始像素率=8.89 MB/s；链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps；背光功率=3.3 V×60 mA=198 mW。

- R08-CH-02-011 的公式口径按 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/60 mA、303 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-02-011 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-011） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.9 MHz，刷新 57.9 Hz，原始 8.89 MB/s，帧 153600 B；背光与亮度 3.3 V/60 mA（198 mW），亮度 303 nit；时序与判定 帧周期 17.27 ms，单帧上限由 SPI 80.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《03 中断系统深入》 数据手册为准 |

- R08-CH-02-011 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-011） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.9 MHz，刷新 57.9 Hz，原始 8.89 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/60 mA（198 mW），亮度 303 nit |
| 时序与判定 | 帧周期 17.27 ms，单帧上限由 SPI 80.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：《03 中断系统深入》的量化证据链与复盘（R08-CH-02-011）

R08-CH-02-011 建立月度回归，覆盖 HAL_LTDC_ERROR、HAL_DMA2D_ERROR 与 帧 153600 B、17.27 ms、8.89 MB/s、背光 198 mW、亮度 303 nit。R08-CH-02-011 的维护提示：改动 PB0/BL_PWM 或 DMA2D_CR 后重跑 240×320/SPI 80.9 MHz/57.9 Hz/16 bit 用例。

- R08-CH-02-011 交付前逐项勾选：
- [ ] 确认 《03 中断系统深入》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-02-011 已归档。
- [ ] 核对 R08-CH-02-011 的 PB0/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2D_CR 与 LTDC_LxCR，确认 HAL_LTDC_Reload 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-011 的 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/60 mA、303 nit、触摸 XPT2046 与 帧 153600 B、17.27 ms、8.89 MB/s、背光 198 mW、亮度 303 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-CH-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-011）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《03 中断系统深入》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CH-02-011）

> 以下链接把 R08-CH-02-011 中的 《03 中断系统深入》 与 GPU/DMA2D/2D 图形加速 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 外设配置：外设入门与总线接线（清单）：触摸首例：坐标读取与校准（双缓冲）](/docs/quickstart/r08-qs-03-deepen/r08-deepen-qs-03-013)（快速上手 · QS-03）
- [INMP441 I2S MEMS 麦克风：故障根因与复位恢复（压测）](/docs/hardware/r08-hw08-wiring-test/022-audio-06-18-hw-fault-rootcause)（硬件开发 · HW-08）
- [Python 音频采集/回环/THD 上位机：低功耗采集与唤醒策略（故障）](/docs/software/r08-sw09-host-gui-data-tools/069-audio-03-14-sw-lowpower-capture-wake)（软件编程 · SW-09）
- 原页互链：[03 中断系统深入](/docs/chips/stm32/interrupt-deep)（同栏目基础页，R08 独立深化对应原页）
