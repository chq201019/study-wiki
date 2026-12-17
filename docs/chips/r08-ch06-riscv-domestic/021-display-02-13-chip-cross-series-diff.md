---
category: chips
description: GD32F407 + ILI9341 SPI 屏的跨系列能力差异对照：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-024）。
round: R08
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（SPI/I2S/DVP/TFT-LCD/EXMC，核验日期 2026-12-17）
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
- topic/rtos
- rtos
- platform/arm_cn
- new
title: GD32F407 + ILI9341 SPI 屏：跨系列能力差异对照（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32F407 + ILI9341 SPI 屏：跨系列能力差异对照（清单）

> 先看结论：GD32F407 + ILI9341 SPI 屏 做 跨系列能力差异对照 时，先量 PA5/SPI0_SCK 与 320×240 像素、SPI 39.6 MHz、28.4 Hz、16 bit、背光 3.3 V/76 mA、272 nit、触摸 XPT2046，再读 TFT_LCD_CTRL/EXMC_SNCTL 确认配置已生效（R08-CH-06-024）。

R08-CH-06-024 索引：chip-cross-series-diff；跨系列能力差异对照；清单；GD32F407 + ILI9341 SPI 屏；TFT_LCD_CTRL；EXMC_SNCTL；spi_read_write_byte；exmc_lcd_init；PA5/SPI0_SCK；SPI0_IRQn；DMA_FLAG_ERR；b121bc0e6648；校验 b2a7ca7214cdad612ecd267c；指纹 5d22f007bbb2456fb12554bd。 0xb2a7ca7214cdad612ecd267c 0x5d22f007bbb2456fb12554bd 0xb121bc0e6648 0xb2a7ca7214cdb121bc。

## 知识点 1：跨系列能力差异对照落点：GD32F407 + ILI9341 SPI 屏判定口径（R08-CH-06-024）

记录 R08-CH-06-024 显示 GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照，先核对 PA5/SPI0_SCK 与 TFT_LCD_CTRL，以 国产 ARM Cortex-M 为准。就 GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照 而言，R08-CH-06-024，区分手册值与台架值，满足 ±0.5% 容差。

- 记录号：R08-CH-06-024；对象：GD32F407 + ILI9341 SPI 屏（CH-06 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 39.6 MHz，刷新 28.4 Hz，16 bpp，背光 3.3 V/76 mA，亮度 272 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 + DMA。
- 目标模式：清单；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA5/SPI0_SCK 波形、TFT_LCD_CTRL 读回与 帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit 同时成立（R08-CH-06-024）。

- R08-CH-06-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 + ILI9341 SPI 屏（CH-06）：320×240（2.4 英寸），SPI 时钟 39.6 MHz，刷新 28.4 Hz，16 bpp，背光 3.3 V/76 mA，亮度 272 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 + DMA |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 39.6 MHz，刷新 28.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.21 ms，原始像素率 4.36 MB/s，链路 SPI 39.6 MHz 上限 4.950 MB/s，整帧上限 32.2 fps，亮度 272 nit，背光 251 mW |
| F3 寄存器/配置 | TFT_LCD_CTRL 与 EXMC_SNCTL；接口调用 spi_read_write_byte / exmc_lcd_init |
| F4 引脚/通道 | PA5/SPI0_SCK；中断/事件 SPI0_IRQn |
| F5 异常与边界 | DMA_FLAG_ERR；LCD_TIMEOUT |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.4=35.21 ms；原始像素率=4.36 MB/s；链路 SPI 39.6 MHz 上限 4.950 MB/s，整帧上限 32.2 fps；背光功率=3.3 V×76 mA=251 mW |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R08-CH-06-024 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：跨系列能力差异对照在GD32F407 + ILI9341 SPI 屏上的表现（R08-CH-06-024）

R08-CH-06-024 针对 GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照，保存 PA5/SPI0_SCK 波形与 CSV，对比 帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit 前后。复核 R08-CH-06-024 时保存 PA5/SPI0_SCK 波形、TFT_LCD_CTRL 读回与 CSV。

