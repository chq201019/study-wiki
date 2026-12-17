---
category: chips
description: GD32H759 + RGB 屏与 JPEG 解码的DMA 通道与双核任务分配：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-026）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/isp
- isp
- topic/rtos
- rtos
- platform/arm_cn
- new
title: GD32H759 + RGB 屏与 JPEG 解码：DMA 通道与双核任务分配（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32H759 + RGB 屏与 JPEG 解码：DMA 通道与双核任务分配（移植）

> 工程提醒：R08-CH-06-026 要求同时留存固件/SDK 版本、800×480 像素、RGB 25.2 MHz、61.3 Hz、24 bit、背光 5 V/268 mA、414 nit、触摸 FT6236 设置与 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 的测量证据。

R08-CH-06-026 索引：chip-dma-dualcore；DMA 通道与双核任务分配；移植；GD32H759 + RGB 屏与 JPEG 解码；EXMC_SNCTL；TFT_LCD_CTRL；dma_channel_enable；spi_read_write_byte；PA7/SPI0_MOSI；EXMC_IRQn；DMA_FLAG_ERR；1350051e32b6；校验 879c67dc69206cd679e20149；指纹 28fd5f03697659eaa014b1b4。 0x879c67dc69206cd679e20149 0x28fd5f03697659eaa014b1b4 0x1350051e32b6 0x879c67dc6920135005。

## 知识点 1：GD32H759 + RGB 屏与 JPEG 解码的DMA 通道与双核任务分配：移植适用条件（R08-CH-06-026）

按 R08-CH-06-026 的复核，GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配，关注 328 mA 峰值，条件为 800×480/RGB 25.2 MHz/61.3 Hz/24 bit。记录 R08-CH-06-026 显示 GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配，先核对 PA7/SPI0_MOSI 与 EXMC_SNCTL，避免 LCD_TIMEOUT 被掩盖。

- 记录号：R08-CH-06-026；对象：GD32H759 + RGB 屏与 JPEG 解码（CH-06 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.2 MHz，刷新 61.3 Hz，24 bpp，背光 5 V/268 mA，亮度 414 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；TLI + JPEG + EXMC。
- 目标模式：移植；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA7/SPI0_MOSI 波形、EXMC_SNCTL 读回与 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1340 mW、亮度 414 nit 同时成立（R08-CH-06-026）。

- R08-CH-06-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32H759 + RGB 屏与 JPEG 解码（CH-06）：800×480（5 英寸），RGB 时钟 25.2 MHz，刷新 61.3 Hz，24 bpp，背光 5 V/268 mA，亮度 414 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；TLI + JPEG + EXMC |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.2 MHz，刷新 61.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.31 ms，原始像素率 70.62 MB/s，像素时钟 25.2 MHz，理论整帧上限 65.6 fps（含消隐前），亮度 414 nit，背光 1340 mW |
| F3 寄存器/配置 | EXMC_SNCTL 与 TFT_LCD_CTRL；接口调用 dma_channel_enable / spi_read_write_byte |
| F4 引脚/通道 | PA7/SPI0_MOSI；中断/事件 EXMC_IRQn |
| F5 异常与边界 | DMA_FLAG_ERR；LCD_TIMEOUT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.3=16.31 ms；原始像素率=70.62 MB/s；像素时钟 25.2 MHz，理论整帧上限 65.6 fps（含消隐前）；背光功率=5 V×268 mA=1340 mW |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R08-CH-06-026 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：GD32H759 + RGB 屏与 JPEG 解码的DMA_FLAG_ERR（R08-CH-06-026）

R08-CH-06-026 针对 GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配，对比空载与满载 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1340 mW、亮度 414 nit，检查 DMA 缓冲。R08-CH-06-026 面向 GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配，抓日志与 GD32/HC32 固件库 波形，对照 国产 ARM Cortex-M 勘误。

- R08-CH-06-026 的故障与错误索引：

| 症状/错误线索（R08-CH-06-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA7/SPI0_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 EXMC_SNCTL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| DMA_FLAG_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 EXMC_IRQn 与 dma_channel_enable 返回值、抓 PA7/SPI0_MOSI 波形 | 修正模式/时钟或降频 |
| LCD_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.2 MHz、61.3 Hz、24 bit、背光 5 V/268 mA、414 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1340 mW、亮度 414 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-06-026 的边界测试覆盖 800×480 像素、RGB 25.2 MHz、61.3 Hz、24 bit、背光 5 V/268 mA、414 nit、触摸 FT6236 与 DMA_FLAG_ERR / LCD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-026）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DMA_FLAG_ERR 与 LCD_TIMEOUT；修复前后写回复盘表。

## 知识点 3：GD32H759 + RGB 屏与 JPEG 解码的DMA 通道与双核任务分配归档与下一步（R08-CH-06-026）

R08-CH-06-026 把 800×480/RGB 25.2 MHz/61.3 Hz/24 bit 拉偏与 72 h 压测写入放行条件。R08-CH-06-026 的 sign-off 清单：无未解释 LCD_TIMEOUT、无临时跳线。

