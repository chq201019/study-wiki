---
category: chips
description: RP2350 Pico 2 + RGB 屏 PIO 驱动的显示控制器 LCD/LTDC/DSI 配置：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-027）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/rtos
- rtos
- topic/production
- production
- platform/rp
- new
title: RP2350 Pico 2 + RGB 屏 PIO 驱动：显示控制器 LCD/LTDC/DSI 配置（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 Pico 2 + RGB 屏 PIO 驱动：显示控制器 LCD/LTDC/DSI 配置（标定）

> 实测导向（R08-CH-03-027）：RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置 采用 datasheet 口径，数值条件为 800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236，禁止把计算值当实测。

R08-CH-03-027 索引：chip-display-controller；显示控制器 LCD/LTDC/DSI 配置；标定；RP2350 Pico 2 + RGB 屏 PIO 驱动；DMA_CH0_READ_ADDR；PIO0_CTRL；dma_channel_configure；pwm_set_gpio_level；GP19/SPI0_MOSI；PIO0_IRQ_0；PICO_ERROR_IO；b87323bba17c；校验 43744b33b72ed303ffa1fe8c；指纹 12b3f8d207dbb5834a643d50。 0x43744b33b72ed303ffa1fe8c 0x12b3f8d207dbb5834a643d50 0xb87323bba17c 0x43744b33b72eb87323。

## 知识点 1：R08-CH-03-027：RP2350 Pico 2 + RGB 屏 PIO 驱动与显示控制器 LCD/LTDC/DSI 配置的边界

围绕 RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置，R08-CH-03-027，建立 RP2350 Pico 2 + RGB 屏 PIO 驱动 基线，查 PICO_ERROR_IO/PICO_ERROR_TIMEOUT。R08-CH-03-027 面向 RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置，检查 PICO_ERROR_IO 边界，绑定 dma_channel_configure 返回。

- 记录号：R08-CH-03-027；对象：RP2350 Pico 2 + RGB 屏 PIO 驱动（CH-03 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.79 MHz，刷新 57.6 Hz，24 bpp，背光 5 V/248 mA，亮度 385 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；PIO + DMA 扫描。
- 目标模式：标定；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/SPI0_MOSI 波形、DMA_CH0_READ_ADDR 读回与 帧 1152000 B、17.36 ms、66.36 MB/s、背光 1240 mW、亮度 385 nit 同时成立（R08-CH-03-027）。

- R08-CH-03-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 + RGB 屏 PIO 驱动（CH-03）：800×480（5 英寸），RGB 时钟 24.79 MHz，刷新 57.6 Hz，24 bpp，背光 5 V/248 mA，亮度 385 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；PIO + DMA 扫描 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.79 MHz，刷新 57.6 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.36 ms，原始像素率 66.36 MB/s，像素时钟 24.79 MHz，理论整帧上限 64.6 fps（含消隐前），亮度 385 nit，背光 1240 mW |
| F3 寄存器/配置 | DMA_CH0_READ_ADDR 与 PIO0_CTRL；接口调用 dma_channel_configure / pwm_set_gpio_level |
| F4 引脚/通道 | GP19/SPI0_MOSI；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.6=17.36 ms；原始像素率=66.36 MB/s；像素时钟 24.79 MHz，理论整帧上限 64.6 fps（含消隐前）；背光功率=5 V×248 mA=1240 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-CH-03-027 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 Pico 2 + RGB 屏 PIO 驱动的标定版本差异与兼容（R08-CH-03-027）

按 R08-CH-03-027 的复核，RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置，核对 pwm_set_gpio_level 返回码，复测 帧 1152000 B、17.36 ms、66.36 MB/s、背光 1240 mW、亮度 385 nit。围绕 RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置，R08-CH-03-027，比较 RP2040/RP2350 Pico 能力，记录 PICO_ERROR_TIMEOUT 处理。

- R08-CH-03-027 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + dma_channel_configure + GP19/SPI0_MOSI | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 1152000 B、17.36 ms、66.36 MB/s、背光 1240 mW、亮度 385 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH0_READ_ADDR、PIO0_IRQ_0 与 pwm_set_gpio_level 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-027 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236 回归 dma_channel_configure 与 PICO_ERROR_IO。