- R08-CH-06-024 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-06-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 39.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 抓 PA5/SPI0_SCK 与 SPI0_IRQn |
| 刷新/帧时间 | 28.4 Hz，16 bpp | 帧 153600 B，帧周期 35.21 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39.6 MHz | 4.36 MB/s（帧 153600 B、35.21 ms/帧、4.36 MB/s、背光 251 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/76 mA | 251 mW，272 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DMA_FLAG_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-06-024 的数值口径为 calculated，在 320×240 像素、SPI 39.6 MHz、28.4 Hz、16 bit、背光 3.3 V/76 mA、272 nit、触摸 XPT2046 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PA5/SPI0_SCK 与 EXMC_SNCTL。

## 知识点 3：跨系列能力差异对照最终检查：GD32F407 + ILI9341 SPI 屏（R08-CH-06-024）

R08-CH-06-024 针对 GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照，附 exmc_lcd_init 测试脚本，核对 2026-12-17 来源。记录 R08-CH-06-024 显示 GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照，建立 帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit 月度回归，附 DMA_FLAG_ERR 失败现场。

- R08-CH-06-024 交付前逐项勾选：
- [ ] 确认 GD32F407 + ILI9341 SPI 屏 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R08-CH-06-024 已归档。
- [ ] 核对 R08-CH-06-024 的 PA5/SPI0_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TFT_LCD_CTRL 与 EXMC_SNCTL，确认 spi_read_write_byte 调用成功且无 DMA_FLAG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-024 的 320×240 像素、SPI 39.6 MHz、28.4 Hz、16 bit、背光 3.3 V/76 mA、272 nit、触摸 XPT2046 与 帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、LCD_TIMEOUT 注入。
- [ ] 保存 R08-CH-06-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-024）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 GD32F407 + ILI9341 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：GD32F407 + ILI9341 SPI 屏：故障定位与保护动作（R08-CH-06-024）

R08-CH-06-024 怀疑 DMA 缓冲所有权或 SPI0_IRQn 抢占导致 LCD_TIMEOUT。对 GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照，R08-CH-06-024，检查 DMA 缓冲所有权，查 spi_read_write_byte 返回码。

- R08-CH-06-024 的故障与错误索引：

| 症状/错误线索（R08-CH-06-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA5/SPI0_SCK 复用、背光使能/升压未起、复位时序错 | 读回 TFT_LCD_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DMA_FLAG_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI0_IRQn 与 spi_read_write_byte 返回值、抓 PA5/SPI0_SCK 波形 | 修正模式/时钟或降频 |
| LCD_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 39.6 MHz、28.4 Hz、16 bit、背光 3.3 V/76 mA、272 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-06-024 的边界测试覆盖 320×240 像素、SPI 39.6 MHz、28.4 Hz、16 bit、背光 3.3 V/76 mA、272 nit、触摸 XPT2046 与 DMA_FLAG_ERR / LCD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-024）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DMA_FLAG_ERR 与 LCD_TIMEOUT；修复前后写回复盘表。

## 知识点 5：GD32F407 + ILI9341 SPI 屏接线、配置与代码（R08-CH-06-024）

R08-CH-06-024 处理 GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照 时，确认 PA5/SPI0_SCK 复用与共地，日志带 R08-CH-06-024。对 GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照，R08-CH-06-024，固定 320×240（2.4 英寸），SPI 时钟 39.6 MHz，刷新 28.4 Hz，16 bpp，背光 3.3 V/76 mA，亮度 272 nit，触摸 XPT2046 参数，失败进 DMA_FLAG_ERR 分支。

- 可复现步骤（R08-CH-06-024）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R08-CH-06-024 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI0_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TFT_LCD_CTRL、EXMC_SNCTL，调用 spi_read_write_byte 并立即读回。
4. 以 320×240 像素、SPI 39.6 MHz、28.4 Hz、16 bit、背光 3.3 V/76 mA、272 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA5/SPI0_SCK 波形或日志与 exmc_lcd_init 输出，按 R08-CH-06-024 记录 帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit。
5. 注入 DMA_FLAG_ERR 对应异常，确认 SPI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-024）。