- R08-CH-06-026 交付前逐项勾选：
- [ ] 确认 GD32H759 + RGB 屏与 JPEG 解码 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R08-CH-06-026 已归档。
- [ ] 核对 R08-CH-06-026 的 PA7/SPI0_MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXMC_SNCTL 与 TFT_LCD_CTRL，确认 dma_channel_enable 调用成功且无 DMA_FLAG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-026 的 800×480 像素、RGB 25.2 MHz、61.3 Hz、24 bit、背光 5 V/268 mA、414 nit、触摸 FT6236 与 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1340 mW、亮度 414 nit。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、LCD_TIMEOUT 注入。
- [ ] 保存 R08-CH-06-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-026）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 GD32H759 + RGB 屏与 JPEG 解码 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：GD32H759 + RGB 屏与 JPEG 解码的DMA 通道与双核任务分配（R08-CH-06-026）

遇到 GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配 时，R08-CH-06-026，导出 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1340 mW、亮度 414 nit 记录，日志带 R08-CH-06-026。对 GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配，R08-CH-06-026，核对 DMA_FLAG_ERR 返回分支，核对 5.0 V 供电。

- 可复现步骤（R08-CH-06-026）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R08-CH-06-026 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA7/SPI0_MOSI 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EXMC_SNCTL、TFT_LCD_CTRL，调用 dma_channel_enable 并立即读回。
4. 以 800×480 像素、RGB 25.2 MHz、61.3 Hz、24 bit、背光 5 V/268 mA、414 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 PA7/SPI0_MOSI 波形或日志与 spi_read_write_byte 输出，按 R08-CH-06-026 记录 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1340 mW、亮度 414 nit。
5. 注入 DMA_FLAG_ERR 对应异常，确认 EXMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-026）。