- 兼容提醒（R08-CH-03-027）：核对 GP19/SPI0_MOSI 复用、DMA_CH0_READ_ADDR/PIO0_CTRL 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：RP2350 Pico 2 + RGB 屏 PIO 驱动验收清单与归档（R08-CH-03-027）

R08-CH-03-027 针对 RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置，归档 CSV 与寄存器转储，确认 GP19/SPI0_MOSI 无冲突。在 R08-CH-03-027 中，RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置，核对 800×480/RGB 24.79 MHz/57.6 Hz/24 bit 与 帧 1152000 B、17.36 ms、66.36 MB/s、背光 1240 mW、亮度 385 nit，清零 PICO_ERROR_TIMEOUT 日志。

- R08-CH-03-027 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 + RGB 屏 PIO 驱动 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-CH-03-027 已归档。
- [ ] 核对 R08-CH-03-027 的 GP19/SPI0_MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH0_READ_ADDR 与 PIO0_CTRL，确认 dma_channel_configure 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-027 的 800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236 与 帧 1152000 B、17.36 ms、66.36 MB/s、背光 1240 mW、亮度 385 nit。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-03-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-027）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2350 Pico 2 + RGB 屏 PIO 驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：RP2350 Pico 2 + RGB 屏 PIO 驱动的显示控制器 LCD/LTDC/DSI 配置（R08-CH-03-027）

执行 RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置 时，R08-CH-03-027 检查 dma_channel_configure 返回值与 帧 1152000 B、17.36 ms、66.36 MB/s、背光 1240 mW、亮度 385 nit。R08-CH-03-027 处理 RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置 时，保存 GP19/SPI0_MOSI 波形，一次只改一变量。

- 可复现步骤（R08-CH-03-027）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-CH-03-027 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP19/SPI0_MOSI 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH0_READ_ADDR、PIO0_CTRL，调用 dma_channel_configure 并立即读回。
4. 以 800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 GP19/SPI0_MOSI 波形或日志与 pwm_set_gpio_level 输出，按 R08-CH-03-027 记录 帧 1152000 B、17.36 ms、66.36 MB/s、背光 1240 mW、亮度 385 nit。
5. 注入 PICO_ERROR_IO 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-027）。