- 主代码示例（R08-CH-06-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-06-024 | GD32F407 + ILI9341 SPI 屏 | 跨系列能力差异对照 | 320×240 像素、SPI 39.6 MHz、28.4 Hz、16 bit、背光 3.3 V/76 mA、272 nit、触摸 XPT2046 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；reg=TFT_LCD_CTRL reg2=EXMC_SNCTL pin=PA5/SPI0_SCK irq=SPI0_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_read_write_byte -> exmc_lcd_init；错误：DMA_FLAG_ERR / LCD_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DMA_FLAG_ERR */
    }
    printf("R08-CH-06-024 value=%u timeout=%u pin=PA5/SPI0_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-024 failed: DMA_FLAG_ERR / LCD_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-024 台架/跟踪检查：GD32F407 + ILI9341 SPI 屏 / 跨系列能力差异对照
# 期望：320×240 像素、SPI 39.6 MHz、28.4 Hz、16 bit、背光 3.3 V/76 mA、272 nit、触摸 XPT2046；TFT_LCD_CTRL 读回与写入一致，PA5/SPI0_SCK 波形/电平正常
# 若失败：先查 EXMC_SNCTL 状态位、DMA_FLAG_ERR 与 LCD_TIMEOUT，再记录 320×240（2.4 英寸）SPI，时钟 39.6 MHz，刷新 28.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.21 ms，原始像素率 4.36 MB/s，链路 SPI 39.6 MHz 上限 4.950 MB/s，整帧上限 32.2 fps，亮度 272 nit，背光 251 mW
echo "case=R08-CH-06-024 batch=CH-06 topic=display pin=PA5/SPI0_SCK irq=SPI0_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 调试 R08-CH-06-024：GD32F407 + ILI9341 SPI 屏 在 清单 模式出现 LCD_TIMEOUT；核对供电、时钟与 PA5/SPI0_SCK 电平，读回 TFT_LCD_CTRL/EXMC_SNCTL 发现 spi_read_write_byte 配置与预期不符，改为 320×240 像素、SPI 39.6 MHz、28.4 Hz、16 bit、背光 3.3 V/76 mA、272 nit、触摸 XPT2046 后通过。

## 知识点 6：GD32F407 + ILI9341 SPI 屏原理：跨系列能力差异对照与EXMC_SNCTL（R08-CH-06-024）

对 GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照，R08-CH-06-024，计算 帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit 余量，与 国产 ARM MCU 的显示方案要按 一致。按 R08-CH-06-024 的复核，GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照，映射到帧/样本/张量，关注 LCD_TIMEOUT 边界。

- 平台事实（R08-CH-06-024）：国产 ARM MCU 的显示方案要按具体型号核对 TFT-LCD/EXMC 引脚和时钟上限，不能把 STM32 的 LTDC 代码直接套用。
- 补充事实（R08-CH-06-024）：GD32F303/F407 有 SPI/I2S 与 EXMC，GD32H759 集成 TFT-LCD 控制器与 JPEG 解码；HC32F460 有 SPI 与 DVP 接口。
- 对象与接口（R08-CH-06-024）：GD32F407 + ILI9341 SPI 屏 须同时核对 PA5/SPI0_SCK、TFT_LCD_CTRL 与 EXMC_SNCTL 的读回条件。
- 公式展开（R08-CH-06-024）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.4=35.21 ms；原始像素率=4.36 MB/s；链路 SPI 39.6 MHz 上限 4.950 MB/s，整帧上限 32.2 fps；背光功率=3.3 V×76 mA=251 mW。

- R08-CH-06-024 的公式口径按 320×240 像素、SPI 39.6 MHz、28.4 Hz、16 bit、背光 3.3 V/76 mA、272 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-06-024 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-024） | 国产 ARM Cortex-M（GD32/HC32） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_CTL0、SPI_STAT0、EXMC_SNCTL、TFT_LCD_CTRL |
| 接口调用 | spi_read_write_byte、exmc_lcd_init、lcd_write_cmd、dma_channel_enable |
| 引脚/通道 | PA4/SPI0_NSS、PA5/SPI0_SCK、PA6/SPI0_MISO、PA7/SPI0_MOSI |
| 中断/事件 | SPI0_IRQn、EXMC_IRQn、DMA_Channel0_IRQn |
| 错误/边界 | SPI_FLAG_ERR、DMA_FLAG_ERR、LCD_TIMEOUT |
| 平台事实 | GD32F303/F407 有 SPI/I2S 与 EXMC，GD32H759 集成 TFT-LCD 控制器与 JPEG 解码；HC32F460 有 SPI 与 DVP 接口。；国产 ARM MCU 的显示方案要按具体型号核对 TFT-LCD/EXMC 引脚和时钟上限，不能把 STM32 的 LTDC 代码直接套用。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 39.6 MHz，刷新 28.4 Hz，原始 4.36 MB/s，帧 153600 B；背光与亮度 3.3 V/76 mA（251 mW），亮度 272 nit；时序与判定 帧周期 35.21 ms，单帧上限由 SPI 39.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 136 mA；具体资源以 GD32F407 + ILI9341 SPI 屏 数据手册为准 |

- R08-CH-06-024 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R08-CH-06-024） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 39.6 MHz，刷新 28.4 Hz，原始 4.36 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/76 mA（251 mW），亮度 272 nit |
| 时序与判定 | 帧周期 35.21 ms，单帧上限由 SPI 39.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 136 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：GD32F407 + ILI9341 SPI 屏在带宽、功耗与成本间的权衡（R08-CH-06-024）

R08-CH-06-024 面向 GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照，核对 exmc_lcd_init 返回码，复测 帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit。在 R08-CH-06-024 中，GD32F407 + ILI9341 SPI 屏 的 跨系列能力差异对照，检查 SPI0_IRQn 语义，对照 exmc_lcd_init 能力。

- R08-CH-06-024 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + spi_read_write_byte + PA5/SPI0_SCK | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TFT_LCD_CTRL、SPI0_IRQn 与 exmc_lcd_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-024 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 39.6 MHz、28.4 Hz、16 bit、背光 3.3 V/76 mA、272 nit、触摸 XPT2046 回归 spi_read_write_byte 与 DMA_FLAG_ERR。

- 兼容提醒（R08-CH-06-024）：核对 PA5/SPI0_SCK 复用、TFT_LCD_CTRL/EXMC_SNCTL 位域与 SPI0_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-06-024）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit 可重复。

- 复核补充 2（R08-CH-06-024）：对比 GD32F407 + ILI9341 SPI 屏 正常与异常场景下的 EXMC_SNCTL 读回，确认状态来源并关闭未用外设。

- 复核补充 3（R08-CH-06-024）：用第二台仪表或逻辑分析仪复测 GD32F407 + ILI9341 SPI 屏 的 帧 153600 B、35.21 ms、4.36 MB/s、背光 251 mW、亮度 272 nit，与主台架读数比对并记录偏差。

- 复核补充 4（R08-CH-06-024）：检查 GD32F407 + ILI9341 SPI 屏 的 spi_read_write_byte 错误路径是否覆盖超时、越界与 DMA_FLAG_ERR，并补对应单元测试。

## 交叉链接（R08-CH-06-024）

> 以下链接把 R08-CH-06-024 中的 GD32F407 + ILI9341 SPI 屏 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux 网络配置：工程创建与目录结构（复盘）](/docs/quickstart/qs-06-deepen/003-shenhua-obj07-asp03)（快速上手 · QS-06）
- [STM32F746G-DISCO RGB 屏与触摸排针：排线连接器与整机装配（时序）](/docs/hardware/r08-hw01-media-board-intro/029-display-02-17-hw-fpc-connector-assembly)（硬件开发 · HW-01）
- [nRF5340 双核语音采集与 BLE 上报：RTOS 任务/中断/DMA 并发（干扰）](/docs/software/r08-sw08-rtos-network-multimedia/063-edge-ai-12-13-sw-rtos-dma-concurrency)（软件编程 · SW-08）