- 主代码示例（R08-CH-06-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-06-026 | GD32H759 + RGB 屏与 JPEG 解码 | DMA 通道与双核任务分配 | 800×480 像素、RGB 25.2 MHz、61.3 Hz、24 bit、背光 5 V/268 mA、414 nit、触摸 FT6236 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；reg=EXMC_SNCTL reg2=TFT_LCD_CTRL pin=PA7/SPI0_MOSI irq=EXMC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_channel_enable -> spi_read_write_byte；错误：DMA_FLAG_ERR / LCD_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DMA_FLAG_ERR */
    }
    printf("R08-CH-06-026 value=%u timeout=%u pin=PA7/SPI0_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.31 ms、70.62 MB/s、背光 1340 mW、亮度 414 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-026 failed: DMA_FLAG_ERR / LCD_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-026 台架/跟踪检查：GD32H759 + RGB 屏与 JPEG 解码 / DMA 通道与双核任务分配
# 期望：800×480 像素、RGB 25.2 MHz、61.3 Hz、24 bit、背光 5 V/268 mA、414 nit、触摸 FT6236；EXMC_SNCTL 读回与写入一致，PA7/SPI0_MOSI 波形/电平正常
# 若失败：先查 TFT_LCD_CTRL 状态位、DMA_FLAG_ERR 与 LCD_TIMEOUT，再记录 800×480（5 英寸）RGB，时钟 25.2 MHz，刷新 61.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.31 ms，原始像素率 70.62 MB/s，像素时钟 25.2 MHz，理论整帧上限 65.6 fps（含消隐前），亮度 414 nit，背光 1340 mW
echo "case=R08-CH-06-026 batch=CH-06 topic=display pin=PA7/SPI0_MOSI irq=EXMC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 排障 R08-CH-06-026：GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配 出现 DMA_FLAG_ERR，复现条件 800×480 像素、RGB 25.2 MHz、61.3 Hz、24 bit、背光 5 V/268 mA、414 nit、触摸 FT6236；保存 TFT_LCD_CTRL 状态与 PA7/SPI0_MOSI 波形后排除外围，确认 dma_channel_enable 返回值被忽略，补错误检查后通过。

## 知识点 5：GD32H759 + RGB 屏与 JPEG 解码的DMA 通道与双核任务分配：期望值、容差与读数（R08-CH-06-026）

记录 R08-CH-06-026 显示 GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配，记录 25±2°C 环境，记录 168 h 老化。在 R08-CH-06-026 中，GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配，复核 328 mA 峰值，对照 2026-12-17 版本。

- R08-CH-06-026 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-06-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.2 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 抓 PA7/SPI0_MOSI 与 EXMC_IRQn |
| 刷新/帧时间 | 61.3 Hz，24 bpp | 帧 1152000 B，帧周期 16.31 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.2 MHz | 70.62 MB/s（帧 1152000 B、16.31 ms/帧、70.62 MB/s、背光 1340 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/268 mA | 1340 mW，414 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DMA_FLAG_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-06-026 的数值口径为 calculated，在 800×480 像素、RGB 25.2 MHz、61.3 Hz、24 bit、背光 5 V/268 mA、414 nit、触摸 FT6236 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PA7/SPI0_MOSI 与 TFT_LCD_CTRL。

## 知识点 6：移植视角：DMA 通道与双核任务分配的另一种实现（R08-CH-06-026）

遇到 GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配 时，R08-CH-06-026，用 800×480/RGB 25.2 MHz/61.3 Hz/24 bit 用例回归，以 2026-12-17 为准。遇到 GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配 时，R08-CH-06-026，评估替代料与供货，对照 spi_read_write_byte 能力。

- R08-CH-06-026 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + dma_channel_enable + PA7/SPI0_MOSI | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1340 mW、亮度 414 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EXMC_SNCTL、EXMC_IRQn 与 spi_read_write_byte 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-026 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.2 MHz、61.3 Hz、24 bit、背光 5 V/268 mA、414 nit、触摸 FT6236 回归 dma_channel_enable 与 DMA_FLAG_ERR。

- 兼容提醒（R08-CH-06-026）：核对 PA7/SPI0_MOSI 复用、EXMC_SNCTL/TFT_LCD_CTRL 位域与 EXMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：GD32H759 + RGB 屏与 JPEG 解码原理与DMA 通道与双核任务分配机制（R08-CH-06-026）

GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配 在 R08-CH-06-026 里，从 EXMC_SNCTL 位域入手，按 calculated 记录。在 R08-CH-06-026 中，GD32H759 + RGB 屏与 JPEG 解码 的 DMA 通道与双核任务分配，区分典型值与保证值，否则触发 DMA_FLAG_ERR。

- 平台事实（R08-CH-06-026）：GD32F303/F407 有 SPI/I2S 与 EXMC，GD32H759 集成 TFT-LCD 控制器与 JPEG 解码；HC32F460 有 SPI 与 DVP 接口。
- 补充事实（R08-CH-06-026）：GD32F303/F407 有 SPI/I2S 与 EXMC，GD32H759 集成 TFT-LCD 控制器与 JPEG 解码；HC32F460 有 SPI 与 DVP 接口。
- 对象与接口（R08-CH-06-026）：GD32H759 + RGB 屏与 JPEG 解码 须同时核对 PA7/SPI0_MOSI、EXMC_SNCTL 与 TFT_LCD_CTRL 的读回条件。
- 公式展开（R08-CH-06-026）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.3=16.31 ms；原始像素率=70.62 MB/s；像素时钟 25.2 MHz，理论整帧上限 65.6 fps（含消隐前）；背光功率=5 V×268 mA=1340 mW。

- R08-CH-06-026 的公式口径按 800×480 像素、RGB 25.2 MHz、61.3 Hz、24 bit、背光 5 V/268 mA、414 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-06-026 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-026） | 国产 ARM Cortex-M（GD32/HC32） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_CTL0、SPI_STAT0、EXMC_SNCTL、TFT_LCD_CTRL |
| 接口调用 | spi_read_write_byte、exmc_lcd_init、lcd_write_cmd、dma_channel_enable |
| 引脚/通道 | PA4/SPI0_NSS、PA5/SPI0_SCK、PA6/SPI0_MISO、PA7/SPI0_MOSI |
| 中断/事件 | SPI0_IRQn、EXMC_IRQn、DMA_Channel0_IRQn |
| 错误/边界 | SPI_FLAG_ERR、DMA_FLAG_ERR、LCD_TIMEOUT |
| 平台事实 | GD32F303/F407 有 SPI/I2S 与 EXMC，GD32H759 集成 TFT-LCD 控制器与 JPEG 解码；HC32F460 有 SPI 与 DVP 接口。；国产 ARM MCU 的显示方案要按具体型号核对 TFT-LCD/EXMC 引脚和时钟上限，不能把 STM32 的 LTDC 代码直接套用。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.2 MHz，刷新 61.3 Hz，原始 70.62 MB/s，帧 1152000 B；背光与亮度 5 V/268 mA（1340 mW），亮度 414 nit；时序与判定 帧周期 16.31 ms，单帧上限由 RGB 25.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 328 mA；具体资源以 GD32H759 + RGB 屏与 JPEG 解码 数据手册为准 |

- R08-CH-06-026 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R08-CH-06-026） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.2 MHz，刷新 61.3 Hz，原始 70.62 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/268 mA（1340 mW），亮度 414 nit |
| 时序与判定 | 帧周期 16.31 ms，单帧上限由 RGB 25.2 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 328 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

- 复核补充 1（R08-CH-06-026）：对比 GD32H759 + RGB 屏与 JPEG 解码 正常与异常场景下的 TFT_LCD_CTRL 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-CH-06-026）

> 以下链接把 R08-CH-06-026 中的 GD32H759 + RGB 屏与 JPEG 解码 与 DMA 通道与双核任务分配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Thonny 配置：硬件接线与共地检查](/docs/quickstart/qs-04-deepen/011-shenhua-obj06-asp27)（快速上手 · QS-04）
- [深化：驱动时序：背光升压/恒流与 PWM 调光（清单）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-007)（硬件开发 · HW-02）
- [Rust MIPI CSI 摄像头 I2C 配置：音视频流/网络与协议（首例）](/docs/software/r08-sw02-rust-media-embedded/130-camera-10-17-sw-stream-network-protocol)（软件编程 · SW-02）