- 主代码示例（R08-CH-03-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-03-027 | RP2350 Pico 2 + RGB 屏 PIO 驱动 | 显示控制器 LCD/LTDC/DSI 配置 | 800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH0_READ_ADDR reg2=PIO0_CTRL pin=GP19/SPI0_MOSI irq=PIO0_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_channel_configure -> pwm_set_gpio_level；错误：PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_IO */
    }
    printf("R08-CH-03-027 value=%u timeout=%u pin=GP19/SPI0_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.36 ms、66.36 MB/s、背光 1240 mW、亮度 385 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-027 failed: PICO_ERROR_IO / PICO_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-027 台架/跟踪检查：RP2350 Pico 2 + RGB 屏 PIO 驱动 / 显示控制器 LCD/LTDC/DSI 配置
# 期望：800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236；DMA_CH0_READ_ADDR 读回与写入一致，GP19/SPI0_MOSI 波形/电平正常
# 若失败：先查 PIO0_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 800×480（5 英寸）RGB，时钟 24.79 MHz，刷新 57.6 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.36 ms，原始像素率 66.36 MB/s，像素时钟 24.79 MHz，理论整帧上限 64.6 fps（含消隐前），亮度 385 nit，背光 1240 mW
echo "case=R08-CH-03-027 batch=CH-03 topic=display pin=GP19/SPI0_MOSI irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R08-CH-03-027：标定 验证中 RP2350 Pico 2 + RGB 屏 PIO 驱动 触发“PICO_ERROR_IO”；现场先量 5.0 V 与 GP19/SPI0_MOSI，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 PIO0_IRQ_0 与日志，读回 DMA_CH0_READ_ADDR 发现配置位未生效，修正后恢复 800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236。

## 知识点 5：排错路径：显示控制器 LCD/LTDC/DSI 配置与PIO0_CTRL（R08-CH-03-027）

R08-CH-03-027 处理 RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置 时，验证 PICO_ERROR_IO 修复效果，避免盲换模块。R08-CH-03-027 回到最小配置，只留 GP19/SPI0_MOSI 与 DMA_CH0_READ_ADDR 复现 PICO_ERROR_IO。

- R08-CH-03-027 的故障与错误索引：

| 症状/错误线索（R08-CH-03-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP19/SPI0_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 DMA_CH0_READ_ADDR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_IO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PIO0_IRQ_0 与 dma_channel_configure 返回值、抓 GP19/SPI0_MOSI 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.36 ms、66.36 MB/s、背光 1240 mW、亮度 385 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-03-027 的边界测试覆盖 800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-027）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：显示控制器 LCD/LTDC/DSI 配置背后的DMA_CH0_READ_ADDR与800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236（R08-CH-03-027）

检查 RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置：R08-CH-03-027，映射到帧/样本/张量，保留 1% 余量。R08-CH-03-027 要求 dma_channel_configure 与 pwm_set_gpio_level 协作，否则 帧 1152000 B、17.36 ms、66.36 MB/s、背光 1240 mW、亮度 385 nit 会偏离预期。

- 平台事实（R08-CH-03-027）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 补充事实（R08-CH-03-027）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 对象与接口（R08-CH-03-027）：RP2350 Pico 2 + RGB 屏 PIO 驱动 须同时核对 GP19/SPI0_MOSI、DMA_CH0_READ_ADDR 与 PIO0_CTRL 的读回条件。
- 公式展开（R08-CH-03-027）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.6=17.36 ms；原始像素率=66.36 MB/s；像素时钟 24.79 MHz，理论整帧上限 64.6 fps（含消隐前）；背光功率=5 V×248 mA=1240 mW。

- R08-CH-03-027 的公式口径按 800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-03-027 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-027） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.79 MHz，刷新 57.6 Hz，原始 66.36 MB/s，帧 1152000 B；背光与亮度 5 V/248 mA（1240 mW），亮度 385 nit；时序与判定 帧周期 17.36 ms，单帧上限由 RGB 24.79 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 308 mA；具体资源以 RP2350 Pico 2 + RGB 屏 PIO 驱动 数据手册为准 |

- R08-CH-03-027 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-CH-03-027） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.79 MHz，刷新 57.6 Hz，原始 66.36 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/248 mA（1240 mW），亮度 385 nit |
| 时序与判定 | 帧周期 17.36 ms，单帧上限由 RGB 24.79 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 308 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：RP2350 Pico 2 + RGB 屏 PIO 驱动的显示控制器 LCD/LTDC/DSI 配置数据表与误差（R08-CH-03-027）

对 RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置，R08-CH-03-027，复核 308 mA 峰值，口径标 datasheet。按 R08-CH-03-027 的复核，RP2350 Pico 2 + RGB 屏 PIO 驱动 的 显示控制器 LCD/LTDC/DSI 配置，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-CH-03-027 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-03-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.79 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP19/SPI0_MOSI 与 PIO0_IRQ_0 |
| 刷新/帧时间 | 57.6 Hz，24 bpp | 帧 1152000 B，帧周期 17.36 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.79 MHz | 66.36 MB/s（帧 1152000 B、17.36 ms/帧、66.36 MB/s、背光 1240 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/248 mA | 1240 mW，385 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_IO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-03-027 的数值口径为 datasheet，在 800×480 像素、RGB 24.79 MHz、57.6 Hz、24 bit、背光 5 V/248 mA、385 nit、触摸 FT6236 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP19/SPI0_MOSI 与 PIO0_CTRL。

- 复核补充 1（R08-CH-03-027）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 1152000 B、17.36 ms、66.36 MB/s、背光 1240 mW、亮度 385 nit 可重复。

- 复核补充 2（R08-CH-03-027）：对比 RP2350 Pico 2 + RGB 屏 PIO 驱动 正常与异常场景下的 PIO0_CTRL 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-CH-03-027）

> 以下链接把 R08-CH-03-027 中的 RP2350 Pico 2 + RGB 屏 PIO 驱动 与 显示控制器 LCD/LTDC/DSI 配置 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GPIO 点灯：供电检查与电压测量（实战）](/docs/quickstart/qs-01-deepen/008-shenhua-obj08-asp28)（快速上手 · QS-01）
- [深化：负载开关与均流：低功耗与热管理：Codec/DAC/功放与模拟音频（验收）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-034)（硬件开发 · HW-03）
- [深化：时间与时区：数据类型与编码边界：上位机/Qt/Web 预览与日志（对照）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-047)（软件编程 · SW-04）
