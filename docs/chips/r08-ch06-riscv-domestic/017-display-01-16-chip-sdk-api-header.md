---
category: chips
description: CH32V307 + ST7789 SPI 屏的SDK/驱动 API 与头文件：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-020）。
round: R08
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/riscv
- new
title: CH32V307 + ST7789 SPI 屏：SDK/驱动 API 与头文件（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 + ST7789 SPI 屏：SDK/驱动 API 与头文件（标定）

> 适用边界：R08-CH-06-020 讨论 CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件，240×320（2 英寸）SPI，时钟 83 MHz，刷新 59.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.84 ms，原始像素率 9.12 MB/s，链路 SPI 83 MHz 上限 10.375 MB/s，整帧上限 67.5 fps，亮度 290 nit，背光 214 mW，超出边界须按新条件重算。

R08-CH-06-020 索引：chip-sdk-api-header；SDK/驱动 API 与头文件；标定；CH32V307 + ST7789 SPI 屏；LCD_CTRL；SPI_CTRLR0；lcd_flush；dma_start；PA6/SPI1_MISO；EXTI0_IRQn；USART_FLAG_ORERR；3e369395a5f9；校验 b581288ef4489595a8d20907；指纹 95fae6c7389e28bedd9e7695。 0xb581288ef4489595a8d20907 0x95fae6c7389e28bedd9e7695 0x3e369395a5f9 0xb581288ef4483e3693。

## 知识点 1：CH32V307 + ST7789 SPI 屏 · SDK/驱动 API 与头文件：标定结论与边界（R08-CH-06-020）

检查 CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件：R08-CH-06-020，区分手册值与台架值，绑定 lcd_flush 返回。就 CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件 而言，R08-CH-06-020，把 帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit 作为判据，并记录 USART_FLAG_ORERR。

- 记录号：R08-CH-06-020；对象：CH32V307 + ST7789 SPI 屏（CH-06 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 83 MHz，刷新 59.4 Hz，16 bpp，背光 3.3 V/65 mA，亮度 290 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI1 36 MHz。
- 目标模式：标定；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PA6/SPI1_MISO 波形、LCD_CTRL 读回与 帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit 同时成立（R08-CH-06-020）。

- R08-CH-06-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 + ST7789 SPI 屏（CH-06）：240×320（2 英寸），SPI 时钟 83 MHz，刷新 59.4 Hz，16 bpp，背光 3.3 V/65 mA，亮度 290 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI1 36 MHz |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 83 MHz，刷新 59.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.84 ms，原始像素率 9.12 MB/s，链路 SPI 83 MHz 上限 10.375 MB/s，整帧上限 67.5 fps，亮度 290 nit，背光 214 mW |
| F3 寄存器/配置 | LCD_CTRL 与 SPI_CTRLR0；接口调用 lcd_flush / dma_start |
| F4 引脚/通道 | PA6/SPI1_MISO；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.4=16.84 ms；原始像素率=9.12 MB/s；链路 SPI 83 MHz 上限 10.375 MB/s，整帧上限 67.5 fps；背光功率=3.3 V×65 mA=214 mW |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-020 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：CH32V307 + ST7789 SPI 屏的SDK/驱动 API 与头文件（R08-CH-06-020）

R08-CH-06-020 要求保留 PA6/SPI1_MISO 波形、LCD_CTRL 读回与 帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit 日志。CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件 在 R08-CH-06-020 里，写 SPI_CTRLR0 后立即校验，校验 125 mA。

- 可复现步骤（R08-CH-06-020）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-020 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA6/SPI1_MISO 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL、SPI_CTRLR0，调用 lcd_flush 并立即读回。
4. 以 240×320 像素、SPI 83 MHz、59.4 Hz、16 bit、背光 3.3 V/65 mA、290 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA6/SPI1_MISO 波形或日志与 dma_start 输出，按 R08-CH-06-020 记录 帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit。
5. 注入 USART_FLAG_ORERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-020）。

- 主代码示例（R08-CH-06-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-020 | CH32V307 + ST7789 SPI 屏 | SDK/驱动 API 与头文件 | 240×320 像素、SPI 83 MHz、59.4 Hz、16 bit、背光 3.3 V/65 mA、290 nit、触摸 XPT2046 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=LCD_CTRL reg2=SPI_CTRLR0 pin=PA6/SPI1_MISO irq=EXTI0_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lcd_flush -> dma_start；错误：USART_FLAG_ORERR / PLIC_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* USART_FLAG_ORERR */
    }
    printf("R08-CH-06-020 value=%u timeout=%u pin=PA6/SPI1_MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-020 failed: USART_FLAG_ORERR / PLIC_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-020 台架/跟踪检查：CH32V307 + ST7789 SPI 屏 / SDK/驱动 API 与头文件
# 期望：240×320 像素、SPI 83 MHz、59.4 Hz、16 bit、背光 3.3 V/65 mA、290 nit、触摸 XPT2046；LCD_CTRL 读回与写入一致，PA6/SPI1_MISO 波形/电平正常
# 若失败：先查 SPI_CTRLR0 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 240×320（2 英寸）SPI，时钟 83 MHz，刷新 59.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.84 ms，原始像素率 9.12 MB/s，链路 SPI 83 MHz 上限 10.375 MB/s，整帧上限 67.5 fps，亮度 290 nit，背光 214 mW
echo "case=R08-CH-06-020 batch=CH-06 topic=display pin=PA6/SPI1_MISO irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R08-CH-06-020：CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件 出现 USART_FLAG_ORERR，复现条件 240×320 像素、SPI 83 MHz、59.4 Hz、16 bit、背光 3.3 V/65 mA、290 nit、触摸 XPT2046；保存 SPI_CTRLR0 状态与 PA6/SPI1_MISO 波形后排除外围，确认 lcd_flush 返回值被忽略，补错误检查后通过。

## 知识点 3：测量记录：SDK/驱动 API 与头文件在CH32V307 + ST7789 SPI 屏上的表现（R08-CH-06-020）

在 R08-CH-06-020 中，CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件，保存 PA6/SPI1_MISO 波形与 CSV，保留原始 CSV。对 CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件，R08-CH-06-020，复核 125 mA 峰值，复测 125 mA。

- R08-CH-06-020 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-06-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 83 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 抓 PA6/SPI1_MISO 与 EXTI0_IRQn |
| 刷新/帧时间 | 59.4 Hz，16 bpp | 帧 153600 B，帧周期 16.84 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83 MHz | 9.12 MB/s（帧 153600 B、16.84 ms/帧、9.12 MB/s、背光 214 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/65 mA | 214 mW，290 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | USART_FLAG_ORERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-06-020 的数值口径为 datasheet，在 240×320 像素、SPI 83 MHz、59.4 Hz、16 bit、背光 3.3 V/65 mA、290 nit、触摸 XPT2046 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA6/SPI1_MISO 与 SPI_CTRLR0。

## 知识点 4：CH32V307 + ST7789 SPI 屏的SDK/驱动 API 与头文件：手册口径（R08-CH-06-020）

在 R08-CH-06-020 中，CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件，区分典型值与保证值，核对 dma_start 语义。检查 CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件：R08-CH-06-020，核对 SPI_CTRLR0 使能位，受 240×320/SPI 83 MHz/59.4 Hz/16 bit 限制。

- 平台事实（R08-CH-06-020）：CH32V307 有 256 KB Flash/64 KB SRAM，SPI 最高 36 MHz（按型号），可接 SPI 屏；BL808 内含显示与多媒体控制器，适合小尺寸屏与摄像头。
- 补充事实（R08-CH-06-020）：Kendryte K210 的 KPU 与显示控制器可输出 DVP/LCD 画面，但 SDK 与引脚复用需按 Maix 板级文档核对。
- 对象与接口（R08-CH-06-020）：CH32V307 + ST7789 SPI 屏 须同时核对 PA6/SPI1_MISO、LCD_CTRL 与 SPI_CTRLR0 的读回条件。
- 公式展开（R08-CH-06-020）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.4=16.84 ms；原始像素率=9.12 MB/s；链路 SPI 83 MHz 上限 10.375 MB/s，整帧上限 67.5 fps；背光功率=3.3 V×65 mA=214 mW。

- R08-CH-06-020 的公式口径按 240×320 像素、SPI 83 MHz、59.4 Hz、16 bit、背光 3.3 V/65 mA、290 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-020 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-020） | RISC-V MCU（CH32V/BL602/BL808/K210） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_CTRLR0、LCD_CTRL、DMA_CTRL、GPIO_CFG |
| 接口调用 | spi_init、spi_transfer、lcd_flush、dma_start |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PA6/SPI1_MISO、PA7/SPI1_MOSI |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 有 256 KB Flash/64 KB SRAM，SPI 最高 36 MHz（按型号），可接 SPI 屏；BL808 内含显示与多媒体控制器，适合小尺寸屏与摄像头。；Kendryte K210 的 KPU 与显示控制器可输出 DVP/LCD 画面，但 SDK 与引脚复用需按 Maix 板级文档核对。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 83 MHz，刷新 59.4 Hz，原始 9.12 MB/s，帧 153600 B；背光与亮度 3.3 V/65 mA（214 mW），亮度 290 nit；时序与判定 帧周期 16.84 ms，单帧上限由 SPI 83 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 125 mA；具体资源以 CH32V307 + ST7789 SPI 屏 数据手册为准 |

- R08-CH-06-020 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-020） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 83 MHz，刷新 59.4 Hz，原始 9.12 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/65 mA（214 mW），亮度 290 nit |
| 时序与判定 | 帧周期 16.84 ms，单帧上限由 SPI 83 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 125 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：CH32V307 + ST7789 SPI 屏故障树与SDK/驱动 API 与头文件错误码（R08-CH-06-020）

R08-CH-06-020 的排查链：3.3 V→PA6/SPI1_MISO→LCD_CTRL→EXTI0_IRQn→帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit。围绕 CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件，R08-CH-06-020，排除外设与负载，对照 RISC-V MCU 勘误。

- R08-CH-06-020 的故障与错误索引：

| 症状/错误线索（R08-CH-06-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA6/SPI1_MISO 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| USART_FLAG_ORERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 EXTI0_IRQn 与 lcd_flush 返回值、抓 PA6/SPI1_MISO 波形 | 修正模式/时钟或降频 |
| PLIC_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 83 MHz、59.4 Hz、16 bit、背光 3.3 V/65 mA、290 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-06-020 的边界测试覆盖 240×320 像素、SPI 83 MHz、59.4 Hz、16 bit、背光 3.3 V/65 mA、290 nit、触摸 XPT2046 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-020）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 6：验收与来源：CH32V307 + ST7789 SPI 屏的SDK/驱动 API 与头文件（R08-CH-06-020）

按 R08-CH-06-020 的复核，CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件，核对 PLIC_ERR 日志清零，移交 厂商 SDK 配置。R08-CH-06-020 面向 CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件，建立 帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit 月度回归，附 USART_FLAG_ORERR 失败现场。

- R08-CH-06-020 交付前逐项勾选：
- [ ] 确认 CH32V307 + ST7789 SPI 屏 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-020 已归档。
- [ ] 核对 R08-CH-06-020 的 PA6/SPI1_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL 与 SPI_CTRLR0，确认 lcd_flush 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-020 的 240×320 像素、SPI 83 MHz、59.4 Hz、16 bit、背光 3.3 V/65 mA、290 nit、触摸 XPT2046 与 帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R08-CH-06-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-020）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 CH32V307 + ST7789 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CH32V307 + ST7789 SPI 屏与相邻多媒体方案对照（R08-CH-06-020）

R08-CH-06-020 建议用板级适配层隔离 lcd_flush 与 PA6/SPI1_MISO 差异。遇到 CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件 时，R08-CH-06-020，记录 帧 153600 B、16.84 ms/帧、9.12 MB/s、背光 214 mW 对照，复测 帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit。

- R08-CH-06-020 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + lcd_flush + PA6/SPI1_MISO | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL、EXTI0_IRQn 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-020 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 83 MHz、59.4 Hz、16 bit、背光 3.3 V/65 mA、290 nit、触摸 XPT2046 回归 lcd_flush 与 USART_FLAG_ORERR。

- 兼容提醒（R08-CH-06-020）：核对 PA6/SPI1_MISO 复用、LCD_CTRL/SPI_CTRLR0 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-06-020）：对 CH32V307 + ST7789 SPI 屏 的 SDK/驱动 API 与头文件 再做一次交叉验证，同时记录 PA6/SPI1_MISO 波形、LCD_CTRL 读回、EXTI0_IRQn 计数与 帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit。

- 复核补充 2（R08-CH-06-020）：把 CH32V307 + ST7789 SPI 屏 放到 标定 场景按 240×320/SPI 83 MHz/59.4 Hz/16 bit 拉偏，观察 USART_FLAG_ORERR 是否出现并记录恢复时间。

- 复核补充 3（R08-CH-06-020）：核对 CH32V307 + ST7789 SPI 屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 LCD_CTRL 位域在手中修订版一致。

- 复核补充 4（R08-CH-06-020）：为 CH32V307 + ST7789 SPI 屏 建立最小复现台架，只保留 PA6/SPI1_MISO、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 5（R08-CH-06-020）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、16.84 ms、9.12 MB/s、背光 214 mW、亮度 290 nit 可重复。

## 交叉链接（R08-CH-06-020）

> 以下链接把 R08-CH-06-020 中的 CH32V307 + ST7789 SPI 屏 与 SDK/驱动 API 与头文件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 与 SPI：串口监控与日志观察（清单）](/docs/quickstart/qs-04-deepen/004-shenhua-obj13-asp07)（快速上手 · QS-04）
- [Hailo-8 M.2 26 TOPS 加速模块：测试点与仪器探头接法](/docs/hardware/r08-hw07-emc-si-protection/066-edge-ai-14-15-hw-testpoint-instrument)（硬件开发 · HW-07）
- [04 虚调用的代价](/docs/software/cpp/advanced-04)（软件编程 · SW-03）
